from emit_lineage import build_lineage_event, emit_event


def emit_orders_to_finance_pipeline():
    steps = [
        {
            "job_name": "cleaned_orders_job",
            "inputs": [{"namespace": "datapact", "name": "raw_orders"}],
            "outputs": [{"namespace": "datapact", "name": "daily_revenue_table"}],
        },
        {
            "job_name": "exec_dashboard_job",
            "inputs": [{"namespace": "datapact", "name": "daily_revenue_table"}],
            "outputs": [{"namespace": "datapact", "name": "finance_report"}],
        },
    ]

    for step in steps:
        event = build_lineage_event(
            job_name=step["job_name"],
            inputs=step["inputs"],
            outputs=step["outputs"],
        )
        res = emit_event(event)
        print(f"Emitted {step['job_name']}: {res}")


if __name__ == "__main__":
    emit_orders_to_finance_pipeline()