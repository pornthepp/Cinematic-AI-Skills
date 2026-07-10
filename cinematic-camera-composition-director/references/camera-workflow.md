# Camera Workflow

This is the required route for Narrative Cinematic Mode when producing a film
still, cinematic frame, movie scene, story moment, storyboard, shot list, or
image/video prompt. Build composition before lighting, color, texture, and render
polish.

## Inputs To Ask For If Missing

- Story beat and intended image function
- Subject, visible action, and performance
- Subject-environment relationship, location, and time
- Emotional change and power relationship
- Previous/next shot when continuity matters
- Reference roles: identity, content, composition, pose, or style
- Output target: image prompt, video prompt, storyboard, or critique

## Hybrid Routing And Exemptions

For hybrid requests, intended image function decides. A story beat plus a
subject-environment relationship means Narrative Cinematic Mode wins. Preserve
ordinary portrait/headshot, clean editorial, and ordinary product workflows when
scene construction is not requested.

## Shot Design Steps

1. **Story beat:** say what changes and what information must read first.
2. **Physical camera position:** place the camera behind or beside the subject,
   outside a door, inside the room, across a table, or through glass. Shot size
   alone is not a physical position.
3. **Subject-environment blocking:** place the character within architecture;
   state how a prop, person, boundary, or open space shapes action and frame.
4. **Depth strategy:** choose layered depth, deep focus, selective shallow focus,
   compressed space, or intentional flatness. When layered depth is selected,
   use at least two independent depth cues, such as overlap plus scale change.
   Never force or invent a foreground object, clutter, occlusion, or layer.
5. **Focus plan:** name the focus anchor and say whether clarity holds across the
   frame, falls toward the background, or transitions to a new anchor. This is
   separate from lens choice.
6. **Camera distance and field of view:** state both.
   Camera position determines perspective; focal length determines field of view.
   A distance change made to preserve subject size creates expanded or compressed spatial relationships.
   Qualify millimeter values by format, for example “40mm full-frame equivalent.”
7. **Edge management:** decide edge containment deliberately. A clean, open, or
   unobstructed edge can be the right choice.
   No visible framing device is required. Do not default to or force vignette, foreground, or occlusion.
8. Add viewpoint, shot size, camera height, and angle. Camera-angle associations
   are hypotheses, not fixed meanings; support them with blocking, eyeline,
   scale, performance, or environment.
9. Add movement only when it serves the beat, then check screen direction,
   eyeline, props, emotional handoff, and other continuity anchors.
10. Add lighting, color, texture, and rendering language only after composition.

## Depth And Device Guardrails

Shallow depth of field alone is insufficient as a depth strategy. Foreground and
vignette are not mandatory and must be motivated when used. Avoid a generic dark
vignette; subtle optical falloff is distinct. Do not treat blur as proof of cinema.

## Focus Plan

Name the focus anchor and state how clarity falls toward the background, holds
across the frame, or transitions to another anchor. The lens does not determine
this behavior.

## Compact ECU Or Insert Path

For an extreme close-up (ECU), insert, reaction detail, or subjective fragment,
use a compact contract: story beat, physical camera relationship, focus anchor,
and deliberate crop or edge logic. Mark withheld spatial context as intentional.
Do not supply foreground clutter or a fake background.

## Reference Role Precedence

Assign identity, content, composition, pose, or style roles.
An identity-only portrait reference does not lock or force its crop, composition, camera, background, or lens.
A composition reference controls layout only when explicitly labeled or assigned for composition.

## Storyboard Table

| Shot | Beat | Camera position | Blocking/depth | Focus | Distance/FOV | Edges | Movement/continuity |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | | |

## Single Image Prompt Format

```text
[Story beat and action]. Camera [physical position and distance] with [field-of-view intent]. [Subject-environment blocking]. [Depth strategy and independent cues]. Focus anchor: [anchor and clarity behavior]. Edges: [containment or clean/open edge]. [Shot size, height, angle, and motivated associations]. [Lighting/color/texture only after composition].
```

Apply the anti-portrait guardrail: in Narrative Cinematic Mode, reject or avoid
`portrait of` and `editorial photo of` as the opening phrase. Start with the event.

## Video Prompt Format

```text
Duration: [seconds]
Story beat: [one filmable change]
Camera position and optics: [physical position, distance, field of view]
Blocking and depth plan: [subject-environment relationship, depth strategy]
Focus plan: [anchor and hold, falloff, or transition]
Edge containment: [deliberate framing or clean/open edge]
Performance: [visible behavior]
Movement and continuity: [motivated move, screen direction, eyeline, props]
Surface treatment: [lighting/color/texture after composition]
```
