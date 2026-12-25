# Layered 2.5D scene renderer

Use `scripts/render_scene.py` to compose **existing original/authorized imagery** into video. It consumes a JSON manifest and never generates musical content, reconstructs a missing character, or edits source files in place. It needs Python 3, Pillow, NumPy, FFmpeg and FFprobe; check tools before rendering. Use the available authorized image-generation workflow for new artwork/expression cels. For true articulation, use a suitable authorized video or rigging tool; this renderer only provides 2D deformation, compositing and parallax.

## Setup and run

1. In the current project work area, resolve verified local asset paths. Do not hard-code paths from previous sessions. In the manifest, use paths relative to the JSON file (or verified absolute paths).
2. Design composition for the actual ratio. For 16:9 use a wide overscanned background, for 9:16 choose a genuinely vertical plate/composition. Prepare RGBA sprite and optional registered expression cel. Inspect the source dimensions, alpha and exact region locations.
3. Create a config of the form below. Measure normalized regions against the actual source image; these example coordinates are illustrative, not valid for every design. Adjust movement strength on a short preview.
4. Run a small preview before full rendering:

```bash
python3 /verified/path/to/cozy-fantasy-video/scripts/render_scene.py scene.json --preview-seconds 4 --jobs 2 --output preview.mp4
python3 /verified/path/to/cozy-fantasy-video/scripts/render_scene.py scene.json --jobs 3 --output scene-master.mp4
```

Only preview the beginning using --preview-seconds. Configure an early blink/cue for verification. Full-timeline motion is preserved in the preview. The full render can be split into independent, time-continuous segments with --jobs 1–4; use a reasonable number for the current executor. Choose a fresh output/version; existing outputs are protected unless --overwrite is supplied deliberately. The tool validates the complete video decode and prints output dimensions, frames, duration, audio presence and bytes. Independently inspect a frame around the blink, representative start/middle/end frames, verify audio loudness and review motion before delivery. Save through Library when requested/default per Library skill.

## Manifest example

```json
{
  "width": 1920,
  "height": 1080,
  "fps": 24,
  "duration": 36,
  "crf": 20,
  "fade_in": 0.35,
  "fade_out": 0.65,
  "background": {
    "path": "assets/world-plate.png",
    "zoom": 1.2,
    "pan_start": [0.05, 0.50],
    "pan_end": [0.95, 0.50],
    "bob": [0, 0.025],
    "water": {
      "polygons": [
        [[0.66,0.38],[0.72,0.38],[0.70,0.66],[0.64,0.69]]
      ],
      "feather_px": 4,
      "strength": 1,
      "glints": 45,
      "seed": 13
    }
  },
  "layers": [
    {
      "path": "assets/cloud-bank.png",
      "width": 0.65,
      "opacity": 0.42,
      "center_start": [1.15, 0.80],
      "center_end": [-0.30, 0.80],
      "bob": [0, 0.008],
      "bob_period": 13
    },
    {
      "path": "assets/mascot-vehicle.png",
      "width": 0.43,
      "center_start": [0.34, 0.57],
      "center_end": [0.40, 0.57],
      "bob": [0.005, 0.014],
      "bob_period": 7.3,
      "roll_deg": 1.15,
      "roll_period": 7.3,
      "zones": [
        {"center":[0.13,0.53],"sigma":[0.10,0.085],"amplitude":[0.026,0.015],"period":3.3,"phase":0.1,"anchor":[0.29,0.62],"anchor_radius":0.11},
        {"center":[0.29,0.50],"sigma":[0.06,0.05],"amplitude":[0.009,0.016],"period":1.8},
        {"center":[0.51,0.19],"sigma":[0.07,0.06],"amplitude":[0.003,0.003],"period":2.7}
      ],
      "blink": {
        "path": "assets/mascot-eyes-closed.png",
        "times": [2.8,7.25,11.9,17.2,17.67,23.4,29.0,33.2],
        "close_seconds": 0.13,
        "hold_seconds": 0.045,
        "open_seconds": 0.155,
        "patches": [
          {"center":[0.559,0.385],"radius":[0.077,0.100],"tilt":0.24},
          {"center":[0.733,0.325],"radius":[0.066,0.096],"tilt":0.24}
        ]
      }
    },
    {
      "path": "assets/cloud-bank.png",
      "width": 0.8,
      "opacity": 0.32,
      "center_start": [1.10, 1.03],
      "center_end": [-0.45, 1.03]
    }
  ],
  "particles": {"count": 18, "speed": 0.008, "seed": 71},
  "audio": {"path": "audio/approved-final-mix.wav", "gain_db": 0, "fade_out": 1.0}
}
```

## Meaning and constraints

- **width/height**: positive even pixels, up to 3840 each. 1920×1080 or 1080×1920 is recommended for final; smaller even dimensions for efficient proofs. **fps** 12–60, duration positive.
- **background**: plate covers the canvas by cropping/zooming. pan coordinates are fractions of remaining overscan: pan_start=[0.05,0.5] and pan_end=[0.95,0.5] make scenery glide left when the boat travels right; reverse only when direction changes. bob is a small normalized movement within the available overscan. Zoom >=1; inspect the edges of the whole path. The terrain itself is still artwork, not a 3D world.
- **water** optional: polygon(s) of normalized background coordinates tightly around water only; feather edges. Add gentle localized flowing texture and downward translucent glints. If the polygon contains stone/trees, adjust to avoid warping them.
- **layers**: in back-to-front order; each must be transparent image (RGBA or PNG with transparency). width = fraction of canvas width of the original sprite image, including alpha margins, and center_start/end use normalized screen coordinates. Offscreen centers permitted for incoming and outgoing cloud layers. Bob normalized to screen dimensions and roll in degrees. Optional ease true for smoothstep path (otherwise linear).
- **zones** optional: localized motion-field center and sigma in normalized original sprite coordinates. amplitudes are normalized to sprite width/height; choose small values, usually 0.003–0.03. period in seconds, phase and phase_y in cycles. anchor/anchor_radius pin the motion near a joint. Preview independently: if a tail zone also bends boat/blanket, narrow the zone and pin attachment. Do not expect these subtle warps to rotate a character or create independent skeletal poses.
- **blink** optional: edited original sprite with identical dimensions and registration, only eye appearance changed. times in seconds when the lids close, close/open durations, hold. Each patch center and radius are normalized to original sprite dimensions, tilt sets diagonal eyelid wipe direction. Optional source_center and source_scale align the edited cel if minor placement differs. Use adequate radius to cover the original open-eye iris while excluding nose/mouth; inspect partial and fully closed frames. The renderer uses a feathered moving opaque eyelid mask, not a whole-eye opacity crossfade. For more intricate motions make a registered pose sequence/rig with an appropriate tool.
- **particles** optional: subtle wind motes, default zero. speed normalized to canvas width per second, negative for opposing wind; use sparingly.
- **audio** optional: *existing* approved original mix with adequate duration. The renderer checks for an audio stream and duration and refuses a substantially shorter source. It does not repeat tracks, generate music, normalize dynamics, or synthesize replacement audio. Prepare original audio/SFX through the Sound-approved workflow, mix separately, use gain_db conservatively and review peaks; fade_out seconds for clean excerpt ending.
- **Multiple scenes**: generate separate assets and per-scene manifests, render verified clips, edit/concat with intentionally timed transitions and score/SFX. This tool assembles one continuous 2.5D scene. For short narrative action, use new registered pose cels/shot layouts under the playbook, not a template that merely repeats the same drift. For long episodes avoid rendering a huge single template without quality testing.

## Vertical setup

Change canvas to 1080×1920, choose a vertical-original plate or responsibly reframe with meaningful overscan, and enlarge mascot layer width (often around 0.5–0.8 including vehicle). Keep eyes/interactive object and payoff within the central mobile-safe composition. Recalculate any water masks against the particular new background; check edges and negative-space for UI. A short-form episode needs a clear action and payoff beyond passive drifting; create a sequence of original visual beats or poses instead of misrepresenting this one-scene renderer as a full narrative-animation engine.
