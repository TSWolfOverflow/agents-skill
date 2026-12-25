#!/usr/bin/env python3
"""Render an original, pre-authored layered 2.5D scene to MP4.

Frame compositing only: this program does not create new artwork or music.
See references/motion-config.md. Requires Pillow, NumPy, FFmpeg and FFprobe.
"""
import argparse
import concurrent.futures as cf
import json
import math
import os
from pathlib import Path
import random
import shutil
import subprocess as sp
import tempfile

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

TAU = 2 * math.pi
BICUBIC = Image.Resampling.BICUBIC
LANCZOS = Image.Resampling.LANCZOS


def lerp(a, b, u):
    return a + (b - a) * u


def smooth(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def pair(value, default=(0, 0)):
    if value is None:
        return default
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise ValueError(f"Expected [x,y], received {value!r}")
    ans = tuple(float(v) for v in value)
    if not all(math.isfinite(v) for v in ans):
        raise ValueError("Non-finite numeric value in manifest")
    return ans


def asset(root, name):
    p = (root / name).resolve()
    if not p.is_file():
        raise FileNotFoundError(f"Missing asset: {p}")
    return p


def image(root, path, mode="RGBA"):
    with Image.open(asset(root, path)) as im:
        if mode == "RGBA" and im.mode != "RGBA" and "transparency" not in im.info:
            raise ValueError(f"Layer must have transparency: {path}")
        return im.convert(mode)


def alpha_scale(im, gain):
    out = im.copy()
    out.putalpha(im.getchannel("A").point(lambda v: round(v * gain)))
    return out


class Sprite:
    def __init__(self, root, spec, w, h):
        self.spec = spec
        self.src = image(root, spec["path"])
        iw, ih = self.src.size
        display_width = float(spec.get("width", .4)) * w
        if not 0 < display_width <= 4 * w:
            raise ValueError("layer width must be positive and no more than 4 canvas widths")
        self.scale = display_width / iw
        dw, dh = max(2, round(iw * self.scale)), max(2, round(ih * self.scale))
        self.zones = spec.get("zones", [])
        # Space for localized deformation and rotation; large ambient clouds need no margin.
        max_motion = max(
            (max(abs(pair(z.get("amplitude"))[0]) * dw,
                 abs(pair(z.get("amplitude"))[1]) * dh) for z in self.zones),
            default=0,
        )
        roll = abs(float(spec.get("roll_deg", 0)))
        self.pad = max(8, math.ceil(max_motion + max(dw, dh) * math.sin(math.radians(min(roll, 45))) + 8))
        self.base = Image.new("RGBA", (dw + 2 * self.pad, dh + 2 * self.pad))
        self.base.alpha_composite(self.src.resize((dw, dh), LANCZOS), (self.pad, self.pad))
        op = float(spec.get("opacity", 1))
        if not 0 <= op <= 1:
            raise ValueError("opacity must be between 0 and 1")
        if op < 1:
            self.base = alpha_scale(self.base, op)
        self.opacity = op
        self.blink = spec.get("blink")
        self.blink_patches = []
        if self.blink:
            self.setup_blink(root, iw, ih)
        if self.zones:
            self.xs = np.array(list(range(0, self.base.width, 34)) + [self.base.width], dtype=float)
            self.ys = np.array(list(range(0, self.base.height, 32)) + [self.base.height], dtype=float)
            self.gx, self.gy = np.meshgrid(self.xs, self.ys)
            ox = (self.gx - self.pad) / dw
            oy = (self.gy - self.pad) / dh
            self.weights = []
            for z in self.zones:
                cx, cy = pair(z["center"])
                sx, sy = pair(z["sigma"])
                if sx <= 0 or sy <= 0:
                    raise ValueError("zone sigma must be positive")
                weight = np.exp(-.5 * ((ox - cx) / sx) ** 2 - .5 * ((oy - cy) / sy) ** 2)
                # Optional anchor: smoothly suppress deformation near a fixed joint.
                if z.get("anchor") is not None:
                    ax, ay = pair(z["anchor"])
                    radius = float(z.get("anchor_radius", .12))
                    if radius <= 0:
                        raise ValueError("anchor_radius must be positive")
                    weight *= np.clip(np.hypot(ox - ax, oy - ay) / radius, 0, 1)
                amp_x, amp_y = pair(z.get("amplitude"), (.01, .01))
                self.weights.append((weight, amp_x * dw, amp_y * dh, float(z.get("period", 3)),
                                     float(z.get("phase", 0)), float(z.get("phase_y", .25))))
        self.w, self.h = w, h

    def setup_blink(self, root, iw, ih):
        b = image(root, self.blink["path"])
        if b.size != (iw, ih):
            raise ValueError("Blink cel must be registered to the original sprite, with identical dimensions")
        for e in self.blink.get("patches", []):
            cx, cy = pair(e["center"])
            rx, ry = pair(e["radius"])
            if rx <= 0 or ry <= 0:
                raise ValueError("Blink patch radii must be positive")
            bx, by = pair(e.get("source_center"), (cx, cy))
            sx, sy = pair(e.get("source_scale"), (1, 1))
            x0, y0 = round((cx - rx) * iw), round((cy - ry) * ih)
            pw, ph = max(2, round(2 * rx * iw)), max(2, round(2 * ry * ih))
            pp = b.transform(
                (pw, ph), Image.Transform.AFFINE,
                (sx, 0, bx * iw - pw * sx / 2, 0, sy, by * ih - ph * sy / 2),
                resample=BICUBIC,
            )
            xx, yy = np.meshgrid(np.linspace(-1, 1, pw), np.linspace(-1, 1, ph))
            v = np.clip((1 - np.hypot(xx, yy)) / .24, 0, 1)
            pp.putalpha(ImageChops.multiply(pp.getchannel("A"), Image.fromarray((255 * v * v * (3 - 2 * v)).astype("uint8"), "L")))
            pp = pp.resize((max(1, round(pw * self.scale)), max(1, round(ph * self.scale))), LANCZOS)
            alpha = np.asarray(pp.getchannel("A"), dtype=np.float32) * self.opacity
            yy, xx = np.meshgrid(np.linspace(-1, 1, pp.height, dtype=np.float32),
                                 np.linspace(-1, 1, pp.width, dtype=np.float32), indexing="ij")
            wipe = yy + float(e.get("tilt", .24)) * xx
            self.blink_patches.append((pp, alpha, wipe, round(x0 * self.scale + self.pad), round(y0 * self.scale + self.pad)))
        if not self.blink_patches:
            raise ValueError("blink requires at least one patch")

    def blink_amount(self, t):
        if not self.blink:
            return 0
        close = float(self.blink.get("close_seconds", .13))
        hold = float(self.blink.get("hold_seconds", .045))
        opening = float(self.blink.get("open_seconds", .155))
        if close <= 0 or opening <= 0 or hold < 0:
            raise ValueError("Invalid blink timing")
        amount = 0
        for center in self.blink.get("times", []):
            dt = t - float(center)
            a = smooth((dt + close) / close) if -close <= dt <= 0 else (
                1 if 0 < dt <= hold else (1 - smooth((dt - hold) / opening) if hold < dt <= hold + opening else 0)
            )
            amount = max(a, amount)
        return amount

    def frame(self, t):
        s = self.base.copy()
        b = self.blink_amount(t)
        if b > 0:
            for cel, alpha, wipe, x, y in self.blink_patches:
                q = np.clip(((b * 2.85 - 1.425) - wipe) / .14 + .5, 0, 1)
                q = q * q * (3 - 2 * q)
                p = cel.copy()
                p.putalpha(Image.fromarray(np.clip(alpha * q, 0, 255).astype("uint8"), "L"))
                s.alpha_composite(p, (x, y))
        if self.zones:
            ox, oy = self.gx.copy(), self.gy.copy()
            gust = .82 + .18 * math.sin(TAU * t / 8.3)
            for weight, ax, ay, period, phase, phase_y in self.weights:
                if period <= 0:
                    raise ValueError("zone period must be positive")
                ox -= weight * ax * math.sin(TAU * (t / period + phase)) * gust
                oy -= weight * ay * math.sin(TAU * (t / period + phase + phase_y)) * gust
            mesh = []
            for j in range(len(self.ys) - 1):
                for i in range(len(self.xs) - 1):
                    box = tuple(int(v) for v in (self.xs[i], self.ys[j], self.xs[i+1], self.ys[j+1]))
                    quad = (ox[j,i], oy[j,i], ox[j+1,i], oy[j+1,i], ox[j+1,i+1], oy[j+1,i+1], ox[j,i+1], oy[j,i+1])
                    mesh.append((box, tuple(float(v) for v in quad)))
            s = s.transform(s.size, Image.Transform.MESH, mesh, BICUBIC)
        roll = float(self.spec.get("roll_deg", 0))
        if roll:
            period = float(self.spec.get("roll_period", 7.3))
            if period <= 0:
                raise ValueError("roll_period must be positive")
            s = s.rotate(roll * math.sin(TAU * t / period), resample=BICUBIC, expand=False)
        return s

    def draw(self, canvas, t, duration):
        a = pair(self.spec.get("center_start"), (.5, .5))
        b = pair(self.spec.get("center_end"), a)
        u = min(1, max(0, t / duration))
        if self.spec.get("ease", False):
            u = smooth(u)
        bx, by = pair(self.spec.get("bob"), (0, 0))
        period = float(self.spec.get("bob_period", 7.3))
        if period <= 0:
            raise ValueError("bob_period must be positive")
        phase = float(self.spec.get("bob_phase", 0))
        cx = (lerp(a[0], b[0], u) + bx * math.sin(TAU * (t / period + phase))) * self.w
        cy = (lerp(a[1], b[1], u) + by * math.sin(TAU * (t / period + phase + .25))) * self.h
        sprite = self.frame(t)
        canvas.alpha_composite(sprite, (round(cx - sprite.width / 2), round(cy - sprite.height / 2)))


class Water:
    """Soft downward glints and localized texture displacement on an authored waterfall."""
    def __init__(self, bg, config):
        bw, bh = bg.size
        polys = [[(round(float(x) * bw), round(float(y) * bh)) for x, y in poly]
                 for poly in config.get("polygons", [])]
        if not polys or any(len(p) < 3 for p in polys):
            raise ValueError("water needs at least one polygon of three or more normalized points")
        points = [p for poly in polys for p in poly]
        self.x = max(0, min(x for x, y in points) - 8)
        self.y = max(0, min(y for x, y in points) - 8)
        xmax, ymax = min(bw, max(x for x, y in points) + 8), min(bh, max(y for x, y in points) + 8)
        self.src = bg.crop((self.x, self.y, xmax, ymax))
        w, h = self.src.size
        if min(w, h) < 4:
            raise ValueError("Water polygon is empty")
        mask = Image.new("L", (w, h))
        d = ImageDraw.Draw(mask)
        for poly in polys:
            d.polygon([(x - self.x, y - self.y) for x, y in poly], fill=225)
        self.mask = mask.filter(ImageFilter.GaussianBlur(float(config.get("feather_px", 4))))
        strength = float(config.get("strength", 1))
        rng = random.Random(int(config.get("seed", 13)))
        self.glints = [(rng.uniform(0, w), rng.uniform(0, h), rng.uniform(.12, .30)*h*strength,
                        rng.uniform(.035, .105)*h, rng.randint(1, 3), rng.randint(12, 58)*min(1, strength),
                        rng.uniform(0, TAU)) for _ in range(int(config.get("glints", 45)))]
        self.strength = strength

    def draw(self, im, t):
        w, h = self.src.size
        xs, ys = list(range(0, w, 32)) + [w], list(range(0, h, 28)) + [h]
        def inv(x, y):
            return (x - 1.5 * self.strength * math.sin(y*.055 - t*5.6 + x*.04),
                    y - 3.8 * self.strength * math.sin(y*.063 - t*5.1 + x*.018))
        mesh = [((xs[i], ys[j], xs[i+1], ys[j+1]),
                 inv(xs[i], ys[j]) + inv(xs[i], ys[j+1]) + inv(xs[i+1], ys[j+1]) + inv(xs[i+1], ys[j]))
                for j in range(len(ys)-1) for i in range(len(xs)-1)]
        water = self.src.transform(self.src.size, Image.Transform.MESH, mesh, Image.Resampling.BILINEAR)
        gl = Image.new("RGBA", self.src.size)
        d = ImageDraw.Draw(gl)
        for x, start, speed, leng, width, opacity, phase in self.glints:
            y = (start + t * speed) % (h + leng * 2) - leng
            fade = min(1, max(0, (y + leng) / max(1, leng)), max(0, (h + leng - y) / max(1, leng)))
            a = int(opacity * fade * (.7 + .3 * math.sin(t*2+phase)))
            if a > 0:
                d.line((x, y-leng, x+1.5*math.sin(phase), y), fill=(230,248,255,a), width=width)
        water.alpha_composite(gl.filter(ImageFilter.GaussianBlur(.65)))
        water.putalpha(self.mask)
        im.alpha_composite(water, (self.x, self.y))


class Scene:
    def __init__(self, root, config):
        self.root, self.config = root, config
        self.w, self.h = int(config["width"]), int(config["height"])
        self.fps, self.duration = int(config.get("fps", 24)), float(config["duration"])
        bg_spec = config["background"]
        with Image.open(asset(root, bg_spec["path"])) as im:
            self.bg = im.convert("RGBA")
        self.bg_spec = bg_spec
        bw, bh = self.bg.size
        zoom = float(bg_spec.get("zoom", 1.15))
        if zoom < 1:
            raise ValueError("background.zoom must be >= 1")
        self.cw = min(bw, bh * self.w / self.h) / zoom
        self.ch = self.cw * self.h / self.w
        self.water = Water(self.bg, bg_spec["water"]) if bg_spec.get("water") else None
        self.layers = [Sprite(root, layer, self.w, self.h) for layer in config.get("layers", [])]
        p = config.get("particles", {})
        rng = random.Random(int(p.get("seed", 71)))
        speed = float(p.get("speed", .008)) * self.w
        self.particles = [(rng.uniform(-.05, 1.05)*self.w, rng.uniform(.05,.95)*self.h,
                           speed*rng.uniform(.6,1.4), rng.uniform(.001,.0023)*min(self.w,self.h), rng.uniform(0,TAU))
                          for _ in range(int(p.get("count", 0)))]

    def frame(self,t):
        base = self.bg.copy() if self.water else self.bg
        if self.water:
            self.water.draw(base, t)
        start = pair(self.bg_spec.get("pan_start"), (.1,.5))
        end = pair(self.bg_spec.get("pan_end"), (.9,.5))
        bob = pair(self.bg_spec.get("bob"), (0,.025))
        scale_t = min(1, max(0, t / self.duration))
        xx = np.clip(lerp(start[0],end[0],scale_t) + bob[0]*math.sin(TAU*t/12),0,1)
        yy = np.clip(lerp(start[1],end[1],scale_t) + bob[1]*math.sin(TAU*t/10.5),0,1)
        x, y = (base.width-self.cw)*xx, (base.height-self.ch)*yy
        canvas = base.transform((self.w,self.h), Image.Transform.AFFINE,
                                (self.cw/self.w,0,x,0,self.ch/self.h,y), resample=BICUBIC)
        for layer in self.layers:
            layer.draw(canvas, t, self.duration)
        if self.particles:
            ml = Image.new("RGBA", canvas.size)
            d = ImageDraw.Draw(ml)
            for x0,y0,speed,sz,phase in self.particles:
                x = (x0-t*speed+self.w*.05)%(self.w*1.10)-self.w*.05
                y = y0+self.h*.012*math.sin(t*.62+phase)
                a = round(10+30*(.5+.5*math.sin(t*.8+phase)))
                d.ellipse((x-sz,y-sz,x+sz,y+sz),fill=(255,235,183,a))
            canvas.alpha_composite(ml)
        fade_in = float(self.config.get("fade_in", .35))
        fade_out = float(self.config.get("fade_out", .65))
        gain = min(smooth(t/fade_in) if fade_in>0 else 1,
                   smooth((self.duration-t)/fade_out) if fade_out>0 else 1)
        if gain<.999:
            canvas=Image.blend(Image.new("RGBA",canvas.size,(0,0,0,255)),canvas,gain)
        return canvas.convert("RGB")


def render_segment(root, conf, start, end, output, threads):
    scene = Scene(root, conf)
    cmd = ["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{scene.w}x{scene.h}",
           "-r",str(scene.fps),"-i","-","-an","-c:v","libx264","-preset","veryfast","-crf",str(conf.get("crf",20)),
           "-pix_fmt","yuv420p","-threads",str(threads),str(output)]
    process = sp.Popen(cmd, stdin=sp.PIPE)
    try:
        for i in range(start,end):
            process.stdin.write(scene.frame(i / scene.fps).tobytes())
            if (i-start) % max(1,scene.fps*5) == 0:
                print(f"{output.name}: {i-start}/{end-start} frames",flush=True)
        process.stdin.close()
        if process.wait():
            raise RuntimeError(f"Encoder failed for {output.name}")
    except BaseException:
        process.kill()
        process.wait()
        raise
    return output


def validate(conf):
    w,h,fps = int(conf["width"]),int(conf["height"]),int(conf.get("fps",24))
    seconds = float(conf["duration"])
    if not (0 < w <= 3840 and 0 < h <= 3840 and w % 2 == 0 and h % 2 == 0):
        raise ValueError("width/height must be positive even dimensions, at most 3840 each")
    if not (12 <= fps <= 60 and math.isfinite(seconds) and seconds > 0):
        raise ValueError("fps 12–60, positive finite duration required")
    if not isinstance(conf.get("background"), dict) or not conf["background"].get("path"):
        raise ValueError("background.path is required")
    return w,h,fps,seconds


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--preview-seconds",type=float,default=None,help="Render only the beginning for motion/crop QA. Full timeline still controls movement.")
    p.add_argument("--jobs",type=int,default=1,help="Independent time segments, 1–4 CPUs/tasks (default 1)")
    p.add_argument("--overwrite",action="store_true")
    args=p.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("FFmpeg and FFprobe are required in the executor")
    if args.output.suffix.lower()!=".mp4":
        raise ValueError("output must end in .mp4")
    if args.output.exists() and not args.overwrite:
        raise FileExistsError("Output exists; choose a new version or explicitly use --overwrite")
    root = args.manifest.resolve().parent
    conf=json.loads(args.manifest.read_text(encoding="utf-8"))
    w,h,fps,length=validate(conf)
    seconds=length if args.preview_seconds is None else min(length,args.preview_seconds)
    if not math.isfinite(seconds) or seconds<=0:
        raise ValueError("preview must be positive")
    n=max(1,round(seconds*fps))
    actual=n/fps
    jobs=min(max(1,args.jobs),4,n)
    threads=max(1,min(4,(os.cpu_count() or 2)//jobs))
    output=args.output.resolve()
    output.parent.mkdir(parents=True,exist_ok=True)
    # Audio provided by an approved project/Sound workflow, not composed by this script.
    audio_path=None
    audio=conf.get("audio")
    if audio:
        audio_path=asset(root,audio["path"])
        info=json.loads(sp.check_output(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type","-of","json",str(audio_path)],text=True))
        if not any(s.get("codec_type")=="audio" for s in info.get("streams",[])):
            raise ValueError("Audio source has no audio stream")
        if float(info["format"]["duration"]) + .15 < actual:
            raise ValueError("Audio shorter than the render; extend/mix authorized audio first rather than silently repeating or padding it")
    with tempfile.TemporaryDirectory(prefix="fantasy-scene-",dir=output.parent) as td:
        tmp=Path(td)
        boundaries=[i*n//jobs for i in range(jobs+1)]
        segments=[tmp/f"seg_{i}.mp4" for i in range(jobs)]
        if jobs==1:
            render_segment(root,conf,0,n,segments[0],threads)
        else:
            with cf.ProcessPoolExecutor(max_workers=jobs) as pool:
                futures=[pool.submit(render_segment,root,conf,boundaries[i],boundaries[i+1],segments[i],threads) for i in range(jobs)]
                for f in futures: f.result()
        concat=tmp/"concat.txt"
        concat.write_text("\n".join(f"file '{s.name}'" for s in segments)+"\n",encoding="utf-8")
        cmd=["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(concat),"-map","0:v:0","-c:v","copy"]
        # Add audio input before mapping outputs (FFmpeg option scope).
        if audio_path:
            cmd=["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(concat),"-i",str(audio_path),
                 "-map","0:v:0","-map","1:a:0","-c:v","copy"]
            fade=max(0,min(float(audio.get("fade_out",.65)),actual))
            af=[f"volume={float(audio.get('gain_db',0))}dB"]
            if fade>0: af.append(f"afade=t=out:st={actual-fade}:d={fade}")
            cmd+=["-af",",".join(af),"-c:a","aac","-b:a","256k","-ar","48000"]
        cmd+=["-t",str(actual),"-movflags","+faststart",str(tmp/"final.mp4")]
        sp.run(cmd,check=True)
        sp.run(["ffmpeg","-v","error","-i",str(tmp/"final.mp4"),"-f","null","-"],check=True)
        os.replace(tmp/"final.mp4",output)
    print(json.dumps({"output":str(output),"width":w,"height":h,"fps":fps,"frames":n,"duration":actual,
                      "audio":bool(audio_path),"bytes":output.stat().st_size},ensure_ascii=False))


if __name__=="__main__":
    main()
