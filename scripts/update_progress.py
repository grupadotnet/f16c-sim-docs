#!/usr/bin/env python3
"""Sync wiring milestone completion progress bars into README.md and README.en.md."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FILES = {
    "pl": {
        "milestones": ROOT / "F-16C Block 50-52 Kamienie Milowe Okablowania.md",
        "readme": ROOT / "README.md",
    },
    "en": {
        "milestones": ROOT / "F-16C Block 50-52 Wiring Milestones.md",
        "readme": ROOT / "README.en.md",
    },
}

MILESTONE_IDS = ["M0", "M1", "M2", "M3", "M4", "M5"]

SHORT_NAMES = {
    "pl": {
        "M0": "Zasilanie, PC i infrastruktura",
        "M1": "Minimum do lotu",
        "M2": "Cold-Start, awionika i nawigacja",
        "M3": "Walka, sensory i HOTAS",
        "M4": "Wykończenie, oświetlenie i sim",
        "M5": "Systemy zapasowe i testy",
    },
    "en": {
        "M0": "Power, PC & Infrastructure",
        "M1": "Minimum Viable Flight",
        "M2": "Cold-Start, Avionics & Nav",
        "M3": "Combat, Sensors & HOTAS",
        "M4": "Polish, Lighting & Sim Ops",
        "M5": "Backups & Preflight Tests",
    },
}

GATES = {
    "pl": [
        ("Pierwszy lot (M0–M1)", ["M0", "M1"]),
        ("Cold-Start i nawigacja (M0–M2)", ["M0", "M1", "M2"]),
        ("Gotowość bojowa (M0–M3)", ["M0", "M1", "M2", "M3"]),
    ],
    "en": [
        ("First Flight (M0–M1)", ["M0", "M1"]),
        ("Cold Start & Nav (M0–M2)", ["M0", "M1", "M2"]),
        ("Combat Ready (M0–M3)", ["M0", "M1", "M2", "M3"]),
    ],
}

MARKER_START = "<!-- PROGRESS:START -->"
MARKER_END = "<!-- PROGRESS:END -->"

H2_RE = re.compile(r"^##\s+(.+?)\s*$")
M_ID_RE = re.compile(r"\((M[0-5])\)")
TASK_RE = re.compile(r"^(\s*)- \[([ xX])\] (.*)$")
FENCE_RE = re.compile(r"^\s*```")


@dataclass
class TaskItem:
    line_idx: int
    milestone_id: str
    indent: int
    checked: bool
    is_leaf: bool = True


@dataclass
class MilestoneStats:
    milestone_id: str
    heading: str
    slug: str
    done: int
    total: int


def github_slug(heading: str) -> str:
    cleaned = re.sub(r"[*_`]", "", heading).strip().lower()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned, flags=re.UNICODE)
    return re.sub(r" ", "-", cleaned)


def parse_milestones(path: Path) -> tuple[dict[str, MilestoneStats], list[TaskItem]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    in_fence = False
    current_id: str | None = None
    headings: dict[str, str] = {}
    tasks: list[TaskItem] = []

    for idx, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        h_match = H2_RE.match(line)
        if h_match:
            heading_text = h_match.group(1)
            m_match = M_ID_RE.search(heading_text)
            if m_match:
                current_id = m_match.group(1)
                headings[current_id] = heading_text
            else:
                current_id = None
            continue

        if current_id is None:
            continue

        t_match = TASK_RE.match(line)
        if t_match:
            indent = len(t_match.group(1))
            checked = t_match.group(2).lower() == "x"
            tasks.append(TaskItem(idx, current_id, indent, checked))

    for i, task in enumerate(tasks):
        for j in range(i + 1, len(tasks)):
            nxt = tasks[j]
            if nxt.milestone_id != task.milestone_id:
                break
            if nxt.indent <= task.indent:
                break
            task.is_leaf = False
            break

    stats: dict[str, MilestoneStats] = {}
    for mid in MILESTONE_IDS:
        heading = headings.get(mid, mid)
        m_leaves = [t for t in tasks if t.milestone_id == mid and t.is_leaf]
        done = sum(1 for t in m_leaves if t.checked)
        stats[mid] = MilestoneStats(
            milestone_id=mid,
            heading=heading,
            slug=github_slug(heading),
            done=done,
            total=len(m_leaves),
        )

    return stats, tasks


def render_bar(done: int, total: int, width: int) -> str:
    if total <= 0:
        filled = 0
    else:
        filled = round((done / total) * width)
        if done > 0:
            filled = max(1, filled)
        if done < total:
            filled = min(width - 1, filled)
    return "█" * filled + "░" * (width - filled)


def format_pct(done: int, total: int) -> int:
    return round((done / total) * 100) if total > 0 else 0


def sync_checkboxes(src_lang: str) -> None:
    dst_lang = "en" if src_lang == "pl" else "pl"
    src_stats, src_tasks = parse_milestones(FILES[src_lang]["milestones"])
    dst_stats, dst_tasks = parse_milestones(FILES[dst_lang]["milestones"])

    for mid in MILESTONE_IDS:
        s_all = [t for t in src_tasks if t.milestone_id == mid]
        d_all = [t for t in dst_tasks if t.milestone_id == mid]
        if len(s_all) != len(d_all) or src_stats[mid].total != dst_stats[mid].total:
            raise ValueError(
                f"Task structure mismatch in {mid}: "
                f"{src_lang}={len(s_all)} ({src_stats[mid].total} leaves) vs "
                f"{dst_lang}={len(d_all)} ({dst_stats[mid].total} leaves)"
            )

    dst_path = FILES[dst_lang]["milestones"]
    dst_text = dst_path.read_text(encoding="utf-8")
    trailing_nl = "\n" if dst_text.endswith("\n") else ""
    dst_lines = dst_text.splitlines()

    for mid in MILESTONE_IDS:
        s_all = [t for t in src_tasks if t.milestone_id == mid]
        d_all = [t for t in dst_tasks if t.milestone_id == mid]
        for s_task, d_task in zip(s_all, d_all):
            mark = "x" if s_task.checked else " "
            dst_lines[d_task.line_idx] = re.sub(
                r"^(\s*- \[)[ xX](\])",
                rf"\g<1>{mark}\g<2>",
                dst_lines[d_task.line_idx],
                count=1,
            )

    dst_path.write_text("\n".join(dst_lines) + trailing_nl, encoding="utf-8")


def build_readme_block(
    target_lang: str,
    counts: dict[str, tuple[int, int]],
    heading_stats: dict[str, MilestoneStats],
) -> str:
    milestone_file = FILES[target_lang]["milestones"].name.replace(" ", "%20")
    overall_done = sum(counts[m][0] for m in MILESTONE_IDS)
    overall_total = sum(counts[m][1] for m in MILESTONE_IDS)
    overall_pct = format_pct(overall_done, overall_total)
    overall_bar = render_bar(overall_done, overall_total, 20)

    lines: list[str] = [MARKER_START]

    if target_lang == "pl":
        lines.append(
            f"**Postęp ogólny (M0–M5):** `{overall_bar}` **{overall_pct}%** ({overall_done} / {overall_total} zadań)"
        )
        lines.append("")
        lines.append("| Etap gotowości | Postęp | Ukończono |")
        lines.append("|---|---|---:|")
    else:
        lines.append(
            f"**Overall Progress (M0–M5):** `{overall_bar}` **{overall_pct}%** ({overall_done} / {overall_total} tasks)"
        )
        lines.append("")
        lines.append("| Readiness Gate | Progress | Completed |")
        lines.append("|---|---|---:|")

    for gate_label, gate_ids in GATES[target_lang]:
        g_done = sum(counts[m][0] for m in gate_ids)
        g_total = sum(counts[m][1] for m in gate_ids)
        g_pct = format_pct(g_done, g_total)
        g_bar = render_bar(g_done, g_total, 12)
        lines.append(f"| **{gate_label}** | `{g_bar}` {g_pct}% | {g_done} / {g_total} |")

    lines.append("")
    if target_lang == "pl":
        lines.append("| Kamień milowy | Postęp | Zadania |")
        lines.append("|---|---|---:|")
    else:
        lines.append("| Milestone | Progress | Tasks |")
        lines.append("|---|---|---:|")

    for mid in MILESTONE_IDS:
        done, total = counts[mid]
        pct = format_pct(done, total)
        bar = render_bar(done, total, 16)
        slug = heading_stats[mid].slug
        label = SHORT_NAMES[target_lang][mid]
        lines.append(
            f"| [**{mid}** — {label}]({milestone_file}#{slug}) | `{bar}` {pct}% | {done} / {total} |"
        )

    lines.append("")
    if target_lang == "pl":
        lines.append(
            "<sub>Zlicza pojedyncze zadania sprawdzenia okablowania w M0–M5 (M6 Poza zakresem jest wyłączony). "
            "W Obsidianie paski aktualizują się na żywo przez wtyczkę Dataview; w README odświeżysz je poleceniem "
            "`python3 scripts/update_progress.py`.</sub>"
        )
    else:
        lines.append(
            "<sub>Counts leaf wiring check tasks across M0–M5 (M6 Out of Scope is excluded). "
            "In Obsidian, bars update live via Dataview; refresh these README tables with "
            "`python3 scripts/update_progress.py`.</sub>"
        )

    lines.append(MARKER_END)
    return "\n".join(lines)


def update_readme_file(readme_path: Path, block: str, check_only: bool) -> bool:
    content = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END),
        flags=re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Progress markers not found in {readme_path}")
    updated = pattern.sub(lambda _m: block, content, count=1)
    changed = updated != content
    if changed and not check_only:
        readme_path.write_text(updated, encoding="utf-8")
    return changed


def choose_source(
    source: str,
    pl_stats: dict[str, MilestoneStats],
    en_stats: dict[str, MilestoneStats],
) -> tuple[str, bool]:
    if source in ("pl", "en"):
        return source, False
    differs = any(
        (pl_stats[m].done, pl_stats[m].total) != (en_stats[m].done, en_stats[m].total)
        for m in MILESTONE_IDS
    )
    if not differs:
        return "pl", False
    pl_done = sum(pl_stats[m].done for m in MILESTONE_IDS)
    en_done = sum(en_stats[m].done for m in MILESTONE_IDS)
    chosen = "en" if en_done > pl_done else "pl"
    return chosen, True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        choices=["auto", "pl", "en"],
        default="auto",
        help="Milestone checklist source for README progress counts (default: auto).",
    )
    parser.add_argument(
        "--sync-from",
        choices=["pl", "en"],
        default=None,
        help="Mirror checkbox states from the chosen language milestone file to the other before updating READMEs.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry run: exit with code 1 if README.md or README.en.md would change.",
    )
    args = parser.parse_args(argv)

    if args.sync_from:
        if args.check:
            print("Cannot combine --sync-from with --check.", file=sys.stderr)
            return 2
        sync_checkboxes(args.sync_from)

    pl_stats, _ = parse_milestones(FILES["pl"]["milestones"])
    en_stats, _ = parse_milestones(FILES["en"]["milestones"])

    chosen, differed = choose_source(args.source, pl_stats, en_stats)
    if differed:
        print(
            f"Note: PL and EN milestone checklists differ; using '{chosen}' for README tables. "
            f"Run with --sync-from {chosen} to mirror checkbox states.",
            file=sys.stderr,
        )

    source_stats = pl_stats if chosen == "pl" else en_stats
    counts = {mid: (source_stats[mid].done, source_stats[mid].total) for mid in MILESTONE_IDS}
    heading_by_lang = {"pl": pl_stats, "en": en_stats}

    any_changed = False
    for lang in ("pl", "en"):
        block = build_readme_block(lang, counts, heading_by_lang[lang])
        changed = update_readme_file(FILES[lang]["readme"], block, check_only=args.check)
        any_changed = any_changed or changed

    if args.check and any_changed:
        print("README progress tables are out of date. Run: python3 scripts/update_progress.py", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
