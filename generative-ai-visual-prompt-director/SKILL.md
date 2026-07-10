---
name: generative-ai-visual-prompt-director
description: Use when turning a complete visual brief into a platform-neutral AI image or video prompt, adapting one concept across platform families, or diagnosing and refining a generated result. Do not use for camera-only, color-only, acting-only, sound-only, or narrative-only requests; route those to the specialist skills.
license: Complete terms in ../LICENSE.txt
---

# Generative AI Visual Prompt Director

Turn a visual brief into a concrete production direction. Default to durable visual language; add platform-specific controls only when the user requests a known target and the controls are verified.

## Narrative Cinematic Mode

Activate Narrative Cinematic Mode for a film still, cinematic frame, movie
scene, story moment, or storyboard frame.
Required: read and follow `references/visual-prompt-framework.md` before
producing a prompt in Narrative Cinematic Mode.

For hybrid requests, intended image function decides. A story beat plus a
subject-environment relationship makes Narrative Cinematic Mode win over
portrait, editorial, or product defaults. Subject category alone does not decide
the mode. Preserve ordinary portrait and headshot workflows, clean editorial
workflows, and ordinary product workflows when scene construction is not asked.

Resolve spatial decisions before surface polish:

- **Physical camera position:** locate the camera relative to subject and set.
- **Subject-environment blocking:** place the subject within architecture and
  state how people, props, boundaries, or open space affect the action.
- **Depth strategy:** choose layered depth, deep focus, selective shallow focus,
  compressed space, or intentional flatness.
- **Focus plan:** name the focus anchor and focus behavior separately from lens.
- **Lens and distance:** state camera distance and field of view together.
- **Edge management:** deliberately choose contained, clean, open, obstructed,
  reflected, or optically falling edges.

For an extreme close-up (ECU), insert, reaction detail, or subjective fragment,
use a compact contract: story beat, physical camera relationship, focus anchor,
and deliberate crop or edge logic. Mark withheld spatial context as intentional.
Do not supply foreground clutter or a fake background.

## Reference Role Precedence

Assign identity, content, composition, pose, or style roles.
An identity-only portrait reference does not lock or force its crop, composition, camera, background, or lens.
A composition reference controls layout only when explicitly labeled or assigned for composition.

In Narrative Cinematic Mode, apply the anti-portrait guardrail: avoid portrait of
or editorial photo of as the opening phrase. Open with the story event and
spatial construction. Foreground, vignette, shallow focus, widescreen framing,
and a focal-length number are not mandatory cinematic devices. Avoid a generic
dark vignette; a clean or open edge remains valid.

For video with purposeful human movement, you **must read**
../modern-acting-performance-mastery/references/performance-direction-guide.md.
Carry objective, motion signature, environmental adaptation, and trajectory into
three to five observable performance anchors.

For any image or video with a visible person, apply the Behavior Intelligence
Pass: situation, intent, attention, action family, physical response, and one
consequence. For an image, choose a still-image decisive moment with readable
just-before and just-after evidence. For video, carry the same cause-and-effect
through the trajectory. Do not invent backstory when a minimal observable
assumption is enough.

## Token Routing

Read only what the task needs:

| Need | Read |
| --- | --- |
| Build the prompt from first principles | [visual-prompt-framework.md](references/visual-prompt-framework.md) |
| Choose precise visual terms | [visual-language.md](references/visual-language.md) |
| Adapt to a platform family | [platform-adaptation.md](references/platform-adaptation.md) |
| Diagnose a weak result | [iteration-and-troubleshooting.md](references/iteration-and-troubleshooting.md) |
| See complete image/video examples | [examples.md](references/examples.md) |

Route specialist-only requests instead of duplicating them: [camera and composition](../cinematic-camera-composition-director/SKILL.md), [color and look](../cinematic-color-look-development/SKILL.md), [acting and performance](../modern-acting-performance-mastery/SKILL.md), [ethical representation](../ethical-character-representation/SKILL.md), [narrative analysis](../short-film-artistic-narrative-analysis/SKILL.md), or [soundscape](../cinematic-music-soundscape-design/SKILL.md). Use a platform-specific sibling only when the user names that target: [GPT Image 2](../gpt-image-2-photoreal-synthesis/SKILL.md) or [Seedance video](../seedance-cinematic-prompt-director/SKILL.md).

## Workflow

1. Identify output mode: still image, single video shot, sequence, or prompt review.
2. Extract intent, subject/action, environment, composition, lighting, color, material, mood, references, and hard constraints. Ask only when missing information would materially change the result; otherwise state assumptions.
3. Resolve conflicts. Apply the Ref-over-Text rule: ensure the text prompt does not contradict or redundantly repeat details already present in active reference images. Prioritize identity and required content before style detail.
4. For video, add initial state, motion, camera behavior, timing, continuity, end
   state, and context-responsive performance when people move. For cinematic
   images, place the decisive story moment and spatial construction before
   material or style detail.
5. Write one coherent master prompt using observable visual instructions, not tag soup or vague praise words.
6. Add exclusions as concise risk controls. Adapt syntax only for a verified target.
7. When refining, change one failing variable at a time and preserve successful elements.

## Output Shape

Follow the user's requested format. For an unrestricted request, read [visual-prompt-brief.md](templates/visual-prompt-brief.md) and return:

- `Assumptions`
- `Master prompt`
- `Exclusions / risk controls`
- `Platform adaptation notes`
- `Controlled variants` (2-3 only when useful; label the single changed variable)
- `Next refinement test`

For prompt-only, JSON, table, or other constrained output, include only the fields that fit that format. Do not add commentary the user excluded.

## Quality Gate

Before finalizing, verify that the prompt is concrete, internally consistent, physically and temporally plausible, respects the Ref-over-Text rule (avoiding text conflicts with active references), and is appropriate to image or video. Reference roles must be explicit: content, composition, style attributes, or identity. Do not promise unsupported controls, present guesses as facts, or imitate a living artist by name when visual attributes can express the intent.
