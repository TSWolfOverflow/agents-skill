---
name: cozy-fantasy-video
description: Produce original cozy fantasy ambience videos, 2.5D cozy character animation, animated lo-fi/acoustic music worlds, and distinct vertical mini-adventures for YouTube, Shorts, TikTok, Instagram Reels and Facebook Reels. Use when designing or rendering a charming mascot, fantasy journey, consistent character and moving environment, long relaxing music video, short 9:16 story, episode package, or improving an earlier scene from user feedback. Supports continuing an established universe (including Farwake Atlas/Pippin) or starting a different original universe; produces practical media deliverables rather than just concepts.
---

# Cozy Fantasy Video Studio

## Establish the project and the next deliverable

1. Respect the latest user request, budget, duration, aspect ratio, audience, and approved creative feedback first. Preserve approved assets, character identity and production workflow. Read relevant prior chat/user-provided project materials and current versions of existing files if necessary. Resolve assets through authorized local files or the Library skill; never assume a prior session's absolute paths or file access. Ask for missing references if exact continuity matters. A colleague using this skill should be able to start a new universe without access to anyone else's files.
2. Identify the requested deliverable: a concept, a short proof, one full horizontal episode, a vertical mini-adventure, a multi-platform package, or a revision. For an approved concept, execute rather than repeatedly asking for preferences. Ask only for material unknowns (e.g., character identity, paid service authorization, publishing approval).
3. Use the [production playbook](references/production-playbook.md) for the design, music, asset, and review process. Use [motion configuration](references/motion-config.md) when composing image layers into animation with the bundled renderer. For Pippin or Farwake Atlas, read the optional [project profile](references/farwake-atlas-profile.md); never impose that brand on unrelated projects.
4. Write an internal episode brief before generating: title, world/location, character reference, direction of movement, shot list and timing, distinct actions, music arc and SFX cues, horizontal/vertical composition, required assets and export sizes. Keep production feasible with the user's tools, time and budget. Do not spend money, sign up for services, or publish unless explicitly authorized. Do not promise platform income.

## Choose format by viewer intent

| Format | Default for new projects | Experience |
|---|---|---|
| Horizontal proof | 30–60 seconds, 16:9 | Validate character, motion, scenery and music. |
| YouTube ambience episode | Start 10–15 minutes; aim for 20–30 minutes once sustainable, 16:9 | Calm immersion; coherent locations and diverse, flowing music. |
| Vertical mini-adventure | Often 20–45 seconds; adjust to platform and request, 9:16 | Immediately legible cute action, tiny narrative, satisfying outcome. |
| Extended compilation/live | After a substantive, varied original library exists | Long listening experience, seamless transitions, not a repeated short clip. |

These are production hypotheses, not measured optimal lengths. Follow explicitly requested lengths. Verify current platform policy/limits on official sources when relevant; use real analytics after publication to adjust strategy.

**Do not simply crop the horizontal episode for vertical discovery.** Create a vertical-safe composition with the mascot dominant, clear action in the first 1–2 seconds, setup, small surprise or choice, and payoff. Preserve charm and gentle pacing. Keep focal action and essential captions away from the right/bottom interface overlays; preview the actual crop. A narrative can be visual only. Cut between shots only when the action advances, not for arbitrary stimulation.

## Generate and animate original assets

- Design an original mascot and original world, not an imitation of an existing protected character, artwork, game, level, or soundtrack. Prefer an approved reference image and a project character bible (silhouette, eyes, fur/skin, proportions, palette, outfit, accessories, scale). Keep the same anchor reference across scenes; use visible references when generating variants. If exact assets are missing, do not quietly substitute a look-alike.
- Generate original imagery through the available image-generation skill/tools. For compositing generate separate scenery plates with overscan, the isolated character/vehicle on transparent RGBA, tightly registered gesture/expression cels, and transparent cloud/foliage/foreground layers as appropriate. Inspect alpha edges, registrations, consistency, and framing before rendering. Keep original assets intact.
- Prefer an available authorized video/animation tool if it can satisfy identity continuity and motion; otherwise render layered 2.5D animation, e.g. `scripts/render_scene.py` with a per-scene JSON config (see [motion configuration](references/motion-config.md)). Do not pretend this is 3D rigging or full simulation. Use motion zones, expression cels and distinct parallax speeds, not a static slideshow or a single simple pan. Avoid visible ghosting, disjointed repeated movements, harsh jitter and distortion of the mascot.
- Align camera direction with the vehicle/character (moving right means landscape tracks left); far scenery moves slower than near cloud/foreground layers. Animate environmental action (water glints, cloud drift, foliage/wind) and micro-actions (irregular blinks, breathing, scarf/ear/tail movement). Use the rig/pose method appropriate to the asset; a full-body animation/turn requires a real rig or suitable generation capability. Be honest about limitations.
- For long episodes, plan several substantive locations/activities and music sections; use calm repeated motion cycles within a scene when appropriate, with variation and clean transitions. Avoid mechanically duplicating the same short clip for the entire runtime or a series of near-identical templates.

## Music and audio

- Prefer the Sound/audio-generation skill for original music and sound effects when available; follow its procedures for generation, retrieval, review and delivery. Reuse only authorized user-provided or project-owned audio when appropriate. Never retrieve or reconstruct protected music, hooks, or distinctive passages; do not use third-party music generators as a workaround.
- Write an audible arc rather than a repeated loop: memorable theme, complementary phrases, changing harmony/texture, gentle peaks and release. Choose mellow acoustic guitar, felt piano, cello or chamber textures as suited to the world. Avoid piercing highs, aggressive drums, unchanged ostinatos and abrupt level jumps. Keep long listening comfortable; use multiple original tracks for long episodes.
- Generate ambience/SFX separately where appropriate: soft wind, water, birds, fabric/wood, action cues, etc. Mix subtly; don't let effects mask the music. Fit audio to the rendered runtime, natural ending or deliberate loop with clean joins. Preserve original stems; level-match comparative tests with gain rather than excessive compression. See [production playbook](references/production-playbook.md) for technical review.

## Deliver, check and iterate

- Render the requested video or other agreed artifact, not just prompts. Use a safe new filename/version. Inspect representative frames and motion (especially blink, pose changes, ends, parallax, vertical focal crop and joins). Check decoding, duration, dimensions, frame rate, audio presence, levels/peaks, and unexpected silence. Listen when the model/tool supports it; otherwise disclose that subjective audio judgment was not possible. Never claim a subjective audiovisual check that did not occur.
- Preserve a reviewable master (typically MP4 H.264/AAC, 1080p, 24 or 30 fps), along with selected source/project artifacts if requested. Follow the Library skill for saved deliverables; link the exact verified path. Keep drafts and temporary generating assets separate. Avoid unnecessary huge duplicates and unsupported links.
- For publishing, prepare one horizontal master plus purpose-built vertical clips from episode ideas/approved assets; avoid watermarks. Prepare useful titles/descriptions, thumbnails and upload checklist if requested. Only post on explicit instruction. Verify current policy/eligibility, originality and AI disclosure requirements on official sources where applicable; no monetization guarantees.
- Explain what was made, key creative choices and material limitations (e.g., still-layer deformation rather than real 3D fur, no subjective audio review, incomplete long version). Ask for focused feedback: cute/consistent identity, natural movement, first-seconds hook, whether viewers would replay/listen longer, and when boredom starts. Treat one viewer's response as useful feedback, not market proof; test real retention/completion, replay and saves/share data after releases. Record accepted changes in the project's current brief/manifest or conversation so future turns use them.
