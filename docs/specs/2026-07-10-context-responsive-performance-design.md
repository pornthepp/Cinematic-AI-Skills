# Context-Responsive Performance Design

## Goal

Make acting and AI-image/video prompts produce behavior that responds to place, time, pressure, purpose, physical conditions, objects, and other people. Prevent generic locomotion such as slow ceremonial steps, marching cadence, synchronized crowds, or pose-to-pose movement when ordinary lived behavior is intended.

## Root Cause

The acting skill converts emotion into objectives, tactics, gaze, breath, tempo, and posture, but it did not require a general behavior-reasoning pass. Prompts could therefore name walking, touching, waiting, listening, or leaving without attention, contact, force, social distance, reaction, or consequence. A generation model fills those gaps with familiar stock poses and smooth loops.

## Behavior Intelligence Pass

Apply this pass whenever a person or group is visible in an image or video prompt:

1. **Situation:** physical conditions, objects, social rules, pressure, and the event immediately before the moment.
2. **Intent and attention:** the current aim and what the person is watching, avoiding, listening for, protecting, or deciding.
3. **Action family:** locomotion, object interaction, social response, waiting, speech/listening, recovery, or still-image moment.
4. **Physical response:** only the visible evidence that follows—contact, force, weight, distance, gaze, breath, timing, and one consequence.
5. **Media form:** cause-and-effect trajectory for video; a decisive instant with readable just-before and just-after evidence for still images.
6. **Uncertainty:** minimal observable assumptions, never invented diagnosis, culture, trauma, occupation, or backstory.

## Context-Responsive Performance Contract

For physical behavior, resolve these layers before writing the final direction:

1. **Given circumstances:** location, local time, social situation, crowd density, weather, surface, available space, and immediate pressure.
2. **Objective and destination:** what the person is trying to reach, avoid, protect, finish, or notice right now.
3. **Personal baseline:** age-relevant capability without stereotyping, current energy, fatigue, injury only when established, clothing, footwear, carried objects, habitual confidence, and attention load.
4. **Motion signature:** pace range, cadence, stride character, weight placement, torso pitch, arm use, gaze behavior, breath, and degree of path commitment.
5. **Environmental adaptation:** acceleration, deceleration, sidesteps, shortened steps, gap selection, obstacle avoidance, surface response, and interaction with doors, curbs, traffic, crowds, or companions.
6. **Variation with cause:** preserve a readable baseline but add two or three motivated variations. Do not add random fidgets merely to look natural.
7. **Trajectory:** describe initiation, sustained motion, one meaningful adjustment, and the end state. Motion must carry momentum and cause-and-effect instead of changing as disconnected poses.

For AI-video prompts, compress the direction to three to five high-value observable anchors. Prioritize intent, pace or rhythm, weight or posture, gaze, and one environmental adaptation. Do not micromanage every joint across a short clip.

## Locomotion Rules

- `Walk`, `run`, `stand`, `sit`, `turn`, and `reach` are incomplete without purpose, tempo, weight, attention, and environmental relationship.
- Use a pace range or relative pace, not a metronomic exact cadence unless the action is drilled, ritualized, choreographed, or medically observed.
- Human gait contains small motivated irregularities: changing step length around obstacles, asymmetric arm use while carrying objects, gaze checks, brief deceleration, or a corrective step.
- Ordinary urgency is not a sprint. It may appear as committed forward lean, shorter decision time, efficient gap selection, reduced sightseeing, brisk recovery after obstruction, and minimal unused gesture.
- Calmness is not automatic slow motion. A relaxed person can move efficiently; a distressed person can freeze or move slowly.
- A crowd is a flow field, not cloned extras. Give groups different destinations, pace bands, attention targets, loads, and local responses while preserving the dominant movement pattern of the place.
- Marching, runway walking, ceremonial pacing, dance-like synchronization, and slow motion require explicit story motivation.

## Cultural And Social Context

Use local knowledge as a hypothesis grounded in observable conditions, not as an identity stereotype. A commuter near transit at evening rush hour can support brisk, destination-focused movement, dense gap negotiation, weather responses, phone or bag handling, and fast recovery after obstruction. It does not mean every resident of a city moves quickly.

Allow individual exceptions based on the character and moment: a tired worker, tourist, older adult, injured person, parent with a child, food vendor carrying a load, or someone deliberately delaying arrival may move differently in the same place. When exact local behavior matters and evidence is unavailable, phrase it as an assumption or ask for context instead of inventing certainty.

## Anti-Robotic Guardrails

Reject unintended defaults such as:

- equal stride length and identical timing throughout the clip;
- upright marching posture with symmetrical arm swing;
- slow, deliberate steps used as a generic marker of cinematic importance;
- foot sliding, floating weight, or turns without planted support;
- background pedestrians moving at one speed or in synchronized cycles;
- emotion labels that do not change visible behavior;
- random micro-gestures disconnected from objective or environment;
- a long list of body-part instructions that exceeds the clip's motion budget.

## Rush-Hour Transit Example

A useful direction states the character's destination pressure and visible adaptations:

> He leaves the office crowd heading toward the station at a brisk commuter pace, torso inclined slightly into his route and steps compact enough to change lanes. His gaze alternates between the opening ahead and the station entrance rather than sightseeing. He keeps one hand on his shoulder-bag strap, so the free arm swings more than the loaded side. When two pedestrians narrow the gap, he shortens two steps, slips behind them without stopping, then returns to his previous pace. Nearby commuters move in the same general flow but at different speeds and with different destinations; nobody marches in sync.

This is one plausible behavior under stated conditions, not a universal description of people in a city.

## Integration Scope

- Modern acting: entry workflow, performance guide, advanced failures, examples, and template.
- Seedance video: entry routing, scene modules, failure diagnosis, and scene prompt template.
- Platform-neutral visual prompt: performance handoff will be added during its existing composition integration task so video prompts request context-responsive behavior without duplicating the full acting guide.

## Validation

Use contract checks plus behavior cases:

- Commuter near transit at evening rush hour: brisk and adaptive, not marching or slow ceremonial.
- Relaxed weekend walker in the same city: unhurried without becoming slow motion.
- Worker carrying a load: asymmetric but physically supported movement.
- Crowded transit platform: varied crowd flow without clone synchronization.
- Character deliberately delaying arrival: context pressure exists, but personal objective justifies slower pace.
- Ritual procession control: regular synchronized cadence remains valid when motivated.
- Compact six-second video: no more than five performance anchors.
- Object interaction: contact points, force, support, and consequence remain physically linked.
- Social response: attention, distance, reaction, and available space change causally.
- Still-image moment: interrupted action makes just-before and just-after readable.
- Ambiguous action: agent states a minimal observable assumption rather than inventing a biography.

## Non-Goals

- No claim that a city, culture, age, gender, class, or occupation determines one gait.
- No universal rule that realistic acting must be busy, irregular, fast, or handheld.
- No clinical gait diagnosis without evidence.
- No frame-by-frame choreography for ordinary AI-video prompts.
