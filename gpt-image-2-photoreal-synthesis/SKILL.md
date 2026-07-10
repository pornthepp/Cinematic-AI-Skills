---
name: gpt-image-2-photoreal-synthesis
description: Use when creating, reviewing, or optimizing text prompts for OpenAI GPT Image 2, photoreal product images, portraits, editorial images, typography prompts, brand-consistent image prompts, visual realism, anti-slop prompt cleanup, or iterative prompt refinement.
license: Complete terms in LICENSE.txt
---

# GPT Image 2 Photoreal Synthesis

Create precise text prompts for realistic, controlled, non-sloppy GPT Image 2
images.

## Narrative Cinematic Mode

Activate Narrative Cinematic Mode for a film still, cinematic frame, movie
scene, story moment, or storyboard frame.
Required: read and follow `references/photoreal-prompt-framework.md` before
producing an image prompt in Narrative Cinematic Mode.

For hybrid requests, intended image function decides. A story beat plus a
subject-environment relationship makes Narrative Cinematic Mode win over
portrait, editorial, or product defaults. Subject category alone does not decide
the mode. Preserve ordinary portrait and headshot workflows, clean editorial
workflows, and ordinary product workflows when scene construction is not asked.

Resolve spatial decisions before skin, texture, lighting polish, or realism tags:

- **Physical camera position:** locate the camera relative to subject and set.
- **Subject-environment blocking:** place the subject inside architecture and
  state how people, props, boundaries, or open space affect the action.
- **Depth strategy:** choose layered depth, deep focus, selective shallow focus,
  compressed space, or intentional flatness.
- **Focus plan:** name the focus anchor and behavior separately from lens choice.
- **Lens and distance:** state camera distance and field of view together.
- **Edge management:** choose deliberate containment, clean or open edges,
  obstruction, reflection, shadow, or subtle optical falloff.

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
spatial construction. Foreground and vignette are not mandatory and must be
motivated when used. Avoid a generic dark vignette; shallow focus is not a depth
strategy by itself, and a clean or open edge remains valid.

When a person is visible, use the acting guide to turn the scene into observable
behavior: situation, intent, attention, action family, physical response, and a
consequence. For a still image, choose a decisive moment with readable just
before and just after evidence instead of an emotion adjective on a neutral pose.

## Token Discipline

Start here. Read only the reference that matches the task:

| Need                                                                                | Read                                       |
| ----------------------------------------------------------------------------------- | ------------------------------------------ |
| Photoreal prompt structure for portrait, product, editorial, text, and brand images | `references/photoreal-prompt-framework.md` |
| Visual review, anatomy/text/material fixes, iterative prompt refinement             | `references/visual-refinement-loop.md`     |
| Full worked examples: product photo, editorial portrait, refinement loop            | `references/examples.md`                   |
| GPT Image 2 specific behaviors, limitations, typography, multi-turn editing         | `references/model-quirks.md`               |
| Camera angles, shot size, composition rules, lens physics, camera height            | `../cinematic-camera-composition-director/references/shot-composition-guide.md` |
| Advanced camera composition, blocking, layout, multi-layered depth                  | `../cinematic-camera-composition-director/references/advanced-techniques.md` |
| Color look development, palettes, colorist grading layers, zone shading             | `../cinematic-color-look-development/references/advanced-techniques.md` |
| Physical character behavior, posture, joint/limb contact points, expressions        | `../modern-acting-performance-mastery/references/performance-direction-guide.md` |
| Cultural, historical, or gender-safe character representation guidelines           | `../ethical-character-representation/references/representation-review-guide.md` |

## Quick Workflow

1. Determine the image goal and mode: narrative cinematic still, product,
   portrait, editorial still, typography, brand image, or prompt cleanup.
2. Identify the subject, material, environment, lighting, camera feeling, color,
   and realism details. **Consult sibling cinematic skills (composition, color look development, acting performance, ethical representation) to ensure professional cinematic control.**
3. For Narrative Cinematic Mode, put story moment, camera position, blocking,
   depth, focus, distance/FOV, and edges before surface realism. Otherwise keep
   the mode-appropriate clean workflow. Write a production brief, not tag soup.
4. Use positive constraints: say exactly what should appear, where, and how.
5. If reference images are used, apply the Ref-over-Text Rule: map filenames to placeholders in a `REFERENCE INPUTS` block, provide a cinematic photoreal style override, and ensure the prompt only describes actions or changes without repeating/contradicting what is in the reference.
6. Avoid Stable Diffusion and Midjourney-specific syntax unless the user explicitly switches pipelines.
7. If reviewing an image result, revise only the failing visual parts of the prompt.

## Output Shape

Read `templates/image-prompt.md` first. Fill in the skeleton and each field:

- `Subject and action` — who or what, doing what, where in frame
- `Material, texture, identity` — surface quality, product details, character signals
- `Environment and context` — physical setting, depth, and background logic
- `Lighting` — source, direction, quality, color temperature
- `Camera, lens, framing` — shot size, angle, lens feeling, composition
- `Color and mood` — palette, realistic imperfections, exact text if needed
- `Risk notes` — anatomy risk, text accuracy, material plausibility
- `Refinement pass` — prompt delta if the first result needs correction

## Quality Gate

The prompt should be filmable, physically plausible, specific, and strictly follow the Ref-over-Text Rule (ensuring no text-to-reference conflicts, proper style override block, and placeholder mapping). Do not rely on "secret tokens" or model folklore when an explicit visual instruction is clearer.
