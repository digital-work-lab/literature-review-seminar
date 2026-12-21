"""Render content from course.yml (badges on index.qmd, charts on docs/evaluations.qmd)."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://fs-ise.github.io/literature-review-seminar"
CHART_COLOR = "#7253ed"


def semesters(root: Path = ROOT) -> list[dict[str, Any]]:
    course = yaml.safe_load((root / "course.yml").read_text(encoding="utf-8"))
    return sorted(course["semesters"], key=lambda s: s["id"])


def rating_average(items: list[dict[str, Any]]) -> float:
    """Mean of the semester averages, truncated to one decimal."""
    mean = sum(s["evaluation_average"] for s in items) / len(items)
    # round() first: floating-point results can be slightly below the exact decimal
    return math.floor(round(mean * 10, 6)) / 10


def total_participants(items: list[dict[str, Any]]) -> int:
    return sum(s["participants"] for s in items)


def evaluation_badges(root: Path = ROOT) -> str:
    items = semesters(root)
    return (
        f"[![Evaluations](https://img.shields.io/badge/Rating-★★★★★%20({rating_average(items)}%20/%205)-yellow)]"
        f"({SITE_URL}/docs/evaluations.html) "
        f"![Completion](https://img.shields.io/badge/Enrollment-{total_participants(items)}%20students-green)"
    )


def _line_chart(key: str, title: str, ylabel: str, ylim: tuple[float, float]):
    import matplotlib.pyplot as plt

    items = semesters()
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.plot(
        [s["name"] for s in items],
        [s[key] for s in items],
        color=CHART_COLOR,
        linewidth=4,
        marker="o",
        clip_on=False,
    )
    ax.set_title(title, pad=12)
    ax.set_ylabel(ylabel)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def rating_chart():
    return _line_chart("evaluation_average", "Student rating (overall)", "Indicator (1-5)", (1, 5))


def participation_chart():
    return _line_chart("participants", "Participation", "Number of students", (0, 15))
