from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle


ACCENT = "#1f77b4"
DARK = "#222222"
MID = "#666666"
FAINT = "#dddddd"
BG = "white"


def regular_polygon(center, radius, n, rotation_deg=90):
    cx, cy = center
    pts = []
    for k in range(n):
        ang = math.radians(rotation_deg + 360.0 * k / n)
        pts.append((cx + radius * math.cos(ang), cy + radius * math.sin(ang)))
    return pts


def next_output_path(prefix="construction_figure", folder="export", ext=".png") -> Path:
    folder_path = Path(folder)
    folder_path.mkdir(parents=True, exist_ok=True)
    i = 1
    while True:
        candidate = folder_path / f"{prefix}_{i}{ext}"
        if not candidate.exists():
            return candidate
        i += 1


def add_panel_box(ax, x, y, w, h):
    ax.add_patch(
        Rectangle((x, y), w, h, facecolor="none", edgecolor=FAINT, linewidth=1.0, zorder=0)
    )


def draw_face_panel(ax, center, radius, label, move_kind=None):
    pts = regular_polygon(center, radius, 5, rotation_deg=90)
    ax.add_patch(Polygon(pts, closed=True, fill=False, edgecolor=DARK, linewidth=2.0))

    for (x, y) in pts:
        ax.add_patch(Circle((x, y), radius * 0.045, color=DARK, zorder=3))

    cx, cy = center

    vx, vy = pts[0]
    ex1, ey1 = pts[0]
    ex2, ey2 = pts[1]
    mx, my = (ex1 + ex2) / 2, (ey1 + ey2) / 2
    fx = 0.56 * vx + 0.44 * mx
    fy = 0.56 * vy + 0.44 * my

    ax.add_patch(Circle((fx, fy), radius * 0.062, color=ACCENT, zorder=5))

    if move_kind == "face":
        ex1b, ey1b = pts[1]
        ex2b, ey2b = pts[2]
        mxb, myb = (ex1b + ex2b) / 2, (ey1b + ey2b) / 2
        vx2, vy2 = pts[1]
        tx = 0.56 * vx2 + 0.44 * mxb
        ty = 0.56 * vy2 + 0.44 * myb

        ax.add_patch(Circle((tx, ty), radius * 0.050, color=ACCENT, alpha=0.95, zorder=5))
        ax.add_patch(
            FancyArrowPatch(
                (fx, fy),
                (tx, ty),
                connectionstyle="arc3,rad=-0.28",
                arrowstyle="-|>",
                mutation_scale=15,
                linewidth=2.0,
                color=ACCENT,
                zorder=4,
            )
        )

    elif move_kind == "vertex":
        ex1b, ey1b = pts[4]
        ex2b, ey2b = pts[0]
        mxb, myb = (ex1b + ex2b) / 2, (ey1b + ey2b) / 2
        tx = 0.58 * vx + 0.42 * mxb
        ty = 0.58 * vy + 0.42 * myb

        ax.add_patch(Circle((tx, ty), radius * 0.050, color=ACCENT, alpha=0.95, zorder=5))
        ax.add_patch(
            Circle((vx, vy), radius * 0.060, fill=False, edgecolor=ACCENT, linewidth=1.6, zorder=4)
        )
        ax.add_patch(
            FancyArrowPatch(
                (fx, fy),
                (tx, ty),
                connectionstyle="arc3,rad=0.55",
                arrowstyle="-|>",
                mutation_scale=15,
                linewidth=2.0,
                color=ACCENT,
                zorder=4,
            )
        )

    ax.text(cx, cy - radius * 1.35, label, fontsize=13, color=DARK, ha="center")


def draw_graph_glyph(ax, center, radius, label):
    cx, cy = center
    outer = regular_polygon((cx, cy), radius, 8, rotation_deg=22.5)
    inner = regular_polygon((cx, cy), radius * 0.52, 4, rotation_deg=45)

    for i in range(8):
        x1, y1 = outer[i]
        x2, y2 = outer[(i + 1) % 8]
        ax.plot([x1, x2], [y1, y2], color=MID, linewidth=1.0, zorder=1)

    for i in range(4):
        x1, y1 = outer[2 * i]
        x2, y2 = inner[i]
        ax.plot([x1, x2], [y1, y2], color=ACCENT, linewidth=1.2, zorder=1)

    for x, y in outer:
        ax.add_patch(Circle((x, y), radius * 0.08, color=ACCENT, zorder=2))
    for x, y in inner:
        ax.add_patch(Circle((x, y), radius * 0.09, color=DARK, zorder=2))

    ax.text(cx, cy + 0.30, label, fontsize=14, color=DARK, ha="center", va="center")


def draw_quotient_panel(
    ax,
    x,
    y,
    w,
    h,
    left_label="120 flags",
    mid_label="60 states",
    right_label=r"$G_{60}$",
    panel_label="D. quotient",
):
    add_panel_box(ax, x, y, w, h)

    ymid = y + 0.62 * h
    x1 = x + 0.18 * w
    x2 = x + 0.50 * w
    x3 = x + 0.82 * w

    ax.add_patch(Circle((x1, ymid), 0.21, fill=False, edgecolor=DARK, linewidth=1.8))
    ax.add_patch(Circle((x2, ymid), 0.21, fill=False, edgecolor=DARK, linewidth=1.8))
    draw_graph_glyph(ax, (x3, ymid), 0.17, right_label)

    ax.text(x1, ymid + 0.30, left_label, fontsize=13, color=DARK, ha="center", va="center")
    ax.text(x2, ymid + 0.30, mid_label, fontsize=13, color=DARK, ha="center", va="center")

    ax.add_patch(
        FancyArrowPatch(
            (x1 + 0.25, ymid),
            (x2 - 0.25, ymid),
            arrowstyle="-|>",
            mutation_scale=18,
            linewidth=1.9,
            color=ACCENT,
        )
    )
    ax.add_patch(
        FancyArrowPatch(
            (x2 + 0.25, ymid),
            (x3 - 0.25, ymid),
            arrowstyle="-|>",
            mutation_scale=18,
            linewidth=1.9,
            color=ACCENT,
        )
    )

    ax.text(x + 0.5 * w, y + 0.10 * h, panel_label, fontsize=13, color=DARK, ha="center")


def generate_construction_figure(
    output_path: str | None = None,
    output_prefix: str = "construction_figure",
    figsize=(16, 4.3),
    panel_a="A. local flag",
    panel_b="B. face move",
    panel_c="C. vertex move",
    panel_d="D. quotient",
    left_label="120 flags",
    mid_label="60 states",
    right_label=r"$G_{60}$",
):
    if output_path is None:
        output_path = str(next_output_path(prefix=output_prefix))

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    fig = plt.figure(figsize=figsize, dpi=220, facecolor=BG)
    ax = plt.gca()
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 4.3)
    ax.axis("off")

    add_panel_box(ax, 0.30, 0.95, 3.45, 2.20)
    add_panel_box(ax, 4.00, 0.95, 3.45, 2.20)
    add_panel_box(ax, 7.70, 0.95, 3.45, 2.20)

    draw_face_panel(ax, center=(2.00, 2.10), radius=0.73, label=panel_a)
    draw_face_panel(ax, center=(5.70, 2.10), radius=0.73, label=panel_b, move_kind="face")
    draw_face_panel(ax, center=(9.40, 2.10), radius=0.73, label=panel_c, move_kind="vertex")

    for a, b in [(3.60, 4.55), (7.30, 8.25), (10.95, 11.75)]:
        ax.add_patch(
            FancyArrowPatch(
                (a, 2.10),
                (b, 2.10),
                arrowstyle="-|>",
                mutation_scale=20,
                linewidth=2.0,
                color=MID,
            )
        )

    draw_quotient_panel(
        ax,
        11.40,
        0.72,
        4.30,
        2.55,
        left_label=left_label,
        mid_label=mid_label,
        right_label=right_label,
        panel_label=panel_d,
    )

    plt.tight_layout()
    plt.savefig(output_path, bbox_inches="tight")
    plt.close(fig)
    print(f"saved: {output_path}")


if __name__ == "__main__":
    generate_construction_figure(output_prefix="thalean_construction_figure")
