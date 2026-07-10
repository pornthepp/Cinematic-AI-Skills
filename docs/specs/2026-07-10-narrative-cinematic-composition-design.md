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

Route hybrid requests by intended image function, not by subject category. Narrative Cinematic Mode wins when the request contains a readable story beat plus a subject-environment relationship, even if the hero is a person or product. Portrait, editorial, or product mode wins when `cinematic` only describes finish, lighting, polish, or mood without scene construction. Ask one clarifying question only when the intended function would materially change the frame.

## Shared Composition Contract

Every Narrative Cinematic Mode entry point must expose these decisions before surface polish. A routed reference may add detail, but the entry point must not hide the contract in a file that its workflow does not require the agent to read.

1. **Story beat:** State the single readable moment and what the audience should feel or understand.
2. **Camera position:** Place the camera in physical relation to the set and subject, such as outside a doorway, behind a seated character, low beside a table, or across a room through glass.
3. **Subject-environment blocking:** State where the subject sits or moves within the architecture and how props, people, or boundaries affect the frame.
4. **Depth strategy:** Choose layered depth, deep-focus staging, selective shallow focus, compressed space, or intentional flatness. When planes are used, make them carry spatial or story information rather than decoration.
5. **Focus plan:** Name the focus anchor and describe how clarity falls toward nearer or farther planes. Shallow depth of field alone is insufficient.
6. **Edge containment:** Manage the edges deliberately through architecture, occlusion, shadow, reflection, optical falloff, clean negative space, or an intentionally open edge. No visible framing device is required. Do not apply a heavy digital vignette by default.
7. **Lens and distance:** Describe camera distance and field of view together. Camera position determines perspective; focal length determines field of view from that position. If the camera moves to preserve subject size, the distance change creates expanded or compressed spatial relationships. State the assumed format or full-frame equivalent when millimeter values matter.
8. **Image hierarchy:** Put composition and spatial relationships before skin, texture, resolution, or beauty language in the assembled prompt.

For an extreme close-up, insert, reaction detail, or subjective fragment that intentionally withholds context, use a compact contract: story beat, physical camera relationship, focus anchor, and deliberate crop or edge logic. Declare the omitted spatial context as intentional instead of inventing foreground clutter or a fake background.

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

## Reference Role Precedence

Assign every reference one or more explicit roles: identity, content, composition, pose, or style attributes. An identity-only portrait reference controls identity but does not force its centered crop, clean background, lens perspective, or portrait composition into a newly requested cinematic scene. A composition reference controls layout only when it is labeled for composition. Preserve physical identity and required content while allowing camera position, blocking, depth strategy, focus, and edge management to follow the cinematic brief.

## Prompt Assembly Order

For cinematic story images, assemble prompts in this order:

1. decisive story moment and visible action;
2. physical camera position and viewpoint;
3. subject blocking and environment relationship;
4. declared depth strategy; when layered depth is chosen, foreground, subject plane, and background;
5. focus anchor, focus falloff, lens perspective, and framing;
6. motivated lighting;
7. material and identity details;
8. color or finish after composition, when it helps the requested result;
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
- Platform-neutral visual skill: `SKILL.md`, `references/visual-prompt-framework.md`, `references/visual-language.md`, `references/iteration-and-troubleshooting.md`, `references/examples.md`, `templates/visual-prompt-brief.md`
- GPT Image skill: `SKILL.md`, `references/photoreal-prompt-framework.md`, `references/visual-refinement-loop.md`, `references/examples.md`, `references/model-quirks.md`, `templates/image-prompt.md`

## Validation

Validation has five layers:

1. Frontmatter and skill structure pass `quick_validate.py`.
2. A repository contract test checks every entry point and required routed read path separately. A requirement found only in an optional, unrouted reference does not pass.
3. Contradiction checks reject angle-alone power claims, lens-alone perspective claims, shallow blur as a substitute for a depth strategy, mandatory foreground or vignette language, and automatic portrait openings in Narrative Cinematic Mode.
4. Representative prompt cases cover dialogue close-up, over-the-shoulder conversation, wide interior isolation, intentional flatness or compression, compact ECU or insert, clean portrait, editorial, and product controls, hybrid intent, and identity-only portrait-reference recomposition.
5. Independent reviewers evaluate a matrix of the three entry points against cinematic cases, compact cases, controls, hybrid requests, and reference-driven cases.

## Non-Goals

- No mandatory teal-orange grade, film stock emulation, LUT, or palette.
- No mandatory widescreen aspect ratio or letterbox bars.
- No requirement that every shot use shallow depth of field.
- No requirement that every frame contain foreground clutter or a vignette.
- No platform folklore, secret tokens, or unsupported camera controls.
