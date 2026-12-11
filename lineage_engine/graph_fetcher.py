import networkx as nx
import requests


def fetch_lineage_events(marquez_url: str = "http://127.0.0.1:5000/api/v1/lineage", node_id: str = "") -> list[dict]:
    params = {"nodeId": node_id} if node_id else {}
    response = requests.get(marquez_url, params=params, timeout=5)
    response.raise_for_status()
    data = response.json()
    return data.get("events", [])


def build_lineage_graph(events: list[dict]) -> nx.DiGraph:
    graph = nx.DiGraph()

    for event in events:
        job = event.get("job", {})
        job_name = job.get("name", "unknown_job")
        inputs = event.get("inputs", [])
        outputs = event.get("outputs", [])

        graph.add_node(job_name, node_type="job")

        for inp in inputs:
            inp_name = inp.get("name")
            if inp_name:
                graph.add_node(inp_name, node_type="dataset")
                graph.add_edge(inp_name, job_name, relation="consumed_by")

        for out in outputs:
            out_name = out.get("name")
            if out_name:
                graph.add_node(out_name, node_type="dataset")
                graph.add_edge(job_name, out_name, relation="produces")

    return graph


if __name__ == "__main__":
    events = fetch_lineage_events()
    graph = build_lineage_graph(events)
    print(f"Fetched {len(events)} events")
    print("Nodes:", list(graph.nodes()))
    print("Edges:", list(graph.edges()))