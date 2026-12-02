from mcp.server.fastmcp import FastMCP

server = FastMCP("training-jobs")
JOBS = {"run-42": {"state": "failed", "reason": "worker memory limit exceeded"}}


@server.tool()
def get_training_status(run_id: str) -> dict[str, str]:
    """Look up the recorded state and reason for an exact training run ID."""
    if run_id not in JOBS:
        raise ValueError("Unknown training run")
    return {"run_id": run_id, **JOBS[run_id]}


if __name__ == "__main__":
    server.run(transport="stdio")
