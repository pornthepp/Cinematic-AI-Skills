# Context-Responsive Performance Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use subagent-driven-development (recommended) or executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make acting and image/video-prompt skills reason from situation, intent, attention, physical response, and consequence instead of emitting generic poses, marching, slow ceremonial walking, or synchronized crowd motion.

**Architecture:** Add a shared Context-Responsive Performance and Behavior Intelligence Contract to the modern acting skill, then expose compact performance handoffs in Seedance and platform-neutral image/video workflows. Validate locomotion, object interaction, social response, still-image moments, uncertainty, and motivated exceptions so realism does not become a new formula.

**Tech Stack:** Markdown skill files, Python 3 standard library, Git, Codex skill validator.

---

### Task 1: Add Performance Contract Tests And Evaluation Cases

**Files:**
- Create: `tests/validate_context_responsive_performance.py`
- Create: `tests/context-responsive-performance-eval-cases.md`

- [ ] Write a RED contract test that checks modern acting and Seedance entry points plus required routed references for situation, intent, attention, action family, object interaction, social response, still-image moment, personal baseline, motion signature, environmental adaptation, motivated variation, trajectory, anti-marching, anti-synchronized-crowd, cultural guardrail, uncertainty, and compact three-to-five-anchor video handoff.
- [ ] Add the seven evaluation cases from the design, with explicit pass/fail rubrics and one cultural-stereotype rejection check.
- [ ] Run `python tests/validate_context_responsive_performance.py`; expect non-zero exit because production requirements are missing.
- [ ] Commit with `test: define context-responsive performance contract`.

### Task 2: Upgrade Modern Acting Performance Mastery

**Files:**
- Modify: `modern-acting-performance-mastery/SKILL.md`
- Modify: `modern-acting-performance-mastery/references/performance-direction-guide.md`
- Modify: `modern-acting-performance-mastery/references/advanced-techniques.md`
- Modify: `modern-acting-performance-mastery/references/examples.md`
- Modify: `modern-acting-performance-mastery/templates/performance-direction.md`

- [ ] Add the contract and require the performance direction guide for physical-action or AI-video tasks.
- [ ] Add the Behavior Intelligence Pass plus locomotion, object interaction, social response, still-image moment, environment-response, crowd-flow, variation-with-cause, trajectory, uncertainty, and physical support rules.
- [ ] Add anti-robotic and anti-stereotype failure diagnosis.
- [ ] Add worked rush-hour transit correction and motivated slower exception.
- [ ] Update the template with context pressure, destination, personal baseline, motion signature, adaptation, variation, and trajectory fields.
- [ ] Run the contract test, skill validator, and `git diff --check`; commit with `feat: add context-responsive performance direction`.

### Task 3: Carry Performance Into Seedance Video Prompts

**Files:**
- Modify: `seedance-cinematic-prompt-director/SKILL.md`
- Modify: `seedance-cinematic-prompt-director/references/scene-modules.md`
- Modify: `seedance-cinematic-prompt-director/references/failure-atlas.md`
- Modify: `seedance-cinematic-prompt-director/templates/scene-prompt.md`

- [ ] Require the acting performance guide when a shot contains purposeful human movement.
- [ ] Add a compact three-to-five-anchor performance block and motion trajectory.
- [ ] Add `generic walk / marching gait / synchronized crowd` diagnosis and smallest-variable repair.
- [ ] Preserve motivated ritual, runway, military, dance, and slow-motion controls.
- [ ] Run the contract test, skill validator, and `git diff --check`; commit with `feat: route contextual performance into video prompts`.

### Task 4: Integrate With Platform-Neutral Video Direction

**Files:**
- Modify during the existing visual-prompt task: `generative-ai-visual-prompt-director/SKILL.md`
- Modify during the existing visual-prompt task: `generative-ai-visual-prompt-director/references/visual-prompt-framework.md`
- Modify during the existing visual-prompt task: `generative-ai-visual-prompt-director/references/visual-language.md`
- Modify during the existing visual-prompt task: `generative-ai-visual-prompt-director/references/iteration-and-troubleshooting.md`
- Modify during the existing visual-prompt task: `generative-ai-visual-prompt-director/templates/visual-prompt-brief.md`

- [ ] Route human-performance video tasks to the acting guide.
- [ ] Add context, objective, motion signature, adaptation, trajectory, and crowd variation to video assembly without duplicating the full reference.
- [ ] Add generic locomotion troubleshooting while retaining compact prompt priority.
- [ ] Validate both composition and performance contracts together.

### Task 5: Final Behavioral Review

- [ ] Evaluate all cases through modern acting, Seedance, and platform-neutral entry points separately.
- [ ] Reject marching or slow-cinematic defaults, random fidgeting, synchronized extras, cultural stereotypes, impossible weight transfer, and over-specified body-part lists.
- [ ] Confirm relaxed, delayed, ritual, choreographed, and compact motion exceptions still work.
- [ ] Run both contract validators, three skill validators, and `git diff --check` before completion.
