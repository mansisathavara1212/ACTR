import networkx as nx
import matplotlib.pyplot as plt

# ACTR: Adaptive Congestion and Trust-Aware Routing
# Interactive candidate-route scoring prototype

BASE_NODES = {
    "A": {"queue": 0.20, "trust": 0.90, "energy": 0.90},
    "B": {"queue": 0.30, "trust": 0.85, "energy": 0.80},
    "C": {"queue": 0.15, "trust": 0.95, "energy": 0.85},
    "D": {"queue": 0.25, "trust": 0.90, "energy": 0.75},
    "E": {"queue": 0.20, "trust": 0.95, "energy": 0.90},
}

CANDIDATE_PATHS = [
    ["S", "A", "T"],
    ["S", "B", "D", "T"],
    ["S", "C", "E", "T"],
]

SOURCE = "S"
DESTINATION = "T"


def read_number(prompt, default, minimum=0.0, maximum=1.0):
    while True:
        raw = input(f"{prompt} [{default:.2f}]: ").strip()
        if raw == "":
            return default
        try:
            value = float(raw)
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Please enter a valid number.")


def get_node_conditions():
    nodes = {name: values.copy() for name, values in BASE_NODES.items()}

    print("\nEnter values from 0.00 to 1.00.")
    print("Congestion: 0 = no congestion, 1 = highly congested")
    print("Trust:      0 = low trust, 1 = high trust")
    print("Energy:     0 = low remaining energy, 1 = full energy")
    print("Press Enter to keep each default value.\n")

    for node in nodes:
        print(f"Node {node}")
        nodes[node]["queue"] = read_number("  Congestion", nodes[node]["queue"])
        nodes[node]["trust"] = read_number("  Trust", nodes[node]["trust"])
        nodes[node]["energy"] = read_number("  Residual energy", nodes[node]["energy"])
        print()

    return nodes


def calculate_weights(nodes):
    intermediate_nodes = list(nodes.values())
    avg_queue = sum(n["queue"] for n in intermediate_nodes) / len(intermediate_nodes)
    avg_trust = sum(n["trust"] for n in intermediate_nodes) / len(intermediate_nodes)
    avg_energy = sum(n["energy"] for n in intermediate_nodes) / len(intermediate_nodes)

    congestion_raw = 0.25 + 0.35 * avg_queue
    trust_raw = 0.25 + 0.30 * (1 - avg_trust)
    energy_raw = 0.25 + 0.30 * (1 - avg_energy)
    hop_raw = 0.15

    total = congestion_raw + trust_raw + energy_raw + hop_raw

    return {
        "congestion": congestion_raw / total,
        "trust": trust_raw / total,
        "energy": energy_raw / total,
        "hops": hop_raw / total,
    }


def score_path(path, nodes, weights):
    intermediate = path[1:-1]

    congestion_score = sum(1 - nodes[n]["queue"] for n in intermediate) / len(intermediate)
    trust_score = sum(nodes[n]["trust"] for n in intermediate) / len(intermediate)
    energy_score = sum(nodes[n]["energy"] for n in intermediate) / len(intermediate)

    hop_count = len(path) - 1
    max_hops = max(len(p) - 1 for p in CANDIDATE_PATHS)
    hop_score = 1 - hop_count / (max_hops + 1)

    total_score = (
        weights["congestion"] * congestion_score
        + weights["trust"] * trust_score
        + weights["energy"] * energy_score
        + weights["hops"] * hop_score
    )

    return {
        "congestion": congestion_score,
        "trust": trust_score,
        "energy": energy_score,
        "hops": hop_score,
        "total": total_score,
    }


def build_graph():
    graph = nx.Graph()
    graph.add_edges_from([
        ("S", "A"), ("A", "T"),
        ("S", "B"), ("B", "D"), ("D", "T"),
        ("S", "C"), ("C", "E"), ("E", "T"),
    ])
    positions = {
        "S": (0, 1),
        "A": (1, 2),
        "B": (1, 1),
        "C": (1, 0),
        "D": (2, 1.5),
        "E": (2, 0.5),
        "T": (3, 1),
    }
    return graph, positions


def display_results(nodes, weights, results, best_index):
    graph, positions = build_graph()
    best_path = CANDIDATE_PATHS[best_index]
    best_edges = list(zip(best_path, best_path[1:]))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5))
    fig.suptitle("ACTR - Adaptive Route Selection", fontsize=15, fontweight="bold")

    nx.draw_networkx_nodes(graph, positions, node_size=1100, node_color="#dcecff", ax=ax1)
    nx.draw_networkx_labels(graph, positions, font_size=10, font_weight="bold", ax=ax1)
    nx.draw_networkx_edges(graph, positions, width=2, edge_color="#9aa4b2", ax=ax1)
    nx.draw_networkx_edges(
        graph, positions, edgelist=best_edges, width=4,
        edge_color="#16834a", ax=ax1
    )
    ax1.set_title(f"Selected route: {' → '.join(best_path)}")
    ax1.axis("off")

    labels = [" → ".join(path) for path in CANDIDATE_PATHS]
    values = [item["total"] for item in results]
    bars = ax2.bar(labels, values, color=["#9aa4b2"] * len(values))
    bars[best_index].set_color("#16834a")
    ax2.set_ylim(0, 1)
    ax2.set_ylabel("Composite route score")
    ax2.set_title("Candidate route score comparison")
    ax2.tick_params(axis="x", rotation=15)

    for bar, value in zip(bars, values):
        ax2.text(bar.get_x() + bar.get_width() / 2, value + 0.015,
                 f"{value:.3f}", ha="center", va="bottom")

    plt.tight_layout()
    plt.show()


def run_demo():
    print("=" * 58)
    print("ACTR: ADAPTIVE CONGESTION AND TRUST-AWARE ROUTING")
    print("=" * 58)
    print("Source:", SOURCE, "| Destination:", DESTINATION)
    print("\nCandidate paths:")
    for index, path in enumerate(CANDIDATE_PATHS, start=1):
        print(f"  {index}. {' -> '.join(path)}")

    while True:
        nodes = get_node_conditions()
        weights = calculate_weights(nodes)
        results = [score_path(path, nodes, weights) for path in CANDIDATE_PATHS]
        best_index = max(range(len(results)), key=lambda i: results[i]["total"])

        print("\nAdaptive weights")
        for name, value in weights.items():
            print(f"  {name.capitalize():12s}: {value:.3f}")

        print("\nRoute comparison")
        print(f"{'Candidate path':18s} {'Cong.':>7s} {'Trust':>7s} "
              f"{'Energy':>7s} {'Hops':>7s} {'Total':>7s}")
        for path, result in zip(CANDIDATE_PATHS, results):
            label = " -> ".join(path)
            print(f"{label:18s} {result['congestion']:7.3f} "
                  f"{result['trust']:7.3f} {result['energy']:7.3f} "
                  f"{result['hops']:7.3f} {result['total']:7.3f}")

        print(f"\nACTR selected: {' -> '.join(CANDIDATE_PATHS[best_index])}")
        print("Reason: this candidate has the highest composite score.")

        display_results(nodes, weights, results, best_index)

        again = input("\nWould you like to change conditions and run again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("\nACTR demo finished.")
            break


if __name__ == "__main__":
    run_demo()
