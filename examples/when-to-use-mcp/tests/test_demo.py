import asyncio
import json
import unittest

from demo import inspect_run


class TrainingRunTests(unittest.TestCase):
    def test_tool_discovery_and_lookup(self):
        catalog, result = asyncio.run(inspect_run("run-42"))
        tool, = catalog
        assert tool.name == "get_training_status"
        assert "run_id" in tool.inputSchema["required"]
        assert not result.isError
        assert json.loads(result.content[0].text)["reason"] == "worker memory limit exceeded"


    def test_unknown_run_is_reported_as_error(self):
        _, result = asyncio.run(inspect_run("missing"))
        assert result.isError
        assert "Unknown training run" in result.content[0].text
