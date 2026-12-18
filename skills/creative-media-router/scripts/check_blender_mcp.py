#!/usr/bin/env python3
"""Verify the registered local server exposes tools; do not require or modify a Blender scene."""

import asyncio
import json
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(
        command="/opt/homebrew/bin/uvx",
        args=["--python", "3.12", "mcp-for-blender==2.3.1"],
        env={**os.environ, "DISABLE_TELEMETRY": "true", "BLENDERMCP_NO_UPDATE_CHECK": "1", "BLENDER_HOST": "127.0.0.1", "BLENDER_PORT": "9876"},
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            info = await session.initialize()
            tools = await session.list_tools()
            names = sorted(t.name for t in tools.tools)
            assert {"get_addon_status", "get_scene_info", "execute_blender_code", "look"} <= set(names), names
            print(json.dumps({"server": info.serverInfo.name, "version": info.serverInfo.version, "tool_count": len(names), "tools": names, "status": "PASS", "scene_connection": "not tested; no user scene opened"}, indent=2))


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(main(), timeout=45))
