import networkx as nx
from graph_fetcher import build_lineage_graph, fetch_lineage_events


def calculate_blast_radius(graph: nx.DiGraph, broken_node: str) -> dict:
    if broken_node not in graph:
        return {
            "broken_node": broken_node,
            "found": False,
            "impacted_nodes": [],
            "impact_count": 0,
        }

    descendants = sorted(nx.descendants(graph, broken_node))
    impacted_jobs = [n for n in descendants if graph.nodes[n].get("node_type") == "job"]
    impacted_datasets = [n for n in descendants if graph.nodes[n].get("node_type") == "dataset"]

    return {
        "broken_node": broken_node,
        "found": True,
        "impacted_jobs": impacted_jobs,
        "impacted_datasets": impacted_datasets,
        "all_impacted_nodes": descendants,
        "impact_count": len(descendants),
    }


if __name__ == "__main__":
    events = fetch_lineage_events()
    graph = build_lineage_graph(events)

    report = calculate_blast_radius(graph, "raw_orders")
    print("Blast Radius Report for 'raw_orders':")
    print(report)