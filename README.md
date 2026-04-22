# Home Assistant Red Discord RPC

Bridge Home Assistant and Red-DiscordBot audio controls using JSON-RPC over WebSocket.

## What is in this repository

- `custom_components/red_discord_rpc`: Home Assistant custom integration.
- `cogs/ha_red_rpc`: Red cog that exposes RPC methods for playback and queue control.
- `docs/`: admin and user guides for running the bot and music features.
- `tests/`: pytest-based integration test coverage.

## Quick start

1. Install the custom component from `custom_components/red_discord_rpc`.
2. Load the `ha_red_rpc` cog on your Red bot.
3. Run Red with RPC enabled (`--rpc`).
4. Add the integration in Home Assistant and configure guild, channel, and actor IDs.

More details are available in `custom_components/red_discord_rpc/README.md` and `docs/README.md`.
