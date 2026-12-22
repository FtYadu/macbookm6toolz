import importlib.util
import sys
import unittest
from pathlib import Path


@unittest.skipUnless(importlib.util.find_spec("mcp"), "install requirements-mcp.txt")
class BridgeTest(unittest.IsolatedAsyncioTestCase):
    async def test_stdio(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        server = Path(__file__).resolve().parents[1] / "mcp_server.py"
        params = StdioServerParameters(command=sys.executable, args=[str(server)])
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as client:
                await client.initialize()
                names = {tool.name for tool in (await client.list_tools()).tools}
                self.assertEqual(names, {"find_guides", "read_guide"})
                results = await client.call_tool("find_guides", {"query": "campaign"})
                self.assertIn("campaign-audit", str(results.content))
                result = await client.call_tool("read_guide", {"path": "knowledge/media.md"})
                self.assertIn("Media ingest", result.content[0].text)
                for bad in ("../../etc/passwd", "private/notes.md", "tools/draft.py"):
                    failure = await client.call_tool("read_guide", {"path": bad})
                    self.assertTrue(failure.isError)
