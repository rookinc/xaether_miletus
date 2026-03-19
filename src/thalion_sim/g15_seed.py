from __future__ import annotations

import networkx as nx
import matplotlib.pyplot as plt


def build_g15() -> nx.Graph:
    """
    Build the conservative seed graph G15 ≅ L(Petersen).

    This is the canonical 15-vertex quotient core used as the initial
    simulator seed. It is not a reconstruction of the full 60-vertex
    Thalean graph.
    """
    petersen = nx.petersen_graph()
    g15 = nx.line_graph(petersen)
    g15 = nx.convert_node_labels_to_integers(g15, ordering="sorted")
    return g15


def invariants(G: nx.Graph) -> dict[str, object]:
    return {
        "vertices": G.number_of_nodes(),
        "edges": G.number_of_edges(),
        "degree_set": sorted({deg for _, deg in G.degree()}),
        "diameter": nx.diameter(G),
    }


def draw_g15(
    output_path: str = "g15_line_graph_of_petersen.png",
    seed: int = 15,
) -> None:
    G = build_g15()
    pos = nx.spring_layout(G, seed=seed)

    fig, ax = plt.subplots(figsize=(8, 8))
    nx.draw_networkx(
        G,
        pos=pos,
        ax=ax,
        with_labels=True,
        font_size=8,
        node_size=500,
        width=1.5,
    )

    ax.set_title("G15 ≅ L(Petersen)", fontsize=14)
    fig.text(
        0.5,
        0.02,
        "Conservative simulator seed: 15-vertex quotient core; not the full G60.",
        ha="center",
        fontsize=10,
    )
    ax.set_axis_off()

    plt.tight_layout(rect=[0, 0.05, 1, 1])
    plt.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    G = build_g15()
    info = invariants(G)

    print("Graph: G15 ≅ L(Petersen)")
    print(f"vertices   : {info['vertices']}")
    print(f"edges      : {info['edges']}")
    print(f"degree set : {info['degree_set']}")
    print(f"diameter   : {info['diameter']}")
    print()
    print(
        "Note: this is the conservative quotient-core seed for the simulator, "
        "not a reconstruction of the full 60-vertex Thalean graph."
    )

    output_path = "g15_line_graph_of_petersen.png"
    draw_g15(output_path=output_path)
    print(f"saved      : {output_path}")


if __name__ == "__main__":
    main()
