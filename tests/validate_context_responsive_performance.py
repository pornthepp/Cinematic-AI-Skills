#!/usr/bin/env python3
"""Validate the context-responsive performance contract across entry paths."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_text(relative: str) -> str:
    path = ROOT / relative
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"PATH ERROR: {relative}: {exc}")
        return ""


def normalized(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower())


def has_all(text: str, *terms: str) -> bool:
    body = normalized(text)
    return all(term.lower() in body for term in terms)


TARGETS = {
    "acting entry": "modern-acting-performance-mastery/SKILL.md",
    "acting guide": "modern-acting-performance-mastery/references/performance-direction-guide.md",
    "acting advanced": "modern-acting-performance-mastery/references/advanced-techniques.md",
    "acting examples": "modern-acting-performance-mastery/references/examples.md",
    "acting template": "modern-acting-performance-mastery/templates/performance-direction.md",
    "seedance entry": "seedance-cinematic-prompt-director/SKILL.md",
    "seedance modules": "seedance-cinematic-prompt-director/references/scene-modules.md",
    "seedance failures": "seedance-cinematic-prompt-director/references/failure-atlas.md",
    "seedance template": "seedance-cinematic-prompt-director/templates/scene-prompt.md",
}


def validate() -> list[str]:
    docs = {name: read_text(path) for name, path in TARGETS.items()}
    failures: list[str] = []

    checks = [
        ("acting entry", "mode name", ("context-responsive performance",)),
        ("acting entry", "behavior intelligence pass", ("behavior intelligence pass", "object interaction", "social response", "still image")),
        ("acting entry", "required physical-action route", ("must read", "performance-direction-guide.md", "physical action")),
        ("acting entry", "given circumstances", ("given circumstances", "crowd density", "surface")),
        ("acting entry", "objective and destination", ("objective", "destination")),
        ("acting entry", "motion signature", ("motion signature", "pace", "cadence", "weight", "gaze")),
        ("acting entry", "environmental adaptation", ("environmental adaptation", "acceleration", "obstacle")),
        ("acting entry", "motivated variation", ("variation with cause", "random")),
        ("acting entry", "trajectory", ("trajectory", "initiation", "end state")),
        ("acting entry", "cultural guardrail", ("stereotype", "observable conditions")),
        ("acting entry", "anti-robotic guardrail", ("marching", "slow motion", "synchronized")),
        ("acting guide", "locomotion model", ("locomotion", "purpose", "tempo", "weight", "attention")),
        ("acting guide", "ordinary urgency", ("ordinary urgency", "not a sprint", "gap")),
        ("acting guide", "crowd flow", ("crowd", "different destinations", "synchronized")),
        ("acting guide", "physical support", ("planted", "weight transfer", "foot")),
        ("acting guide", "object interaction", ("object interaction", "contact points", "force", "consequence")),
        ("acting guide", "social response", ("social response", "distance", "attention", "reaction")),
        ("acting guide", "still-image moment", ("still-image decisive moment", "just before", "just after", "readable")),
        ("acting guide", "uncertainty discipline", ("assumption", "do not invent", "observable")),
        ("acting advanced", "generic locomotion diagnosis", ("generic locomotion", "marching", "metronomic")),
        ("acting advanced", "motion budget", ("motion budget", "three to five", "observable anchors")),
        ("acting advanced", "generic action diagnosis", ("generic action", "contact", "reaction", "consequence")),
        ("acting examples", "rush-hour correction", ("rush hour", "commuter", "nobody marches")),
        ("acting examples", "motivated slower exception", ("delaying arrival", "slower", "objective")),
        ("acting examples", "object action correction", ("object interaction", "contact points", "force", "consequence")),
        ("acting examples", "social reaction correction", ("social response", "attention", "reaction", "distance")),
        ("acting examples", "still-image correction", ("still-image decisive moment", "just before", "just after", "readable")),
        ("acting template", "context fields", ("destination", "personal baseline", "motion signature", "environmental adaptation", "trajectory", "attention target", "interaction and consequence", "still-image decisive moment")),
        ("seedance entry", "required acting route", ("must read", "performance-direction-guide.md", "purposeful human movement")),
        ("seedance entry", "compact performance anchors", ("three to five", "performance anchors", "trajectory")),
        ("seedance entry", "behavior intelligence handoff", ("behavior intelligence", "object interaction", "social response", "consequence")),
        ("seedance modules", "context-responsive movement", ("context-responsive performance", "motion signature", "environmental adaptation")),
        ("seedance modules", "crowd variation", ("crowd", "pace bands", "destinations", "in sync")),
        ("seedance modules", "action family coverage", ("object interaction", "social response", "contact points", "reaction")),
        ("seedance failures", "walking failure", ("generic walk", "marching gait", "synchronized crowd")),
        ("seedance failures", "smallest repair", ("preserve", "change", "pace", "environmental adaptation")),
        ("seedance failures", "generic action failure", ("generic action", "contact", "reaction", "consequence")),
        ("seedance template", "performance block", ("performance anchors", "motion trajectory", "environmental adaptation", "attention target", "interaction and consequence")),
    ]

    for target, label, terms in checks:
        if not has_all(docs[target], *terms):
            failures.append(
                f"{target}: missing {label} ({', '.join(terms)}) in {TARGETS[target]}"
            )

    combined = normalized("\n".join(docs.values()))
    contradictions = {
        "identity determines gait": r"(?:city|culture|age|gender|class|occupation).{0,60}(?:determines|defines).{0,30}gait",
        "cinematic means slow walking": r"cinematic.{0,30}(?:means|requires).{0,30}(?:slow walk|slow motion)",
        "ordinary walking should march": r"ordinary.{0,30}(?:walk|walking).{0,30}(?:march|metronomic|synchron)",
        "random fidgeting equals realism": r"random.{0,30}(?:fidget|gesture).{0,30}(?:natural|realistic)",
    }
    for label, pattern in contradictions.items():
        if re.search(pattern, combined):
            failures.append(f"global contradiction: {label}")

    return failures


def main() -> int:
    failures = validate()
    if failures:
        print(f"FAIL: context-responsive performance contract ({len(failures)} issues)")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("PASS: context-responsive performance contract")
    return 0


if __name__ == "__main__":
    sys.exit(main())
