# Home Assistant + RedBot Media Player (Beginner Guide)

Control your Red-DiscordBot music playback from Home Assistant.

This ecosystem now has three repositories that work together:

- Home Assistant integration repo: [`AtticusG3/redbot-media-player-homeassistant`](https://github.com/AtticusG3/redbot-media-player-homeassistant)
- Red cog repo: [`AtticusG3/redbot-media-player-cog`](https://github.com/AtticusG3/redbot-media-player-cog)
- Home Assistant add-on repo: [`AtticusG3/redBot-hass`](https://github.com/AtticusG3/redBot-hass)

If you are using the Red add-on from [`AtticusG3/redBot-hass`](https://github.com/AtticusG3/redBot-hass), this guide is for you.

## What you can do

- Play songs by name from Home Assistant with immediate start (`redbot_media_player.bumpplay`)
- Save and start YouTube/Spotify playlists from a URL (`redbot_media_player.playlist_save_start`)
- Control pause, queue, next/previous, volume, summon/disconnect, and more

## Prerequisites

Before setup, confirm:

1. Home Assistant is running.
2. Red bot is installed via [`redBot-hass`](https://github.com/AtticusG3/redBot-hass).
3. In Discord, your bot token is configured and the bot is online.
4. Red Audio cog is loaded (`!load audio`).
5. Red is running with RPC enabled (`--rpc`).
   - In `redBot-hass`, this is normally enabled by default via `extra_args`.

## Step 1: Install the Home Assistant integration

Preferred: install through HACS from the `redbot-media-player-homeassistant` repository.

Manual fallback:

- Source: `custom_components/redbot_media_player`
- Destination: `<HA config>/custom_components/redbot_media_player`
- Restart Home Assistant.

## Step 2: Install the `ha_red_rpc` cog

If you are using the `redBot-hass` add-on, the cog is now bundled and seeded automatically by default.

Manual fallback (Samba/local path) if needed:

1. In Windows File Explorer, open:
   - `\\homeassistant\share\`
2. Create this folder structure if it does not already exist:
   - `\\homeassistant\share\redbot_cogs\ha_red_rpc`
3. Copy the contents of this repo folder:
   - `cogs/ha_red_rpc/`
   into:
   - `\\homeassistant\share\redbot_cogs\ha_red_rpc`

Now tell Red where to find custom cogs:

```text
!addpath /data/share/redbot_cogs
!reload
!load ha_red_rpc
```

Notes:

- Use `!` as shown (this repo's convention).
- The path above is the container-visible path that maps to `\\homeassistant\share\`.

## Step 3: Add the integration in Home Assistant UI

1. Go to **Settings > Devices & Services > Add Integration**.
2. Search for **RedBot Media Player**.
3. Enter:
   - `host`: usually `127.0.0.1` (same host) or your configured bridge/host target
   - `port`: `6133` (default)
   - `guild_id`: your Discord server ID
   - `channel_id`: a Discord text channel ID
   - `actor_user_id`: your user ID (or another account allowed to control Audio)

## Step 4: Verify it works

In Home Assistant **Developer Tools > Services**, call:

- `redbot_media_player.bumpplay` with `query: never gonna give you up`
- `redbot_media_player.queue` to verify queue data

If those work, your setup is complete.

## Step 5: Wire Home Assistant voice assistant to `bumpplay`

Use this if you want to say a command like "play daft punk on Discord" and have it start immediately with `bumpplay`.

### 5A) Create a voice target script

You can use the prebuilt script from `docs/home-assistant-quick-actions.yaml`:

- `script.red_play_song_from_voice`

It expects one field: `query`.

### 5B) Add a sentence-trigger automation

1. Go to **Settings > Automations & Scenes > Automations**.
2. Create a new automation.
3. Trigger type: **Sentence** (Assist).
4. Add example sentences:
   - `play {query} on discord`
   - `play {query} with red`
5. Action: call service `script.red_play_song_from_voice`.
6. Pass data:
   - `query: "{{ trigger.slots.query }}"`

Automation YAML example:

```yaml
alias: Red - Voice bumpplay
triggers:
  - trigger: conversation
    command:
      - "play {query} on discord"
      - "play {query} with red"
actions:
  - action: script.red_play_song_from_voice
    data:
      query: "{{ trigger.slots.query }}"
mode: single
```

### 5C) Test with Assist

Open Assist in Home Assistant and say:

- "play never gonna give you up on discord"

This should route to your script, then call `redbot_media_player.bumpplay`.

## Troubleshooting (quick)

- **Cannot connect to RPC**:
  - Ensure Red is running with `--rpc`
  - Confirm port `6133`
  - Confirm host value matches your install (loopback/bridge)
- **Service errors like permission/command failed**:
  - Check `actor_user_id` has permission in Discord/Red Audio
  - Make sure bot can read/send in the configured text channel
- **Cog not found**:
  - Re-check `\\homeassistant\share\redbot_cogs\ha_red_rpc`
  - Re-run `!addpath /data/share/redbot_cogs` and `!load ha_red_rpc`

## More detailed docs

- Integration details: `custom_components/redbot_media_player/README.md` (legacy mirror)
- Canonical integration repo: [`AtticusG3/redbot-media-player-homeassistant`](https://github.com/AtticusG3/redbot-media-player-homeassistant)
- Canonical cog repo: [`AtticusG3/redbot-media-player-cog`](https://github.com/AtticusG3/redbot-media-player-cog)
- User/admin music guides: `docs/README.md`
- Red add-on project: [`AtticusG3/redBot-hass`](https://github.com/AtticusG3/redBot-hass)
