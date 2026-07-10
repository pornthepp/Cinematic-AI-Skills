# Narrative Cinematic Composition Design

## Goal

Make cinematic story-image prompts produce frames that read as film scenes rather than polished portrait, editorial, or landscape photography. The change concerns camera placement, blocking, spatial depth, focus hierarchy, and edge framing. It does not prescribe a color grade.

## Scope

Apply one shared composition contract across:

- `cinematic-camera-composition-director`
- `generative-ai-visual-prompt-director`
- `gpt-image-2-photoreal-synthesis`

Update their entry instructions, relevant references, templates, examples, and troubleshooting guidance. Preserve ordinary portrait, product, typography, and clean editorial workflows when cinematic storytelling is not requested.

## Root Cause

The repository contains useful composition vocabulary, but treats depth, blocking, and foreground framing as optional choices. Downstream prompt skills then prioritize subject identity, surface realism, and lighting before they establish a filmable camera position. This allows a prompt to be attractive and photorealistic while still behaving like a portrait or location photograph.

## Narrative Cinematic Mode

Activate this mode when the request asks for a film still, cinematic frame, movie scene, story moment, dramatic scene, shot, storyboard frame, or clearly narrative image.

Do not activate it automatically for studio portraits, headshots, product images, typography, catalog images, or clean editorial photographs unless the user also asks for cinematic scene construction.

## Shared Composition Contract

Every Narrative Cinematic Mode prompt must make these decisions before surface polish:

1. **Story beat:** State the single readable moment and what the audience should feel or understand.
2. **Camera position:** Place the camera in physical relation to the set and subject, such as outside a doorway, behind a seated character, low beside a table, or across a room through glass.
3. **Subject-environment blocking:** State where the subject sits or moves within the architecture and how props, people, or boundaries affect the frame.
4. **Depth strategy:** Choose layered depth, deep-focus staging, selective shallow focus, compressed space, or intentional flatness. When planes are used, make them carry spatial or story information rather than decoration.
5. **Focus plan:** Name the focus anchor and describe how clarity falls toward nearer or farther planes. Shallow depth of field alone is insufficient.
6. **Edge containment:** Manage the edges deliberately through architecture, occlusion, shadow, reflection, optical falloff, clean negative space, or an intentionally open edge. No visible framing device is required. Do not apply a heavy digital vignette by default.
7. **Lens and distance:** Describe camera distance and field of view together. Camera position determines perspective; focal length determines field of view from that position. If the camera moves to preserve subject size, the distance change creates expanded or compressed spatial relationships. State the assumed format or full-frame equivalent when millimeter values matter.
8. **Image hierarchy:** Put composition and spatial relationships before skin, texture, resolution, or beauty language in the assembled prompt.

Every cinematic story frame must declare a depth strategy. When layered depth is chosen, prefer two or more independent cues such as overlap, size change, converging architecture, atmospheric separation, reflection layers, differentiated focus planes, or lighting separation. Never add foreground objects, blur, reflections, or edge darkening merely to satisfy a count.

Cinematic does not mean shallow focus, visible foreground, vignette, widescreen framing, or a particular focal length. A frame reads as cinema when camera placement, blocking, timing, and image hierarchy express a story relationship. Depth and flatness are both valid choices. Story information may be spatial rather than object-based: distance, access, separation, eyeline, scale, concealment, or movement can make a plane meaningful. Do not add symbolic props merely to populate it.

Camera-angle associations are hypotheses, not fixed meanings. Do not claim a power shift from camera height alone; support it with blocking, eyeline, scale, performance, or environmental relationship.

## Anti-Photography Guardrails

For Narrative Cinematic Mode, reject unintended defaults such as:

- isolated subject against a clean or generic background;
- centered beauty framing without a dramatic reason;
- eye-level three-quarter portrait as an automatic safe choice;
- `portrait of` or `editorial photo of` as the opening phrase;
- background blur with no described foreground or spatial relationship;
- lens names used as decorative camera metadata;
- empty negative space that carries no threat, gaze direction, isolation, or story function;
- a generic dark vignette used to imitate cinema.

These are not universal bans. They remain valid when the story beat or non-cinematic image mode requires them.

## Prompt Assembly Order

For cinematic story images, assemble prompts in this order:

1. decisive story moment and visible action;
2. physical camera position and viewpoint;
3. subject blocking and environment relationship;
4. foreground, subject plane, and background;
5. focus anchor, focus falloff, lens perspective, and framing;
6. motivated lighting;
7. material and identity details;
8. color or finish only when requested;
9. concise exclusions for recurring failure risks.

## Diagnostic: Beautiful Photograph, Not A Film Frame

Classify the failure as composition when two or more are true:

- several materially different camera positions would preserve the same story meaning;
- the subject appears placed in front of a background instead of inside a set;
- foreground, subject plane, and background are not distinguishable;
- blur is present but no focus journey is described;
- the frame edges feel uncontrolled or accidental rather than deliberately open, clean, contained, or obstructed;
- lens choice changes blur but not spatial perspective;
- cropping the environment away would preserve the entire image meaning, except when a reaction close-up, insert, or subjective detail intentionally withholds context.

The first repair pass prioritizes camera position, blocking, and depth strategy. Preserve successful identity, action, lighting, and style details where possible, then re-check dependent eyelines, exposure, scale, and action continuity.

## Files To Change

- Camera skill: `SKILL.md`, `references/shot-composition-guide.md`, `references/camera-workflow.md`, `references/advanced-techniques.md`, `references/examples.md`, `templates/shot-card.md`
- Platform-neutral visual skill: `SKILL.md`, `references/visual-prompt-framework.md`, `references/visual-language.md`, `references/iteration-and-troubleshooting.md`, `templates/visual-prompt-brief.md`
- GPT Image skill: `SKILL.md`, `references/photoreal-prompt-framework.md`, `references/visual-refinement-loop.md`, `templates/image-prompt.md`

## Validation

Validation has four layers:

1. Frontmatter and skill structure pass `quick_validate.py`.
2. A repository contract test confirms all three skills expose the same mode trigger, depth plan, focus plan, and anti-photography guardrails.
3. Representative prompt cases cover dialogue close-up, over-the-shoulder conversation, wide interior isolation, an intentionally flat or compressed cinematic frame, and a non-cinematic product/portrait control case.
4. Independent reviewers inspect the resulting instructions for film-language accuracy, cross-skill consistency, over-constraint, and loopholes that permit generic portrait framing.

## Non-Goals

- No mandatory teal-orange grade, film stock emulation, LUT, or palette.
- No mandatory widescreen aspect ratio or letterbox bars.
- No requirement that every shot use shallow depth of field.
- No requirement that every frame contain foreground clutter or a vignette.
- No platform folklore, secret tokens, or unsupported camera controls.
