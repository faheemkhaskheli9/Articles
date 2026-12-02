# When Does an AI Tool Need MCP?

A training job fails overnight. In the morning, an engineer asks an assistant, “Why did run-42 stop?” The answer already exists in the job scheduler. If you own the assistant and the scheduler client, a Python function can fetch it in three lines. What would you gain by putting a Model Context Protocol server between them?

Now suppose the engineer asks the same question in their IDE, while the on-call team uses a separate incident assistant. Both teams need the same definition of a failed run. Neither wants to learn your scheduler API. That second caller changes the economics of the first integration.

## Follow one request

Model Context Protocol (MCP) gives an AI application a standard way to discover and use capabilities exposed by another program. In this example the IDE is the **host**. It owns the conversation, the model interaction and the decision to allow an action. An MCP **client** inside the IDE communicates with a **server** that knows how to query the scheduler. The scheduler can keep its existing API. [Official SDK architecture overview](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/)

When the engineer asks about run-42, the client can discover a tool named `get_training_status` through `tools/list`. Its schema tells the host that `run_id` is required. The host can present that tool to the model. If the model requests it and the host permits it, the client sends a `tools/call` request. The server returns a recorded state and reason. Only then does the assistant have evidence for an answer. Discovery can happen before the question arrives. [MCP tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)

A good answer here is short. “Run-42 failed because its worker exceeded the memory limit.” The record says nothing about which tensor, batch or process consumed the memory. A standard protocol makes the evidence easier to retrieve. Diagnosing the cause still requires a memory trace or additional logs.

## Choose what the server exposes

A **tool** fits a parameterized operation such as looking up one run. A **resource** fits addressable material such as a scheduler runbook that the host can read and attach as context. A **prompt** fits a reusable, user-selected workflow such as “triage a failed training run.” A server can expose just the tool. Check which capabilities the intended host supports before designing the other two. [MCP server primitives](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/)

Function calling and MCP can participate in the same request. Function calling gives the model a way to propose an operation and arguments. MCP gives the host a way to discover and invoke the implementation. If all tools live inside one application, its function dispatcher may already do everything you need.

## Try the boundary in Python

The companion uses a fictional scheduler record, one tool and a real client/server connection. The client chooses the call explicitly so you can inspect the integration without a model or an API key. Install the dependencies and run these commands from the example directory. [Example and environment setup](../../examples/when-to-use-mcp/README.md)

```sh
python -m pip install -r requirements.txt
python demo.py
python -m unittest discover -s tests -v
```

Look at the two sides of the example. In the server, the tool accepts an exact run ID and returns the scheduler's recorded facts. In the client, these three lines establish the session, discover the contract and exercise it.

```python
await session.initialize()
catalog = await session.list_tools()
result = await session.call_tool("get_training_status", {"run_id": run_id})
```

The demo launches the server as a subprocess and exchanges messages over standard input and output. You can point a compatible IDE at that same executable and ask the question in natural language. For a centrally hosted service, Streamable HTTP is another transport option. Moving to a network endpoint introduces deployment and access-control work, even when the tool's schema stays the same. [MCP transport documentation](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)

Try a missing run as well. The integration test checks that the response is marked as a tool error. An assistant that turns that error into “the job is still running” has introduced a new failure downstream of a perfectly good integration. That distinction matters when evaluating the finished product.

## When MCP earns its place

**Independent applications need the same capability.** The IDE and the incident assistant can consume one maintained tool contract. If you replace the scheduler, the server can translate the new status codes into the existing response. The saving is concrete when two teams would otherwise maintain that translation separately.

**Your intended host already speaks MCP.** Even with a single IDE, a small server may be the shortest route to putting private engineering tools inside the interface your team uses. Check this by connecting one read-only operation and invoking it from the actual host. A successful standalone demo establishes only part of that path.

**Customers bring their own systems.** An incident product might let each customer connect a different ticketing system. MCP can standardize discovery and invocation across those integrations. The names and meanings of operations can still differ. If your workflow depends on “close ticket” having precise semantics, define and test that contract explicitly.

## When to keep the direct call

**The workflow already knows the next step.** A nightly job that reads failed runs and sends a fixed report should call the scheduler directly. There is no tool-selection problem. A timeout, a retry policy and a clear failure signal are more valuable there than a discoverable tool catalog.

**One application owns a small, stable set of tools.** For an internal assistant with two Python functions, start with ordinary function calling. A second process adds another place to diagnose startup failures and version mismatches. Revisit MCP when an actual consumer needs the boundary or your chosen host requires it.

**The operation sits in a tight loop.** A video analytics pipeline that scores each frame should keep inference and batching inside the worker. If analysts want conversational access, expose a coarse operation such as “summarize detections for this clip.” Measure end-to-end latency at your expected concurrency before moving anything into the frame-processing path.

**The problem is retrieval quality.** If a support assistant keeps citing an outdated policy, inspect document versions, retrieval filters and the evidence supplied to the model. Wrapping the same search function in an MCP server can distribute those same stale results to more clients.

## The question to ask before exposing a write tool

Reading why run-42 failed is one capability. Restarting it on a paid GPU is another. Imagine the first restart succeeds but the response times out. If the host retries, can your scheduler distinguish a repeated request from a request for a second job? Define that behavior in the service, for example with an idempotency key tied to the authorized operation. A schema alone cannot settle it.

For a shared scheduler, derive the caller's access from authenticated identity and check it against the requested run. Treat log text returned by the scheduler as data, even if it contains instructions. For an expensive restart, show the user the run, target configuration and consequence before execution. These decisions belong to the host and service owners. [MCP security guidance](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices)

My decision test is to name the first consumer, the operation it needs and the integration work MCP removes. “Our on-call assistant and IDE can both inspect a training run through the same maintained contract” is a reason to build the server. “Our nightly script needs a status field” is a reason to call the scheduler and get on with the job.
