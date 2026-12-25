# Production playbook

Use this reference for both new episodes and revisions. The asset and story design is reusable; the chosen character, world, tool availability and publishing targets belong to each project.

## A. Episode brief and approval checkpoint

Capture only the fields needed for the next delivery; use prior approved project context when available.

- Series/episode title; audience and purpose (relaxation, focus, short-form delight).
- Format, duration, resolution, frame rate, aspect ratio. For a new technique validate a 30–60 s scene before investing in a long episode. For a requested full episode do not silently replace it with a preview.
- Character anchor and design locks; vehicle/accessories; one-sentence location. Identify exact references by verified filename/title and source, not guessed path or private IDs in a shared skill.
- Design a destination, a visual throughline, a small event (travel, discovery, rest), emotional arc and end state.
- List original assets and what to reuse, permissions, crop-safe framing, foreground/midground/background, movement vector, animation cues, and music/SFX timeline.
- Establish budget/time and capabilities; disclose when a full 3D rig, long render or video-gen functionality is unavailable. Preserve no-face/no-dialogue preference if applicable.

## B. Horizontal: a world worth staying in

Example 12-minute episode outline (adapt timings):

| Time | Experience |
|---|---|
| 0:00–0:30 | Immediate charming mascot and clear destination, memorable musical phrase, no slow title card. |
| 0:30–3:00 | Travel, weather/parallax and environmental motion, no busy cuts. |
| 3:00–6:00 | A new view, landmark or small discovery with a related but different music theme. |
| 6:00–9:00 | Rest or transition to a distinct setting, quieter instrumentation and ambience. |
| 9:00–12:00 | Gentle new scene/return or conclusion, natural decay; if loop requested, plan the seam intentionally. |

Don't make a 12-minute project by stretching a 36-second scene to 12 minutes unchanged. Build longer sequences with subtle cycles in individual scenes, distinct moments, scene layouts, and different original pieces. Place transitions on musical phrase boundaries; prefer gentle match cuts or motivated crossfades. Avoid a flood of similar episodes with surface-only changes. Design for listening even when the viewer isn't watching.

## C. Vertical: a mini-adventure worth stopping for

Design the shot for 9:16 first, not as an automatic center crop. Keep key details readable on a phone. Give the mascot a larger proportion of the frame, often roughly half the width, and put the action/object toward the center. Preserve comfortable headroom and negative space; avoid the app controls/description areas at right and bottom (verify export in a mobile-safe preview rather than assuming an exact UI layout).

Example 30-second structure:
- 0–2 s: instantly legible hook, cute face and an anomalous event/object.
- 2–8 s: orient toward the object; an expression/choice that needs no speech.
- 8–20 s: outcome develops via one or several purposeful movements/shots; brief matching musical/SFX cue.
- 20–30 s: rewarding, understandable visual resolution or intentional smooth return to the beginning.

Example: a butterfly lands near the mascot's nose; eyes follow it, an ear twitches, the mascot reacts, the butterfly rejoins a group. This is a new episode arc, not a rigid template for every short. Use diverse discoveries, settings, emotions and payoffs. Do not promise an artificial cliffhanger or bait-and-switch. Maintain brand calm rather than aggressive cuts or loud effects. Time music to the action, no text needed unless it helps comprehension.

## D. Consistency and layering

Use one approved anchor, not multiple independent re-generations of the same face. Record views/expressions, silhouette, relative proportions, eye color, ear/tail design, palette, scarf/accessories and scale. For expression cels generate an edit of the approved asset only changing the required features; inspect eye placement and registration. Feather only the changing region when comping. Prefer an alpha-transparent complete sprite and a background with no duplicate characters. For a new destination create a landscape plate with room for camera overscan and the sprite's position.

Assign distinct layers:
- Far world: directional camera track with restrained bob.
- Midground clouds/scenery: faster travel for depth. Animate waterfalls/foliage within their own masked zones without shifting rocks or buildings.
- Vehicle and mascot: linked path, gentle coordinated bob and roll; independently rig ears, blink, tail, fabric, breathing, lantern or other details.
- Foreground mist and particles: move more quickly, keep face visible; smooth alpha, no repeating visibly tiled elements.

Avoid implying an image-deformation method can generate true new 3D viewpoints. If the user asks for more natural movement, improve separate eye/pose cels, localized deformation, direction and environment first; use an authorized character-rig/video tool when available for genuinely articulated pose changes and simulated fur.

## E. Audio production and technical check

Generate music as complete original arrangements, not generic repeated bars. Prompt with mood, tempo, instrument choices, progression, and timed sections. For extended videos build a set of distinct complementary tracks; match levels and crossfade when needed without masking a cadence. Preserve dynamics. Use environmental sounds that belong to the image, not constant loud sound effects. On short-form actions, use selected synchronized sounds (a soft flutter, shimmer, gentle pop, wood movement) only where needed.

Aim for comfortable rather than maximum loudness (e.g. approx -16 to -18 LUFS integrated for a quiet ambience master when fitting its dynamics; peaks below roughly -1 dBTP). Treat these as starting points, not hard platform requirements. Level-match variants for A/B testing; do not alter music unnecessarily; alert when an unusually quiet or clipped source affects quality. Check that no unrequested lyrics, harshness, unexpected silence, abrupt joins or loops are present when audible. An analyzer is not a substitute for listening. If audio perception is unavailable, inspect decoding, duration, RMS/peaks, silence and fades, and have the user judge musical quality.

## F. Render and review

Prefer a preview of risky motion before rendering minutes/hours of media. Use the bundled scene renderer only for layered 2.5D assembly, not image invention. Render a short test at final crop. For longer episodes, render varied scenes separately and consolidate with intentional transitions and properly timed score/ambience; retain intermediate files only as needed. Prefer 1920x1080 or 1080x1920 at 24/30 fps, H.264 + AAC, faststart MP4, unless user requests otherwise. For long tests, estimate compute from a short segment; cap preview appropriately and be honest if the full requested artifact cannot be completed.

Review:
- First 1–3 s interest, frame-safe composition, character face fully visible, no missing/clipped edges or alpha seams.
- Representative early/mid/late frames, on either side of joins and at actual blink/action frames.
- Continuity of pose and details; no flickering face, ghosting, random identity changes, warped background objects, backwards landscape motion.
- Directional motion, depth separation, natural variability and no mechanical oscillation that distracts the viewer.
- Sound length, natural fades, loudness and true/sample peaks, no clipping, correct mapping.
- Use ffprobe for stream metadata and duration; decode entire final MP4 using ffmpeg -v error -i FILE -f null -, then verify size/path before delivery.
- If the user asks for platform-ready media, prepare the requested horizontal and separately framed vertical titles/thumbnails/edits; don't publish without authorization; check current official policies rather than making policy promises.

Useful feedback prompts: "Would you keep it on for 30 minutes?", "Which second would you swipe away?", "Would you replay it?", "What motion feels artificial?", "Is it visually consistent?", "Which instrument or frequency feels tiring?" Compare versions while holding unrelated elements constant (e.g. reuse approved score during animation revision). Document what is actually approved.

## G. Practical long-form assembly

Plan a complete duration, not an indefinite short loop. For a 10-minute episode, for example, commission four distinct original 156-second tracks with a shared mood and different melodic/instrumental development; three 8-second overlaps give exactly 600 seconds. Use the available Sound generation duration limits (check actual tool); if the tool returns shorter or longer tracks, adjust the edit and phrase-aligned overlaps instead of asserting a precise result. Do not repeat one short motif across the whole episode. If generation tools or remaining included usage cannot support the requested scope, provide a transparent smaller proof or ask the owner before changing scope; never buy credits. If Sound is unavailable, follow governing music rules for genuinely original alternate composition methods; be explicit about the fallback. Use only authorized image assets if image generation is unavailable.

Render separately authored scenes with identical dimensions, frame rate, codec and pixel format. Omit per-scene audio when preparing a continuous master; set `fade_in: 0` and `fade_out: 0` at ordinary internal cut points. Reserve fades to/from black for intentional dramatic beats, not every scene. Keep total picture time consistent with the score. For matching clips, use a concat manifest of verified paths (relative to the manifest and correctly escaped):

```text
file 'scene-01.mp4'
file 'scene-02.mp4'
file 'scene-03.mp4'
file 'scene-04.mp4'
```

Example hard-cut picture assembly and phrase-aligned soundtrack transition (working filenames only; check inputs first):

```bash
ffmpeg -v error -f concat -safe 0 -i scenes.txt -map 0:v:0 -an -c copy picture.mp4
ffmpeg -v error -i track-01.wav -i track-02.wav -i track-03.wav -i track-04.wav \
  -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a1];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[a2];[3:a]aformat=sample_rates=48000:channel_layouts=stereo[a3];[a0][a1]acrossfade=d=8:c1=tri:c2=tri[b];[b][a2]acrossfade=d=8:c1=tri:c2=tri[c];[c][a3]acrossfade=d=8:c1=tri:c2=tri[m]" \
  -map "[m]" -c:a pcm_s16le score.wav
ffmpeg -v error -i picture.mp4 -i approved-final-mix.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 192k -movflags +faststart master.mp4
```

Mix any separately generated ambience and story-timed effects with the score at appropriate gains to create approved-final-mix.wav; it may instead be the score alone. Inspect track lengths and overlaps, trim or revise picture/music to match before muxing (do not silently hide a duration mismatch), level-match, assess peaks and make a short transition proof. If clip stream parameters differ, normalize them in a safe re-encode before concat. A visual crossfade requires overlapping shot timing (e.g. use FFmpeg xfade with normalized timebase/format and offsets chosen from actual clip durations); subtract overlaps from the planned total. Preview all joins, inspect the assembled audio and decode the full final output. Do not use these examples as automatic music-generation code.
