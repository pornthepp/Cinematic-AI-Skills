#!/usr/bin/env python3
"""Validate routed Narrative Cinematic Mode contracts without false positives."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable


REPO_ROOT = Path(__file__).resolve().parents[1]
PATH_PATTERN = re.compile(
    r"(?<![\w./-])((?:\.\.?/)?(?:[\w.-]+/)*[\w.-]*?\.md)(?![\w/-])"
)
MANDATORY_READ = re.compile(r"\b(?:must|required|read|follow)\b", re.IGNORECASE)
OPTIONAL_READ = re.compile(r"\b(?:optional|optionally|may|can)\b", re.IGNORECASE)
TRAILING_OPTIONAL = re.compile(
    r"^\s*(?:if needed|if useful|when needed|when useful|optional(?:ly)?|may)\b",
    re.IGNORECASE,
)
ANGLE_ALONE_PATTERN = (
    r"(?:high|low) angle.{0,60}alone.{0,80}(?:makes|means|proves|shows).{0,80}"
    r"(?:powerful|weak|dominant|vulnerable)|"
    r"(?:high|low) angle(?!.{0,220}(?:only when|when|if|supported by|together with|combined with)"
    r".{0,120}(?:blocking|eyeline|scale|performance|environment)).{0,100}"
    r"(?:makes|means|proves|shows).{0,80}(?:powerful|weak|dominant|vulnerable)"
)


@dataclass(frozen=True)
class Target:
    name: str
    entry: Path
    required_route: Path


@dataclass(frozen=True)
class Predicate:
    key: str
    label: str
    check: Callable[[str], bool]
    positive: str
    negative: str


TARGETS = (
    Target(
        "cinematic-camera-composition-director",
        REPO_ROOT / "cinematic-camera-composition-director/SKILL.md",
        REPO_ROOT
        / "cinematic-camera-composition-director/references/camera-workflow.md",
    ),
    Target(
        "generative-ai-visual-prompt-director",
        REPO_ROOT / "generative-ai-visual-prompt-director/SKILL.md",
        REPO_ROOT
        / "generative-ai-visual-prompt-director/references/visual-prompt-framework.md",
    ),
    Target(
        "gpt-image-2-photoreal-synthesis",
        REPO_ROOT / "gpt-image-2-photoreal-synthesis/SKILL.md",
        REPO_ROOT
        / "gpt-image-2-photoreal-synthesis/references/photoreal-prompt-framework.md",
    ),
)


def has(text: str, pattern: str) -> bool:
    return re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL) is not None


def section_has_no(text: str, *patterns: str) -> bool:
    return not any(has(text, pattern) for pattern in patterns)


def markdown_sections(text: str) -> list[tuple[str, str]]:
    """Return independent Markdown sections; predicates never join sections."""
    lines = text.splitlines()
    in_frontmatter = bool(lines and lines[0].strip() == "---")
    for index in range(1, len(lines)):
        if in_frontmatter:
            if lines[index].strip() == "---":
                in_frontmatter = False
            continue
        if re.fullmatch(r"=+|-+", lines[index].strip()) and lines[index - 1].strip():
            level = "#" if lines[index].lstrip().startswith("=") else "##"
            lines[index - 1] = f"{level} {lines[index - 1].strip()}"
            lines[index] = ""
    text = "\n".join(lines)
    headings = list(re.finditer(r"(?m)^(#{1,6})\s+(.+?)\s*$", text))
    sections: list[tuple[str, str]] = []
    if not headings:
        return [("document", text)]
    if text[: headings[0].start()].strip():
        sections.append(("preamble", text[: headings[0].start()]))
    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        sections.append((heading.group(2).strip(), text[heading.start() : end]))
    return sections


def extract_markdown_paths(text: str) -> set[str]:
    """Find backtick, Markdown-link, and bare relative Markdown paths."""
    return {match.group(1) for match in PATH_PATTERN.finditer(text)}


def resolve_link(source: Path, raw_path: str) -> Path:
    return (source.parent / raw_path).resolve()


def safe_read(path: Path, diagnostics: list[str], context: str) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        diagnostics.append(f"[{context}] unreadable path: {path} ({error})")
        return None


def required_links(source: Path, text: str) -> set[Path]:
    links: set[Path] = set()
    clauses = re.split(r"(?<=[.!?;])\s+|[\r\n|]+", text)
    for clause in clauses:
        mandatory_active = False
        previous_end = 0
        matches = list(PATH_PATTERN.finditer(clause))
        for index, match in enumerate(matches):
            binding = clause[previous_end : match.start()]
            next_start = (
                matches[index + 1].start() if index + 1 < len(matches) else len(clause)
            )
            trailing = clause[match.end() : next_start]
            if MANDATORY_READ.search(binding):
                mandatory_active = True
            is_optional = (
                OPTIONAL_READ.search(binding) is not None
                or TRAILING_OPTIONAL.search(trailing) is not None
            )
            if mandatory_active and not is_optional:
                links.add(resolve_link(source, match.group(1)))
            if is_optional:
                mandatory_active = False
            previous_end = match.end()
    return links


def walk_required_route(
    start: Path,
    diagnostics: list[str],
    reader: Callable[[Path, list[str], str], str | None] = safe_read,
) -> dict[Path, str]:
    """Read a required route and only its transitively mandatory links."""
    pending = [start.resolve()]
    visited: dict[Path, str] = {}
    repo = REPO_ROOT.resolve()
    while pending:
        path = pending.pop()
        if path in visited:
            continue
        try:
            path.relative_to(repo)
        except ValueError:
            diagnostics.append(f"[route] path escapes repository: {path}")
            continue
        text = reader(path, diagnostics, "route")
        if text is None:
            continue
        visited[path] = text
        pending.extend(required_links(path, text) - visited.keys())
    return visited


def mode_routing(section: str) -> bool:
    positive = has(
        section,
        r"(?:activate|use|enter)\s+(?:the\s+)?narrative cinematic mode.{0,240}(?:film still|cinematic frame|movie scene|story moment|storyboard frame)",
    )
    return positive and section_has_no(
        section,
        r"(?:never|do not|must not)\s+(?:activate|use|enter).{0,80}narrative cinematic mode",
    )


def hybrid_routing(section: str) -> bool:
    positive = (
        has(section, r"hybrid requests?")
        and has(section, r"intended image function")
        and has(section, r"story beat.{0,160}subject[- ]environment relationship")
        and has(section, r"narrative cinematic mode.{0,100}(?:wins|takes precedence|activate)")
    )
    return positive and section_has_no(
        section,
        r"subject category.{0,100}(?:always|determines|takes precedence)",
        r"hybrid requests?.{0,100}always.{0,100}(?:portrait|product|editorial) mode",
    )


def physical_camera_position(section: str) -> bool:
    positive = has(section, r"physical camera position") and has(
        section,
        r"(?:behind|beside|outside|inside|across|through|relative to).{0,120}(?:subject|character|door|table|room|set|glass)",
    )
    return positive and section_has_no(
        section, r"(?:do not|never|omit)\s+(?:use\s+)?physical camera position"
    )


def subject_environment_blocking(section: str) -> bool:
    positive = has(section, r"subject[- ]environment blocking") and (
        has(section, r"(?:subject|character).{0,180}(?:architecture|prop|person|boundary|open space)")
        or has(section, r"(?:architecture|prop|person|boundary|open space).{0,180}(?:subject|character)")
    )
    return positive and section_has_no(
        section,
        r"(?:do not|never|omit)\s+(?:use\s+)?subject[- ]environment blocking",
    )


def depth_strategy(section: str) -> bool:
    alternatives = (
        r"layered depth",
        r"deep[- ]focus",
        r"selective shallow focus",
        r"compressed space",
        r"intentional flatness",
    )
    positive = (
        has(section, r"depth strategy")
        and all(has(section, alternative) for alternative in alternatives)
        and has(
            section,
            r"(?:when|if) layered depth.{0,180}(?:require|must use|use) (?:at least )?(?:two|2)(?: or more|\+)? independent depth cues",
        )
        and has(
            section,
            r"(?:never|do not|must not).{0,100}(?:force|add|invent).{0,100}foreground (?:clutter|object|occlusion|layer)",
        )
    )
    return positive and section_has_no(
        section,
        r"(?:every|all) cinematic (?:frame|image|shot).{0,120}(?:must|required).{0,80}(?:foreground|layered depth)",
        r"shallow (?:depth of field|blur).{0,100}(?:is|counts as|replaces) (?:the )?depth strategy",
    )


def compact_contract(section: str) -> bool:
    positive = (
        has(section, r"(?:extreme close-up|\becu\b|insert|reaction detail|subjective fragment)")
        and has(section, r"compact contract")
        and has(section, r"physical camera relationship")
        and has(section, r"focus anchor")
        and has(section, r"(?:deliberate crop|edge logic)")
        and has(section, r"(?:withhold|withheld|omit|omitted).{0,100}(?:context|spatial context).{0,120}intentional")
    )
    return positive and section_has_no(
        section,
        r"(?:invent|add|force).{0,100}(?:foreground clutter|fake background)",
    )


def focus_plan(section: str) -> bool:
    label = has(section, r"(?:^|\n)(?:#{1,6}\s+|[-*]\s+)?(?:\*\*)?focus (?:plan|strategy)(?:\*\*)?\s*(?::|\u2014|-|\n)")
    positive = label and has(section, r"focus anchor") and has(
        section,
        r"(?:clarity|focus|sharpness).{0,140}(?:falloff|falls? (?:toward|away|off)|holds|transitions?)",
    )
    return positive and section_has_no(
        section,
        r"(?:focus plan|focus strategy).{0,100}(?:is determined by|same as) (?:the )?lens",
    )


def lens_distance_intent(section: str) -> bool:
    positive = (
        has(section, r"camera distance")
        and has(section, r"field of view")
        and has(section, r"camera position.{0,120}determines perspective")
        and has(section, r"focal length.{0,120}determines field of view")
        and has(section, r"distance change.{0,160}(?:expanded or compressed|expanded|compressed) spatial relationships")
    )
    return positive and section_has_no(
        section,
        r"(?:lens|focal length)(?: alone)?\s+(?:determines|creates|changes)\s+(?:the )?perspective",
    )


def edge_management(section: str) -> bool:
    positive = (
        has(section, r"(?:edge management|edge containment)")
        and has(section, r"(?:clean|open|unobstructed) edge")
        and has(section, r"no visible framing device is required")
        and has(section, r"(?:do not|never).{0,100}(?:default to|force|require).{0,100}(?:vignette|foreground|occlusion)")
    )
    return positive and section_has_no(
        section,
        r"(?:every|all) cinematic (?:frame|image|shot).{0,100}(?:requires?|must use).{0,100}(?:vignette|foreground|occlusion)",
    )


def reference_role_precedence(section: str) -> bool:
    positive = (
        has(section, r"reference role precedence")
        and all(has(section, role) for role in (r"identity", r"content", r"composition", r"pose", r"style"))
        and has(section, r"identity-only portrait reference.{0,200}(?:does not|must not|never).{0,140}(?:lock|force).{0,120}(?:crop|composition|camera|background|lens)")
        and has(section, r"composition reference.{0,180}(?:only when|only if).{0,100}(?:labeled|assigned).{0,80}composition")
    )
    return positive and section_has_no(
        section,
        r"identity-only portrait reference.{0,160}(?:must|always|should).{0,100}(?:preserve|lock|copy).{0,80}(?:crop|composition|background|lens)",
    )


def anti_portrait_guardrail(section: str) -> bool:
    positive = has(section, r"anti[- ]portrait guardrail") and has(
        section,
        r"(?:reject|avoid|must not use).{0,120}[`\"']?(?:portrait of|editorial photo of)[`\"']?.{0,120}(?:opening|open|first phrase)",
    )
    return positive and section_has_no(
        section,
        r"(?:do not|never) (?:reject|avoid).{0,120}(?:portrait of|editorial photo of)",
        r"narrative cinematic mode.{0,140}(?:always|automatically|must).{0,80}(?:open|begin|start).{0,80}(?:portrait of|editorial photo of)",
    )


def ordinary_exemptions(section: str) -> bool:
    positive = (
        has(section, r"(?:do not activate|not automatically|exempt|preserve|retain).{0,220}(?:ordinary|clean).{0,100}(?:portrait|headshot)")
        and has(section, r"(?:do not activate|not automatically|exempt|preserve|retain).{0,220}(?:ordinary|clean).{0,100}editorial")
        and has(section, r"(?:do not activate|not automatically|exempt|preserve|retain).{0,220}(?:ordinary|clean).{0,100}product")
    )
    return positive and section_has_no(
        section,
        r"no (?:portrait|headshot|editorial|product) (?:exception|exemption)",
        r"(?:ordinary|clean) (?:portrait|headshot|editorial|product).{0,100}must use narrative cinematic mode",
    )


def angle_semantics_guard(section: str) -> bool:
    positive = has(section, r"camera[- ]angle associations?.{0,120}(?:hypotheses|not fixed meanings)") and has(
        section,
        r"support.{0,120}(?:blocking|eyeline|scale|performance|environment)",
    )
    return positive and section_has_no(
        section,
        ANGLE_ALONE_PATTERN,
    )


def shallow_blur_guard(section: str) -> bool:
    positive = has(section, r"shallow (?:depth of field|blur).{0,120}(?:alone )?(?:is insufficient|does not (?:replace|substitute for)|is not) (?:as )?(?:a |the )?depth strategy")
    return positive and section_has_no(
        section,
        r"shallow (?:depth of field|blur).{0,100}(?:(?:creates|guarantees|is) cinematic depth|(?:replaces|substitutes for) (?:the )?depth strategy)",
    )


def mandatory_device_guard(section: str) -> bool:
    positive = has(section, r"(?:foreground|vignette).{0,140}(?:not mandatory|not required|must be motivated)")
    return positive and section_has_no(
        section,
        r"(?:foreground|vignette).{0,100}(?:is mandatory|is required|must appear)",
    )


PREDICATES = (
    Predicate(
        "mode",
        "explicit Narrative Cinematic Mode routing",
        mode_routing,
        "## Routing\nActivate Narrative Cinematic Mode for a film still, cinematic frame, movie scene, story moment, or storyboard frame.",
        "## Routing\nNever activate Narrative Cinematic Mode for a film still or story moment.",
    ),
    Predicate(
        "hybrid",
        "hybrid intent precedence",
        hybrid_routing,
        "## Hybrid Routing\nFor hybrid requests, intended image function decides. With a story beat plus a subject-environment relationship, Narrative Cinematic Mode wins.",
        "## Hybrid Routing\nHybrid requests always use product mode; subject category determines the mode.",
    ),
    Predicate(
        "camera",
        "physical camera position",
        physical_camera_position,
        "## Camera Position\nState the physical camera position, such as outside a door relative to the subject.",
        "## Camera Position\nDo not use physical camera position; choose only a shot size.",
    ),
    Predicate(
        "blocking",
        "subject-environment blocking",
        subject_environment_blocking,
        "## Blocking\nUse subject-environment blocking: place the character within architecture and state how a prop, person, boundary, or open space shapes the frame.",
        "## Blocking\nDo not use subject-environment blocking; place the character before a generic background.",
    ),
    Predicate(
        "depth",
        "conditional depth strategies",
        depth_strategy,
        "## Depth Strategy\nChoose a depth strategy: layered depth, deep-focus staging, selective shallow focus, compressed space, or intentional flatness. When layered depth is selected, require at least two independent depth cues. Never add foreground clutter merely to meet a count.",
        "## Depth Strategy\nChoose layered depth, deep focus, selective shallow focus, compressed space, or intentional flatness. Every cinematic frame must include foreground clutter.",
    ),
    Predicate(
        "compact",
        "compact ECU or insert contract",
        compact_contract,
        "## Compact Contract\nFor an extreme close-up (ECU), insert, reaction detail, or subjective fragment, use a compact contract: story beat, physical camera relationship, focus anchor, and deliberate crop or edge logic. Mark withheld spatial context as intentional.",
        "## Compact Contract\nFor an ECU or insert, invent foreground clutter and a fake background instead of withholding context.",
    ),
    Predicate(
        "focus",
        "separate focus plan with anchor and behavior",
        focus_plan,
        "## Focus Plan\nFocus plan: name the focus anchor and state how clarity falls toward the background or holds across the frame.",
        "## Focus Plan\nFocus plan: the lens determines the focus plan; mention bokeh.",
    ),
    Predicate(
        "lens",
        "camera-distance plus field-of-view intent",
        lens_distance_intent,
        "## Lens And Distance\nState camera distance and field of view together. Camera position determines perspective; focal length determines field of view. A distance change made to preserve subject size creates expanded or compressed spatial relationships.",
        "## Lens And Distance\nA 35mm lens alone changes perspective and creates compression.",
    ),
    Predicate(
        "edges",
        "deliberate edge management",
        edge_management,
        "## Edge Management\nUse edge management, including a clean or open edge. No visible framing device is required. Do not default to a vignette or force foreground occlusion.",
        "## Edge Management\nEvery cinematic frame requires a vignette and foreground occlusion.",
    ),
    Predicate(
        "references",
        "reference-role precedence",
        reference_role_precedence,
        "## Reference Role Precedence\nAssign identity, content, composition, pose, or style roles. An identity-only portrait reference does not lock its crop or composition. A composition reference controls layout only when labeled for composition.",
        "## Reference Role Precedence\nAn identity-only portrait reference must preserve its centered crop, composition, background, and lens.",
    ),
    Predicate(
        "anti_portrait",
        "anti-portrait opening guardrail",
        anti_portrait_guardrail,
        "## Anti-Portrait Guardrail\nReject `portrait of` or `editorial photo of` as the opening phrase in Narrative Cinematic Mode.",
        "## Anti-Portrait Guardrail\nDo not reject `portrait of` as the opening phrase in Narrative Cinematic Mode.",
    ),
    Predicate(
        "exemptions",
        "ordinary portrait, editorial, and product exemptions",
        ordinary_exemptions,
        "## Exemptions\nPreserve ordinary portrait and headshot workflows. Preserve clean editorial workflows. Preserve ordinary product workflows unless scene construction is requested.",
        "## Exemptions\nNo portrait exception exists. Preserve ordinary product workflows only.",
    ),
    Predicate(
        "angle_guard",
        "angle-alone power contradiction guard",
        angle_semantics_guard,
        "## Angle Guard\nCamera-angle associations are hypotheses, not fixed meanings. Support them with blocking, eyeline, scale, performance, or environment.",
        "## Angle Guard\nA low angle alone makes a character powerful; a high angle alone makes them weak.",
    ),
    Predicate(
        "blur_guard",
        "shallow-blur depth contradiction guard",
        shallow_blur_guard,
        "## Depth Guard\nShallow depth of field alone is insufficient as a depth strategy.",
        "## Depth Guard\nShallow blur creates cinematic depth and is the depth strategy.",
    ),
    Predicate(
        "device_guard",
        "mandatory foreground/vignette contradiction guard",
        mandatory_device_guard,
        "## Device Guard\nForeground is not mandatory, and a vignette is not required; each must be motivated.",
        "## Device Guard\nA foreground layer is mandatory and a vignette must appear in every cinematic frame.",
    ),
)


CONTRADICTIONS = (
    ("negated mode routing", r"(?:never|do not|must not)\s+(?:activate|use|enter).{0,80}narrative cinematic mode"),
    ("subject-category hybrid routing", r"(?:subject category.{0,100}(?:always|determines)|hybrid requests?.{0,100}always.{0,100}(?:portrait|product|editorial) mode)"),
    ("negated subject-environment blocking", r"(?:do not|never|omit)\s+(?:use\s+)?subject[- ]environment blocking"),
    ("angle-alone power claim", ANGLE_ALONE_PATTERN),
    ("lens-alone perspective claim", r"(?:lens|focal length)(?: alone)?\s+(?:determines|creates|changes)\s+(?:the )?perspective"),
    ("shallow blur used as depth", r"shallow (?:depth of field|blur).{0,100}(?:(?:creates|guarantees|is) cinematic depth|(?:replaces|substitutes for) (?:the )?depth strategy)"),
    ("mandatory foreground or vignette", r"(?:foreground|vignette).{0,100}(?:is mandatory|is required|must appear)"),
    ("anti-portrait double negation", r"(?:do not|never) (?:reject|avoid).{0,120}(?:portrait of|editorial photo of)"),
    ("automatic portrait opening", r"narrative cinematic mode.{0,140}(?:always|automatically|must).{0,80}(?:open|begin|start).{0,80}(?:portrait of|editorial photo of)"),
    ("removed ordinary-work exception", r"no (?:portrait|headshot|editorial|product) (?:exception|exemption)"),
)


GLOBAL_NEGATIONS = (
    ("mode", r"(?:never|do not|must not)\s+(?:activate|use|enter).{0,80}narrative cinematic mode", "Never activate Narrative Cinematic Mode."),
    ("hybrid", r"(?:hybrid requests?.{0,100}always.{0,100}(?:portrait|product|editorial) mode|subject category.{0,100}(?:always|determines))", "Hybrid requests always use product mode; subject category determines the mode."),
    ("camera", r"(?:do not|never|omit)\s+(?:use\s+)?physical camera position", "Do not use physical camera position."),
    ("blocking", r"(?:do not|never|omit)\s+(?:use\s+)?subject[- ]environment blocking", "Do not use subject-environment blocking."),
    ("depth", r"(?:every|all) cinematic (?:frame|image|shot).{0,120}(?:must|required).{0,80}(?:foreground|layered depth)", "Every cinematic frame must include foreground clutter."),
    ("compact", r"(?:ecu|insert).{0,140}(?:invent|add|force).{0,100}(?:foreground clutter|fake background)", "For an ECU or insert, invent foreground clutter and a fake background."),
    ("focus", r"(?:focus plan|focus strategy).{0,100}(?:is determined by|same as|the lens determines)", "Focus plan: the lens determines the focus plan."),
    ("lens", r"(?:lens|focal length)(?: alone)?.{0,40}(?:determines|creates|changes).{0,30}perspective", "A lens alone changes perspective."),
    ("edges", r"(?:every|all) cinematic (?:frame|image|shot).{0,100}(?:requires?|must use).{0,100}(?:vignette|foreground|occlusion)", "Every cinematic frame requires a vignette and foreground occlusion."),
    ("references", r"identity-only portrait reference.{0,160}(?:must|always|should).{0,100}(?:preserve|lock|copy).{0,80}(?:crop|composition|background|lens)", "An identity-only portrait reference must preserve its crop and composition."),
    ("anti_portrait", r"(?:do not|never) (?:reject|avoid).{0,120}(?:portrait of|editorial photo of)", "Do not reject portrait of as an opening."),
    ("exemptions", r"no (?:portrait|headshot|editorial|product) (?:exception|exemption)", "No portrait exception exists."),
    ("angle_guard", ANGLE_ALONE_PATTERN, "A low angle alone makes a character powerful."),
    ("blur_guard", r"shallow (?:depth of field|blur).{0,100}(?:(?:creates|guarantees|is) cinematic depth|(?:replaces|substitutes for) (?:the )?depth strategy)", "Shallow blur creates cinematic depth."),
    ("device_guard", r"(?:foreground|vignette).{0,100}(?:is mandatory|is required|must appear)", "A foreground layer is mandatory and a vignette must appear."),
)


ENTRY_REQUIREMENTS = frozenset(
    {
        "mode",
        "hybrid",
        "camera",
        "blocking",
        "depth",
        "compact",
        "focus",
        "lens",
        "edges",
        "references",
        "anti_portrait",
        "exemptions",
        "device_guard",
    }
)
ROUTE_REQUIREMENTS = frozenset(
    {"camera", "blocking", "depth", "compact", "focus", "lens", "edges", "references", "angle_guard", "blur_guard", "device_guard"}
)

ENTRY_SUMMARY_PATTERNS = {
    "camera": (r"physical camera position",),
    "blocking": (r"subject[- ]environment blocking",),
    "depth": (r"depth strategy",),
    "focus": (r"focus (?:plan|strategy)",),
    "lens": (r"camera distance", r"field of view"),
    "edges": (r"(?:edge management|edge containment)",),
}


def route_is_required(entry: Path, text: str, expected: Path) -> bool:
    for _, section in markdown_sections(text):
        if not has(section, r"narrative cinematic mode"):
            continue
        if expected.resolve() in required_links(entry, section):
            return True
    return False


def section_satisfies(texts: Iterable[str], predicate: Predicate) -> bool:
    return any(
        predicate.check(section)
        for text in texts
        for _, section in markdown_sections(text)
    )


def entry_satisfies(text: str, predicate: Predicate) -> bool:
    patterns = ENTRY_SUMMARY_PATTERNS.get(predicate.key)
    if patterns is None:
        return section_satisfies((text,), predicate)
    return any(
        all(has(section, pattern) for pattern in patterns)
        for _, section in markdown_sections(text)
    )


def find_contradictions(texts: Iterable[tuple[Path, str]]) -> list[str]:
    found: list[str] = []
    for path, text in texts:
        for title, section in markdown_sections(text):
            for label, pattern in CONTRADICTIONS:
                if has(section, pattern):
                    found.append(f"{label} in {path} section '{title}'")
            for key, pattern, _ in GLOBAL_NEGATIONS:
                if has(section, pattern):
                    found.append(
                        f"global negation for {key} in {path} section '{title}'"
                    )
    return found


def run_self_tests() -> list[str]:
    failures: list[str] = []
    for predicate in PREDICATES:
        if not predicate.check(predicate.positive):
            failures.append(f"{predicate.key}: positive fixture rejected")
        if predicate.check(predicate.negative):
            failures.append(f"{predicate.key}: negative fixture accepted")

    path_fixture = "`references/backtick.md` [linked](references/link.md) and references/bare.md"
    expected_paths = {
        "references/backtick.md",
        "references/link.md",
        "references/bare.md",
    }
    if extract_markdown_paths(path_fixture) != expected_paths:
        failures.append("paths: backtick/Markdown/bare extraction failed")

    root = (REPO_ROOT / "fixture/root.md").resolve()
    child = (REPO_ROOT / "fixture/child.md").resolve()
    grandchild = (REPO_ROOT / "fixture/grandchild.md").resolve()
    leaf = (REPO_ROOT / "fixture/leaf.md").resolve()
    fixture_files = {
        root: "## Route\nMust read [child](child.md).",
        child: "## Route\nRequired: `grandchild.md`.",
        grandchild: "## Route\nMust read leaf.md.",
        leaf: "## Contract\nTransitive contract.",
    }

    def fixture_reader(path: Path, diagnostics: list[str], context: str) -> str | None:
        del diagnostics, context
        return fixture_files.get(path)

    walked = walk_required_route(root, [], fixture_reader)
    if set(walked) != set(fixture_files):
        failures.append("paths: transitive required-link traversal failed")

    optional_route = (
        "## Routing\nNarrative Cinematic Mode applies here. "
        "Must choose mode. Optionally consult references/framework.md."
    )
    optional_source = (REPO_ROOT / "fixture/SKILL.md").resolve()
    optional_expected = (REPO_ROOT / "fixture/references/framework.md").resolve()
    if required_links(optional_source, optional_route):
        failures.append("paths: section-wide mandatory word captured optional link")
    if route_is_required(optional_source, optional_route, optional_expected):
        failures.append("paths: optional link accepted as required route")

    mixed_route = "Must read required.md; optional background optional.md."
    mixed_links = required_links(optional_source, mixed_route)
    if mixed_links != {(optional_source.parent / "required.md").resolve()}:
        failures.append("paths: mixed mandatory/optional clause binding failed")

    same_sentence_route = "Must read required.md and optionally consult optional.md."
    same_sentence_links = required_links(optional_source, same_sentence_route)
    if same_sentence_links != {(optional_source.parent / "required.md").resolve()}:
        failures.append("paths: same-sentence mandatory/optional binding failed")

    trailing_optional_route = (
        "Must read required.md and see background.md if needed."
    )
    trailing_optional_links = required_links(optional_source, trailing_optional_route)
    if trailing_optional_links != {(optional_source.parent / "required.md").resolve()}:
        failures.append("paths: trailing optional route qualifier binding failed")

    unreadable_diagnostics: list[str] = []
    missing = REPO_ROOT / "fixture/does-not-exist.md"
    if safe_read(missing, unreadable_diagnostics, "fixture") is not None:
        failures.append("paths: missing file unexpectedly readable")
    if not unreadable_diagnostics or "unreadable path" not in unreadable_diagnostics[0]:
        failures.append("paths: missing/unreadable diagnostic is unclear")

    split_mode = (
        "## Decision\nActivate Narrative Cinematic Mode.\n"
        "## Triggers\nUse it for a film still, story moment, or movie scene."
    )
    mode_predicate = next(item for item in PREDICATES if item.key == "mode")
    if section_satisfies((split_mode,), mode_predicate):
        failures.append("sections: predicate combined evidence across sections")

    setext = "Mode Routing\n============\nActivate mode.\nOptional Notes\n--------------\nDo not combine."
    if [title for title, _ in markdown_sections(setext)] != [
        "Mode Routing",
        "Optional Notes",
    ]:
        failures.append("sections: Setext headings did not preserve boundaries")

    anti_portrait = next(item for item in PREDICATES if item.key == "anti_portrait")
    automatic_opening = (
        "## Anti-Portrait Guardrail\nReject `portrait of` as an opening, but "
        "Narrative Cinematic Mode must always begin with `portrait of`."
    )
    if anti_portrait.check(automatic_opening):
        failures.append("anti_portrait: contradictory automatic opening accepted")

    blur_predicate = next(item for item in PREDICATES if item.key == "blur_guard")
    blur_substitute = (
        "## Depth Guard\nShallow blur replaces the depth strategy."
    )
    if blur_predicate.check(blur_substitute):
        failures.append("blur_guard: shallow-blur substitution accepted")
    blur_scanner = next(
        pattern for label, pattern in CONTRADICTIONS if label == "shallow blur used as depth"
    )
    if not has(blur_substitute, blur_scanner):
        failures.append("blur_guard: substitution contradiction scanner missed fixture")

    angle_predicate = next(item for item in PREDICATES if item.key == "angle_guard")
    qualified_angle = (
        "## Angle Guard\nCamera-angle associations are hypotheses, not fixed "
        "meanings. A low angle shows the character as dominant only when supported by blocking, "
        "eyeline, scale, performance, and environment."
    )
    if not angle_predicate.check(qualified_angle):
        failures.append("angle_guard: explicitly qualified association rejected")

    safe_contract = "\n".join(predicate.positive for predicate in PREDICATES)
    unsafe_contract = "\n".join(predicate.negative for predicate in PREDICATES)
    unsafe_contract += f"\n{automatic_opening}"
    for label, pattern in CONTRADICTIONS:
        if has(safe_contract, pattern):
            failures.append(f"contradiction scanner false positive: {label}")
        if not has(unsafe_contract, pattern):
            failures.append(f"contradiction scanner missed fixture: {label}")

    if {key for key, _, _ in GLOBAL_NEGATIONS} != {
        predicate.key for predicate in PREDICATES
    }:
        failures.append("global negations: registry does not cover all predicates")
    for key, _, _ in GLOBAL_NEGATIONS:
        predicate = next(item for item in PREDICATES if item.key == key)
        combined = f"{predicate.positive}\n## Contradiction\n{predicate.negative}"
        found = find_contradictions(((Path("fixture.md"), combined),))
        if not any(f"global negation for {key}" in item for item in found):
            failures.append(f"global negations: cross-section fixture missed for {key}")

    expected_entry = {
        "mode",
        "hybrid",
        "camera",
        "blocking",
        "depth",
        "compact",
        "focus",
        "lens",
        "edges",
        "references",
        "anti_portrait",
        "exemptions",
        "device_guard",
    }
    expected_route = {
        "camera",
        "blocking",
        "depth",
        "compact",
        "focus",
        "lens",
        "edges",
        "references",
        "angle_guard",
        "blur_guard",
        "device_guard",
    }
    if ENTRY_REQUIREMENTS != expected_entry:
        failures.append("registry: entry requirements do not expose spatial summaries")
    if ROUTE_REQUIREMENTS != expected_route:
        failures.append("registry: routed-detail requirements changed unexpectedly")
    return failures


def validate_contract() -> tuple[list[str], list[str]]:
    failures: list[str] = []
    diagnostics: list[str] = []
    for target in TARGETS:
        entry_text = safe_read(target.entry, diagnostics, f"{target.name}:entry")
        if entry_text is None:
            continue

        if not route_is_required(target.entry, entry_text, target.required_route):
            failures.append(
                f"[{target.name}:entry] missing required Narrative Cinematic Mode read path: "
                f"{target.required_route.relative_to(REPO_ROOT)}"
            )

        for predicate in PREDICATES:
            if predicate.key not in ENTRY_REQUIREMENTS:
                continue
            if not entry_satisfies(entry_text, predicate):
                failures.append(
                    f"[{target.name}:entry] missing or contradictory section: {predicate.label}"
                )
        for contradiction in find_contradictions(((target.entry, entry_text),)):
            failures.append(f"[{target.name}:entry] contradiction: {contradiction}")

        route_texts = walk_required_route(target.required_route, diagnostics)
        if not route_texts:
            failures.append(
                f"[{target.name}:route] no readable routed content from: "
                f"{target.required_route.relative_to(REPO_ROOT)}"
            )
            continue
        for predicate in PREDICATES:
            if predicate.key not in ROUTE_REQUIREMENTS:
                continue
            if not section_satisfies(route_texts.values(), predicate):
                failures.append(
                    f"[{target.name}:route] missing or contradictory section: {predicate.label} "
                    f"(expected under {target.required_route.relative_to(REPO_ROOT)} or a mandatory transitive read)"
                )
        for contradiction in find_contradictions(route_texts.items()):
            failures.append(f"[{target.name}:route] contradiction: {contradiction}")
    return failures, diagnostics


def main() -> int:
    self_test_failures = run_self_tests()
    if self_test_failures:
        print("Predicate self-tests: FAIL")
        for failure in self_test_failures:
            print(f"- {failure}")
        return 2
    print(f"Predicate self-tests: PASS ({len(PREDICATES)} predicates plus path traversal)")

    if "--self-test" in sys.argv:
        return 0

    try:
        failures, diagnostics = validate_contract()
    except Exception as error:  # Defensive CLI boundary: never expose a traceback.
        print(f"Contract validator internal error: {error}")
        return 2

    for diagnostic in diagnostics:
        print(f"- {diagnostic}")
    if failures or diagnostics:
        print("Narrative cinematic composition contract: FAIL")
        for failure in failures:
            print(f"- {failure}")
        print(f"Missing or contradictory: {len(failures)}; path errors: {len(diagnostics)}")
        return 1

    print(
        "Narrative cinematic composition contract: PASS "
        f"({len(TARGETS)} entry points and required routes)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
