#!/usr/bin/env python3
"""Validate the shared Narrative Cinematic Mode documentation contract."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Callable


REPO_ROOT = Path(__file__).resolve().parents[1]
TARGETS = (
    "cinematic-camera-composition-director",
    "generative-ai-visual-prompt-director",
    "gpt-image-2-photoreal-synthesis",
)


def read_skill_corpus(skill_name: str) -> str:
    """Read a target SKILL.md and every reference it explicitly names."""
    skill_dir = REPO_ROOT / skill_name
    skill_path = skill_dir / "SKILL.md"
    skill_text = skill_path.read_text(encoding="utf-8")
    reference_names = sorted(
        set(re.findall(r"`(references/[^`]+\.md)`", skill_text))
    )

    missing_files = [
        reference for reference in reference_names if not (skill_dir / reference).is_file()
    ]
    if missing_files:
        joined = ", ".join(missing_files)
        raise FileNotFoundError(f"{skill_name} names missing references: {joined}")

    parts = [skill_text]
    parts.extend(
        (skill_dir / reference).read_text(encoding="utf-8")
        for reference in reference_names
    )
    return "\n".join(parts).lower()


def contains(text: str, pattern: str) -> bool:
    return re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL) is not None


def has_narrative_cinematic_routing(text: str) -> bool:
    return contains(text, r"narrative cinematic mode") and contains(
        text,
        r"(?:activate|trigger|route|use).{0,240}(?:film still|cinematic frame|story moment|movie scene)",
    )


def has_physical_camera_position(text: str) -> bool:
    return contains(text, r"physical camera position") or (
        contains(text, r"camera position")
        and contains(
            text,
            r"(?:behind|beside|outside|inside|across|through|from|relative to).{0,100}(?:subject|character|door|table|room|set|glass)",
        )
    )


def has_subject_environment_blocking(text: str) -> bool:
    return contains(text, r"subject[- ]environment blocking") and (
        contains(text, r"(?:subject|character).{0,180}(?:architecture|environment|set|prop|boundary)")
        or contains(text, r"(?:architecture|environment|set|prop|boundary).{0,180}(?:subject|character)")
    )


def has_explicit_depth_strategy(text: str) -> bool:
    strategies = (
        r"layered depth",
        r"deep[- ]focus",
        r"selective shallow focus",
        r"compressed space",
        r"intentional flatness",
    )
    names_every_strategy = contains(text, r"depth (?:plan|strategy)") and all(
        contains(text, strategy) for strategy in strategies
    )
    qualifies_layering = contains(
        text,
        r"layered depth.{0,500}foreground.{0,240}(?:subject plane|subject).{0,240}background",
    ) and contains(
        text,
        r"(?:prefer|use).{0,60}(?:at least two|two or more|2\+).{0,40}(?:independent )?depth cues",
    )
    rejects_forced_foreground = contains(
        text,
        r"(?:do not|never|must not).{0,120}(?:force|add|require).{0,120}foreground (?:clutter|occlusion|element|layer)",
    ) or contains(
        text,
        r"foreground (?:clutter|occlusion|element|layer).{0,120}(?:not mandatory|not required|must be motivated)",
    )
    return names_every_strategy and qualifies_layering and rejects_forced_foreground


def has_focus_anchor_and_falloff(text: str) -> bool:
    separate_focus_field = contains(
        text,
        r"(?:^|\n)(?:#{1,6}\s+|[-*]\s+)?(?:\*\*)?focus (?:plan|strategy)(?:\*\*)?\s*(?::|—|-|\n)",
    )
    return separate_focus_field and contains(
        text, r"focus anchor"
    ) and contains(
        text, r"(?:focus|clarity|sharpness).{0,120}(?:falloff|falls? (?:off|toward|away)|transition)"
    )


def has_lens_and_distance_intent(text: str) -> bool:
    return contains(text, r"lens.{0,160}(?:camera )?distance") and contains(
        text, r"(?:perspective|spatial (?:effect|intent|relationship)|compression|expansion)"
    )


def has_motivated_edge_strategy(text: str) -> bool:
    return contains(text, r"(?:edge containment|edge framing|edge strategy)") and contains(
        text,
        r"(?:clean|open|unobstructed) edges?",
    ) and contains(
        text,
        r"(?:do not|not|never|without).{0,100}(?:force|mandatory|default).{0,100}(?:occlusion|vignette|foreground|frame-within-frame)",
    )


def has_anti_portrait_guardrails(text: str) -> bool:
    guarded_default = contains(
        text,
        r"(?:avoid|reject|do not|must not|not (?:open|default)).{0,180}(?:portrait of|editorial photo of|beauty framing|generic portrait|isolated subject)",
    ) or contains(
        text,
        r"(?:portrait of|editorial photo of|beauty framing|generic portrait|isolated subject).{0,180}(?:avoid|reject|do not|must not|not (?:open|default))",
    )
    return contains(
        text, r"(?:anti[- ]photography|anti[- ]portrait|guardrail)"
    ) and guarded_default


def has_ordinary_work_exemption(text: str) -> bool:
    exemption = (
        r"(?:do not activate|does not apply|exempt|exception|retain|preserve|remain valid|not automatically)"
    )

    def explicitly_exempts(work: str) -> bool:
        return contains(
            text,
            rf"(?:ordinary|non[- ]cinematic).{{0,180}}{work}.{{0,240}}{exemption}",
        ) or contains(
            text,
            rf"{exemption}.{{0,240}}(?:ordinary|non[- ]cinematic).{{0,180}}{work}",
        )

    return explicitly_exempts(r"(?:portrait|headshot)") and explicitly_exempts(
        r"product"
    )


REQUIREMENTS: tuple[tuple[str, Callable[[str], bool]], ...] = (
    ("explicit Narrative Cinematic Mode routing", has_narrative_cinematic_routing),
    ("physical camera position", has_physical_camera_position),
    ("subject-environment blocking", has_subject_environment_blocking),
    ("explicit story-motivated depth strategy", has_explicit_depth_strategy),
    ("separate focus strategy with anchor and falloff", has_focus_anchor_and_falloff),
    ("lens plus camera-distance intent", has_lens_and_distance_intent),
    ("motivated edge strategy with a clean/open option", has_motivated_edge_strategy),
    ("anti-portrait guardrails", has_anti_portrait_guardrails),
    ("ordinary portrait/headshot and product exemptions", has_ordinary_work_exemption),
)


def main() -> int:
    failures: list[str] = []

    for skill_name in TARGETS:
        corpus = read_skill_corpus(skill_name)
        for label, check in REQUIREMENTS:
            if not check(corpus):
                failures.append(f"[{skill_name}] missing: {label}")

    if failures:
        print("Narrative cinematic composition contract: FAIL")
        for failure in failures:
            print(f"- {failure}")
        print(f"Missing {len(failures)} requirement(s).")
        return 1

    print(
        "Narrative cinematic composition contract: PASS "
        f"({len(TARGETS)} skills, {len(REQUIREMENTS)} requirements each)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
