from datetime import datetime, timezone
import uuid
import requests


def build_lineage_event(job_name: str, inputs: list[dict], outputs: list[dict], event_type: str = "COMPLETE") -> dict:
    return {
        "eventType": event_type,
        "eventTime": datetime.now(timezone.utc).isoformat(),
        "run": {
            "runId": str(uuid.uuid4()),
        },
        "job": {
            "namespace": "datapact",
            "name": job_name,
        },
        "inputs": inputs,
        "outputs": outputs,
        "producer": "https://github.com/DataPact/lineage_engine",
    }


def emit_event(event: dict, marquez_url: str = "http://127.0.0.1:5000/api/v1/lineage") -> dict:
    response = requests.post(marquez_url, json=event, timeout=5)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    sample_event = build_lineage_event(
        job_name="clean_users_etl_job",
        inputs=[
            {
                "namespace": "datapact",
                "name": "raw_users_table",
                "facets": {
                    "schema": {
                        "fields": [
                            {"name": "user_id", "type": "INTEGER"},
                            {"name": "email", "type": "VARCHAR"},
                            {"name": "signup_date", "type": "DATE"},
                        ]
                    }
                },
            }
        ],
        outputs=[
            {
                "namespace": "datapact",
                "name": "analytics_users_table",
            }
        ],
    )
    result = emit_event(sample_event)
    print("Lineage Event Sent Successfully:", result)