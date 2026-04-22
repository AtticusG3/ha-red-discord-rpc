"""
Test Red's JSON-RPC (WebSocket) against the HA Red RPC cog.

Requires:
  - Red running with ``--rpc`` and ``--rpc-port`` (default 6133)
  - Cog ``ha_red_rpc`` loaded
  - Audio cog loaded
  - Environment variables set (see below)

Usage (PowerShell)::

    $env:HA_RPC_GUILD_ID = "123456789012345678"
    $env:HA_RPC_CHANNEL_ID = "123456789012345679"
    $env:HA_RPC_ACTOR_ID = "123456789012345680"
    python scripts/ha_red_rpc_test.py

Optional::

    $env:HA_RPC_PORT = "6133"
    $env:HA_RPC_HOST = "127.0.0.1"
    $env:HA_RPC_PLAY_QUERY = "never gonna give you up"
    $env:HA_RPC_PLAYLIST_NAME = "MySavedPlaylist"

Home Assistant (same host as Red): use ``shell_command`` to run this script with
env vars set, or call the WebSocket JSON-RPC from a small helper (Red binds RPC
to ``127.0.0.1`` only; HA must run on the same machine or use a secure tunnel).
"""

from __future__ import annotations

import asyncio
import json
import os
import sys


def _require_env(name: str) -> int:
    raw = os.environ.get(name)
    if not raw:
        print(f"[X] Missing env {name}", file=sys.stderr)
        sys.exit(2)
    return int(raw.strip())


async def _main() -> None:
    try:
        from aiohttp_json_rpc.client import JsonRpcClient
    except ImportError:
        print(
            "[X] Install aiohttp-json-rpc in the same Python as Red "
            "(pip install aiohttp-json-rpc)",
            file=sys.stderr,
        )
        sys.exit(1)

    host = os.environ.get("HA_RPC_HOST", "127.0.0.1").strip()
    port = int(os.environ.get("HA_RPC_PORT", "6133").strip())
    guild_id = _require_env("HA_RPC_GUILD_ID")
    channel_id = _require_env("HA_RPC_CHANNEL_ID")
    actor_id = _require_env("HA_RPC_ACTOR_ID")

    url = f"ws://{host}:{port}/"
    client = JsonRpcClient()
    await client.connect(host, port, url="/", protocol="ws")

    try:
        # Red uses get_name(): built-ins on RedRpc are GET_METHODS, not get_methods.
        methods = await client.call("GET_METHODS", timeout=5)
        print("[OK] RPC methods sample (first 15):")
        for m in list(methods)[:15]:
            print(f"    {m}")
        if "HAREDRPC__QUEUE" not in methods:
            print(
                "[!] HAREDRPC__QUEUE not in get_methods; load cogs.ha_red_rpc on the bot.",
                file=sys.stderr,
            )

        q = await client.call(
            "HAREDRPC__QUEUE",
            params=[guild_id],
            timeout=30,
        )
        print("[OK] HAREDRPC__QUEUE result:")
        print(json.dumps(q, indent=2))

        pause = await client.call(
            "HAREDRPC__PAUSE",
            params=[guild_id, channel_id, actor_id],
            timeout=60,
        )
        print("[OK] HAREDRPC__PAUSE result:")
        print(json.dumps(pause, indent=2))

        test_query = os.environ.get("HA_RPC_PLAY_QUERY", "never gonna give you up")
        play = await client.call(
            "HAREDRPC__PLAY",
            params=[guild_id, channel_id, test_query, actor_id],
            timeout=120,
        )
        print("[OK] HAREDRPC__PLAY result:")
        print(json.dumps(play, indent=2))

        pl_name = os.environ.get("HA_RPC_PLAYLIST_NAME", "").strip()
        if pl_name:
            pl = await client.call(
                "HAREDRPC__PLAYLIST_START",
                params=[guild_id, channel_id, pl_name, actor_id],
                timeout=300,
            )
            print("[OK] HAREDRPC__PLAYLIST_START result:")
            print(json.dumps(pl, indent=2))
    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(_main())
