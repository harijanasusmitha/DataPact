from fastapi import FastAPI
import uvicorn

app = FastAPI(title="DataPact Local Marquez Lineage Server")
lineage_events = []

@app.post("/api/v1/lineage")
def receive_lineage(event: dict):
    lineage_events.append(event)
    return {"status": "accepted", "total_events": len(lineage_events)}

@app.get("/api/v1/lineage")
def get_lineage(nodeId: str = ""):
    return {"nodeId": nodeId, "events": lineage_events}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=5000)