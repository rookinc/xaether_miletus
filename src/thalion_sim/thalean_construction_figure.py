import math
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch
import networkx as nx


ACCENT = "#1f77b4"
DARK = "#222222"
MID = "#666666"
LIGHT = "#bbbbbb"


def regular_polygon(center, radius, n, rotation_deg=90):
    cx, cy = center
    pts = []
    for k in range(n):
        ang = math.radians(rotation_deg + 360.0 * k / n)
        pts.append((cx + radius * math.cos(ang), cy + radius * math.sin(ang)))
    return pts


def draw_pentagon_face(ax, center, radius, title, show_flag=True, transport_mode=None):
    pts = regular_polygon(center, radius, 5, rotation_deg=90)
    poly = Polygon(pts, closed=True, fill=False, edgecolor=DARK, linewidth=2.2)
    ax.add_patch(poly)

    cx, cy = center

    # vertices
    for i, (x, y) in enumerate(pts):
        ax.add_patch(Circle((x, y), radius * 0.05, color=DARK))
        ax.text(
            x + radius * 0.08,
            y + radius * 0.05,
            f"v{i}",
            fontsize=9,
            color=MID,
            ha="center",
            va="center",
        )

    # edge labels
    for i in range(5):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % 5]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my, f"e{i}", fontsize=9, color=MID, ha="center", va="center")

    ax.text(cx, cy - radius * 1.25, title, fontsize=12, color=DARK, ha="center")

    if not show_flag:
        return

    # highlighted seed flag: choose edge e0 near top-right vertex v0
    v_idx = 0
    e_idx = 0
    vx, vy = pts[v_idx]
    ex1, ey1 = pts[e_idx]
    ex2, ey2 = pts[(e_idx + 1) % 5]
    mx, my = (ex1 + ex2) / 2, (ey1 + ey2) / 2

    fx = 0.55 * vx + 0.45 * mx
    fy = 0.55 * vy + 0.45 * my

    ax.add_patch(Circle((fx, fy), radius * 0.07, color=ACCENT, zorder=5))
    ax.text(
        fx,
        fy + radius * 0.16,
        r"flag $(v,e,f)$",
        fontsize=10,
        color=ACCENT,
        ha="center",
    )

    if transport_mode == "face":
        # move along the face to next edge incidence
        ex1b, ey1b = pts[1]
        ex2b, ey2b = pts[2]
        mxb, myb = (ex1b + ex2b) / 2, (ey1b + ey2b) / 2
        vx2, vy2 = pts[1]
        tx = 0.55 * vx2 + 0.45 * mxb
        ty = 0.55 * vy2 + 0.45 * myb
        ax.add_patch(Circle((tx, ty), radius * 0.055, color=ACCENT, alpha=0.8, zorder=5))
        arrow = FancyArrowPatch(
            (fx, fy),
            (tx, ty),
            connectionstyle="arc3,rad=-0.25",
            arrowstyle="-|>",
            mutation_scale=16,
            linewidth=2,
            color=ACCENT,
        )
        ax.add_patch(arrow)
        ax.text(
            cx,
            cy + radius * 1.18,
            "face transport",
            fontsize=11,
            color=ACCENT,
            ha="center",
        )

    elif transport_mode == "vertex":
        # move around a vertex-centered local incidence
        # use a second target near the same vertex but neighboring edge
        ex1b, ey1b = pts[4]
        ex2b, ey2b = pts[0]
        mxb, myb = (ex1b + ex2b) / 2, (ey1b + ey2b) / 2
        tx = 0.55 * vx + 0.45 * mxb
        ty = 0.55 * vy + 0.45 * myb
        ax.add_patch(Circle((tx, ty), radius * 0.055, color=ACCENT, alpha=0.8, zorder=5))
        arrow = FancyArrowPatch(
            (fx, fy),
            (tx, ty),
            connectionstyle="arc3,rad=0.35",
            arrowstyle="-|>",
            mutation_scale=16,
            linewidth=2,
            color=ACCENT,
        )
        ax.add_patch(arrow)
        ax.text(
            cx,
            cy + radius * 1.18,
            "vertex transport",
            fontsize=11,
            color=ACCENT,
            ha="center",
        )


def draw_quotient_panel(ax, x0, y0, w, h):
    # boxes
    xs = [x0 + 0.10 * w, x0 + 0.42 * w, x0 + 0.74 * w]
    y = y0 + 0.52 * h

    labels = ["120 flags", "60 chamber states", r"$G_{60}$"]
    subtitles = [
        "oriented local incidences",
        "opposite-edge quotient",
        "4-regular transport graph",
    ]

    for i, x in enumerate(xs):
        r = Circle((x, y), 0.08 * h, fill=False, linewidth=2, edgecolor=DARK)
        ax.add_patch(r)
        ax.text(x, y + 0.00 * h, labels[i], fontsize=12, ha="center", va="center", color=DARK)
        ax.text(x, y - 0.12 * h, subtitles[i], fontsize=9, ha="center", va="center", color=MID)

    # arrows between boxes
    for i in range(2):
        arr = FancyArrowPatch(
            (xs[i] + 0.09 * h, y),
            (xs[i + 1] - 0.09 * h, y),
            arrowstyle="-|>",
            mutation_scale=18,
            linewidth=2,
            color=ACCENT,
        )
        ax.add_patch(arr)

    ax.text(
        x0 + 0.5 * w,
        y0 + 0.83 * h,
        "quotient and graph outcome",
        fontsize=12,
        color=DARK,
        ha="center",
    )

    ax.text(
        x0 + 0.5 * w,
        y0 + 0.20 * h,
        r"$G_{60}\;\to\;G_{30}\;\to\;G_{15}\cong L(\mathrm{Petersen})$",
        fontsize=13,
        color=ACCENT,
        ha="center",
    )

    # tiny G15 icon
    g15 = nx.convert_node_labels_to_integers(nx.line_graph(nx.petersen_graph()), ordering="sorted")
    pos = nx.spring_layout(g15, seed=15)

    # normalize into a small region
    minx = min(p[0] for p in pos.values())
    maxx = max(p[0] for p in pos.values())
    miny = min(p[1] for p in pos.values())
    maxy = max(p[1] for p in pos.values())

    def map_pt(p):
        px, py = p
        sx = (px - minx) / (maxx - minx + 1e-9)
        sy = (py - miny) / (maxy - miny + 1e-9)
        X = x0 + 0.72 * w + 0.20 * w * sx
        Y = y0 + 0.03 * h + 0.12 * h * sy
        return X, Y

    for a, b in g15.edges():
        xa, ya = map_pt(pos[a])
        xb, yb = map_pt(pos[b])
        ax.plot([xa, xb], [ya, yb], color=LIGHT, linewidth=0.8, zorder=1)

    for n in g15.nodes():
        xn, yn = map_pt(pos[n])
        ax.add_patch(Circle((xn, yn), 0.008 * h, color=ACCENT, zorder=2))


def generate_thalean_construction_figure(output_path="export/thalean_construction_figure.png"):
    fig = plt.figure(figsize=(16, 5), dpi=220)
    ax = plt.gca()
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 5)
    ax.axis("off")

    # title
    ax.text(
        8,
        4.75,
        "Schematic of the local transport construction",
        fontsize=18,
        ha="center",
        color=DARK,
    )

    # panels A-C
    draw_pentagon_face(ax, center=(2.2, 2.6), radius=0.95, title="A. local flagged face", show_flag=True)
    draw_pentagon_face(
        ax,
        center=(5.8, 2.6),
        radius=0.95,
        title="B. face move",
        show_flag=True,
        transport_mode="face",
    )
    draw_pentagon_face(
        ax,
        center=(9.4, 2.6),
        radius=0.95,
        title="C. vertex move",
        show_flag=True,
        transport_mode="vertex",
    )

    # arrows between panels
    for x1, x2 in [(3.35, 4.65), (6.95, 8.25), (10.55, 11.45)]:
        arr = FancyArrowPatch(
            (x1, 2.6),
            (x2, 2.6),
            arrowstyle="-|>",
            mutation_scale=18,
            linewidth=2,
            color=MID,
        )
        ax.add_patch(arr)

    # panel D
    draw_quotient_panel(ax, x0=11.3, y0=0.5, w=4.3, h=3.5)

    # caption-ish footer inside figure
    ax.text(
        8,
        0.18,
        (
            "From local dodecahedral flag transport (face and vertex moves), one passes to an "
            "opposite-edge quotient to obtain 60 chamber states and the 60-vertex tetravalent graph."
        ),
        fontsize=11,
        color=MID,
        ha="center",
    )

    plt.tight_layout()
    plt.savefig(output_path, bbox_inches="tight")
    plt.close(fig)
    print(f"saved: {output_path}")


if __name__ == "__main__":
    generate_thalean_construction_figure()
