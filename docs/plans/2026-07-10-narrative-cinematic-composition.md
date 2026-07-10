# Narrative Cinematic Composition Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use subagent-driven-development (recommended) or executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make cinematic story-image prompts consistently build film-scene composition, layered depth, focus hierarchy, and motivated edge framing without forcing those choices onto ordinary portrait or product work.

**Architecture:** Define one Narrative Cinematic Mode contract in the camera skill, then mirror its routing and prompt-order requirements in the platform-neutral and GPT Image skills. Keep detailed vocabulary in references, expose decisive checks in each `SKILL.md`, and verify shared requirements with a standard-library Python contract test plus independent prompt reviews.

**Tech Stack:** Markdown skill files, Python 3 standard library, Git, Codex skill validator.

---

### Task 1: Add Contract Tests And Evaluation Cases

**Files:**
- Create: `tests/validate_cinematic_composition_contract.py`
- Create: `tests/cinematic-composition-eval-cases.md`

- [ ] **Step 1: Write a failing contract test**

Create a Python script that reads the three target `SKILL.md` files and their named references. Assert that the corpus contains explicit Narrative Cinematic Mode routing, physical camera position, foreground/subject/background planning, a focus anchor and falloff, lens-plus-distance intent, anti-portrait guardrails, and an exception for ordinary portrait/product work. Print one line per missing requirement and exit non-zero on failure.

- [ ] **Step 2: Add representative evaluation cases**

Document five inputs and rubrics: intimate kitchen dialogue close-up, over-the-shoulder confrontation, isolated figure in a wide apartment interior, an intentionally flat or compressed cinematic frame, and a clean product photograph control. Cinematic cases require a physical camera position, blocking, an explicit depth strategy, a focus plan, deliberate edge management, and story-bearing spatial relationships. Layered-depth cases prefer two or more independent depth cues; flat or compressed cases must not receive forced foreground clutter. The control case must remain clean and must not gain forced occlusion or vignette.

- [ ] **Step 3: Confirm the baseline fails**

Run:

```powershell
python tests/validate_cinematic_composition_contract.py
```

Expected: non-zero exit with missing Narrative Cinematic Mode, focus-plan, and anti-photography requirements.

- [ ] **Step 4: Commit**

```powershell
git add tests/validate_cinematic_composition_contract.py tests/cinematic-composition-eval-cases.md
git commit -m "test: define cinematic composition contract"
```

### Task 2: Strengthen The Camera Composition Source Of Truth

**Files:**
- Modify: `cinematic-camera-composition-director/SKILL.md`
- Modify: `cinematic-camera-composition-director/references/shot-composition-guide.md`
- Modify: `cinematic-camera-composition-director/references/camera-workflow.md`
- Modify: `cinematic-camera-composition-director/references/advanced-techniques.md`
- Modify: `cinematic-camera-composition-director/references/examples.md`
- Modify: `cinematic-camera-composition-director/templates/shot-card.md`

- [ ] **Step 1: Add mode routing and a mandatory spatial pass**

Add the Narrative Cinematic Mode trigger and exemptions to `SKILL.md`. Insert camera position, blocking, depth plan, focus plan, lens-plus-distance, and edge containment before movement and continuity. Make the quality gate reject a film frame whose environment can be cropped away without changing its meaning.

- [ ] **Step 2: Add concrete vocabulary and decision rules**

Expand the core guide with physical camera placement, motivated foreground occlusion, independent depth strategies, focus journey, and deliberate edge management. Explain that shallow depth is not synonymous with cinema and that subtle optical falloff is different from a generic digital vignette. Separate focus strategy from lens feeling. Correct lens folklore: camera position controls perspective; focal length controls field of view from that position; distance changes made to preserve subject size create expansion or compression. Treat high/low angle meanings as hypotheses supported by blocking, eyeline, scale, performance, and environment.

- [ ] **Step 3: Update workflow and template**

Make the workflow assemble cinematic image prompts in story/camera/blocking/depth/focus order. Add dedicated `Camera position`, `Blocking and depth plan`, `Focus plan`, and `Edge containment` fields to the shot card.

- [ ] **Step 4: Add one worked correction example**

Add a before/after case called `Beautiful Portrait, Not A Film Frame`. Preserve subject identity and lighting while replacing the camera position, blocking, depth, and focus layers.

- [ ] **Step 5: Run the contract test**

Run `python tests/validate_cinematic_composition_contract.py`.

Expected: camera-related assertions pass; downstream assertions may still fail.

- [ ] **Step 6: Commit**

```powershell
git add cinematic-camera-composition-director
git commit -m "feat: enforce narrative cinematic composition"
```

### Task 3: Carry The Contract Into Platform-Neutral Prompt Direction

**Files:**
- Modify: `generative-ai-visual-prompt-director/SKILL.md`
- Modify: `generative-ai-visual-prompt-director/references/visual-prompt-framework.md`
- Modify: `generative-ai-visual-prompt-director/references/visual-language.md`
- Modify: `generative-ai-visual-prompt-director/references/iteration-and-troubleshooting.md`
- Modify: `generative-ai-visual-prompt-director/templates/visual-prompt-brief.md`

- [ ] **Step 1: Route cinematic story images before prompt assembly**

Add a mode decision to the main workflow. For Narrative Cinematic Mode, require the shared camera contract and place composition before surface, texture, and style. Preserve existing ordering for non-cinematic product, typography, and portrait work.

- [ ] **Step 2: Expand the framework and vocabulary**

Add a cinematic image assembly format containing physical camera position, subject blocking, an explicit depth strategy, focus anchor and behavior, camera-distance and field-of-view intent, and deliberate edge management. Add a compact anti-photography guardrail table.

- [ ] **Step 3: Add troubleshooting for the reported symptom**

Add `Beautiful photograph, not a film frame` with the diagnostic checks from the design. The first test prioritizes camera position, blocking, and depth strategy, then re-checks dependent eyelines, exposure, scale, and action.

- [ ] **Step 4: Update the prompt brief**

Separate `Camera position and viewpoint`, `Blocking and three-plane depth`, `Focus plan`, and `Edge containment` under composition. Mark them required only in Narrative Cinematic Mode.

- [ ] **Step 5: Run the contract test and commit**

```powershell
python tests/validate_cinematic_composition_contract.py
git add generative-ai-visual-prompt-director
git commit -m "feat: preserve film composition in visual prompts"
```

Expected: platform-neutral assertions pass; GPT Image assertions may still fail.

### Task 4: Prevent GPT Image Photorealism From Reverting To Portrait Language

**Files:**
- Modify: `gpt-image-2-photoreal-synthesis/SKILL.md`
- Modify: `gpt-image-2-photoreal-synthesis/references/photoreal-prompt-framework.md`
- Modify: `gpt-image-2-photoreal-synthesis/references/visual-refinement-loop.md`
- Modify: `gpt-image-2-photoreal-synthesis/templates/image-prompt.md`

- [ ] **Step 1: Split narrative cinematic stills from portrait/editorial mode**

Add an explicit early routing decision. Narrative cinematic stills must open with the story moment and spatial construction, not `portrait of` or `editorial photo of`. Ordinary portrait/product modes retain their current clean framing choices.

- [ ] **Step 2: Add a cinematic prompt blueprint**

Add a separate ordered blueprint: story moment; physical camera position; blocking; depth strategy; focus journey; camera-distance and field-of-view intent; deliberate edge management; lighting; identity/material; optional color/finish. Keep the existing six-part blueprint for other modes.

- [ ] **Step 3: Add a composition-only refinement pass**

In the refinement loop, diagnose and repair generic portrait framing while preserving identity, expression, lighting, wardrobe, and successful realism. Use concise exclusions only after positive spatial instructions.

- [ ] **Step 4: Update the template**

Add a mode field and cinematic-only spatial fields. Keep the compact general prompt skeleton for non-cinematic modes.

- [ ] **Step 5: Run the contract test and commit**

```powershell
python tests/validate_cinematic_composition_contract.py
git add gpt-image-2-photoreal-synthesis
git commit -m "feat: separate cinematic stills from portraits"
```

Expected: all contract assertions pass.

### Task 5: Validate Structure, Behavior, And Cross-Skill Consistency

**Files:**
- Modify if review finds gaps: files changed in Tasks 2-4
- Test: `tests/validate_cinematic_composition_contract.py`
- Test: `tests/cinematic-composition-eval-cases.md`

- [ ] **Step 1: Run repository contract validation**

Run `python tests/validate_cinematic_composition_contract.py`.

Expected: exit 0 and a summary showing every requirement present.

- [ ] **Step 2: Run skill structure validation**

Run the Codex `quick_validate.py` script once for each of the three skill directories.

Expected: all three report valid skill structure and frontmatter.

- [ ] **Step 3: Conduct independent prompt reviews**

Give fresh reviewers only the changed skill files and the five evaluation inputs. Require them to report whether each cinematic output contains a physical camera position, blocking, an explicit depth strategy, a focus plan, deliberate edge management, and story-bearing spatial relationships. Require them to reject formulaic foreground clutter and to accept motivated flatness or compression. Require the control output to remain a clean product photograph.

- [ ] **Step 4: Fix every important review issue and re-run validation**

Do not accept unresolved contradictions, mandatory-vignette behavior, forced shallow depth, or leakage of portrait-opening language into Narrative Cinematic Mode.

- [ ] **Step 5: Final commit**

```powershell
git add cinematic-camera-composition-director generative-ai-visual-prompt-director gpt-image-2-photoreal-synthesis tests docs
git commit -m "docs: finalize cinematic composition workflow"
```
