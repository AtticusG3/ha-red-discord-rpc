"""
Inspect Red JSON-RPC capabilities and method metadata.

This script prints:
  - GET_METHODS
  - GET_METHOD_INFO for each method
  - GET_TOPIC
  - GET_SUBSCRIPTIONS

Usage (PowerShell):

    $env:HA_RPC_HOST = "127.0.0.1"
    $env:HA_RPC_PORT = "6133"
    python scripts/ha_red_rpc_introspect.py
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
from typing import Any


def _json_dump(value: Any) -> str:
    return json.dumps(value, indent=2, sort_keys=True, default=str)


async def _safe_call(client: Any, method: str, params: list[Any] | None = None) -> Any:
    try:
        if params is None:
            return await client.call(method, timeout=20)
        return await client.call(method, params=params, timeout=20)
    except Exception as exc:  # pragma: no cover - diagnostic script
        return {"error": str(exc)}


async def _main() -> None:
    try:
        from aiohttp_json_rpc.client import JsonRpcClient
    except ImportError:
        print(
            "[X] Missing dependency: aiohttp-json-rpc",
            file=sys.stderr,
        )
        print("[X] Install with: pip install aiohttp-json-rpc", file=sys.stderr)
        sys.exit(1)

    host = os.environ.get("HA_RPC_HOST", "127.0.0.1").strip()
    port = int(os.environ.get("HA_RPC_PORT", "6133").strip())

    client = JsonRpcClient()
    await client.connect(host, port, url="/", protocol="ws")
    try:
        methods = await _safe_call(client, "GET_METHODS")
        print("\n=== GET_METHODS ===")
        print(_json_dump(methods))

        if isinstance(methods, list):
            print("\n=== GET_METHOD_INFO (per method) ===")
            method_info: dict[str, Any] = {}
            for name in sorted(str(m) for m in methods):
                info = await _safe_call(client, "GET_METHOD_INFO", [name])
                method_info[name] = info
            print(_json_dump(method_info))
        else:
            print("\n[!] Skipping GET_METHOD_INFO because GET_METHODS was not a list.")

        topics = await _safe_call(client, "GET_TOPIC")
        print("\n=== GET_TOPIC ===")
        print(_json_dump(topics))

        subscriptions = await _safe_call(client, "GET_SUBSCRIPTIONS")
        print("\n=== GET_SUBSCRIPTIONS ===")
        print(_json_dump(subscriptions))
    finally:
        await client.disconnect()


if __name__ == "__main__":
    asyncio.run(_main())
