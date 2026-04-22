# Server admin: Red, Audio, Spotify, YouTube

This guide is for the person hosting the bot. It focuses on a typical setup: **Red** with the core **Audio** cog (Lavalink), **Spotify links** (resolved via YouTube), and **YouTube** playback.

Replace `!` with your configured prefix everywhere below.

---

## 1. What you are installing

- **Red-Discordbot**: Python bot framework; features are **cogs** (modules).
- **Audio cog**: Music in voice channels. It uses **Lavalink** (Java) as the audio engine. By default Red **manages** Lavalink for you (downloads `Lavalink.jar`, starts it with the bot).
- **Spotify**: Red does **not** stream from Spotify directly (that would violate Spotify's terms). The Audio cog takes Spotify track or playlist links, **looks up** tracks, and plays matching audio from **YouTube** (and caches metadata). For that resolution to work reliably, you configure **Spotify** and **YouTube Data API** keys on the bot (see section 5).
- **YouTube**: URLs and searches work through Lavalink; a **YouTube API key** improves Spotify resolution and quota behavior (see official Audio docs).

Official deep dive: [Audio cog guide](https://docs.discord.red/en/stable/cog_guides/audio.html).

---

## 2. Host requirements

- **Python**: Version supported by your Red install (see [install docs](https://docs.discord.red/en/stable/install_guides/index.html)).
- **Java**: **17 or 21** (Temurin/OpenJDK) for Lavalink. If the bot says Java is missing or wrong, install JDK 17 or 21 from [Adoptium](https://adoptium.net/temurin/releases/), or point Red at the correct binary with `!llset java` (path to `java` / `java.exe`).
- **Network**: Outbound HTTPS; voice uses UDP. If something else uses port **2333**, Lavalink may fail (see Audio FAQ in the official guide).
- **Discord application**: Bot token, **Message Content Intent** if you use prefixed text commands, and **Privileged Gateway Intents** as required by your cogs (often **Server Members** for moderation-type cogs).

---

## 3. Install Red and create an instance

Follow the current official guide for your OS: [Getting started](https://start.discord.red/) or [Install guides](https://docs.discord.red/en/stable/install_guides/index.html).

Typical shape:

1. Create a virtual environment and install `Red-DiscordBot`.
2. Run `redbot-setup` and create a **data directory** and **instance name**.
3. Start the instance: `redbot <instance_name>` (or your OS service wrapper).
4. Invite the bot with the right **OAuth2 scopes** (applications.commands if you use slash commands; `bot` with permissions your cogs need).

Set your prefix in Discord (if you have not already), for example:

```text
!set prefix !
```

---

## 4. Load Audio and confirm Lavalink

```text
!load audio
```

First load pulls a compatible **Lavalink.jar** and starts it (managed mode). If the console asks for Java, fix Java first (section 2).

Useful owner commands:

- `!datapath` — find instance paths (Lavalink lives under `cogs/Audio` in that tree).
- `!llset` — Lavalink-related options (for example custom Java path).

Guild tuning (run as admin/mod per your permission setup):

- `!audioset` — server-level audio settings (volume cap, disconnect behavior, etc.).

---

## 5. Spotify and YouTube API keys (bot owner)

Spotify playback from links uses **metadata** from Spotify plus **YouTube** for the actual audio. Configure keys with the **interactive** flows:

```text
!audioset spotifyapi
!audioset youtubeapi
```

**Spotify**

1. Open [Spotify Developer Dashboard](https://developer.spotify.com/dashboard), create an app.
2. Note **Client ID** and **Client Secret** (and set redirect URIs only if the cog docs require it; Audio uses API credentials for lookup, not user login).
3. Paste values when `!audioset spotifyapi` prompts you.

**YouTube Data API**

1. In [Google Cloud Console](https://console.cloud.google.com/), create a project, enable **YouTube Data API v3**, create an **API key**, restrict it sensibly (HTTP referrer or IP for production).
2. Provide the key via `!audioset youtubeapi`.

**Quota reality (short version)**

- YouTube Data API has a **daily quota**. Audio **caches** Spotify lookups so repeat plays use less quota over time.
- Large Spotify playlists may take multiple days to fully "warm" the cache; see the [Spotify section](https://docs.discord.red/en/stable/cog_guides/audio.html#spotify-playback-and-api-keys) of the official Audio guide.

---

## 6. Quick verification checklist

1. Bot online; prefix works: `!ping` or `!versioninfo` (if loaded).
2. `!load audio` — no Java/Lavalink errors.
3. In a server voice channel: `!play test` or a short YouTube URL — audio plays.
4. After API setup: a **Spotify track or playlist URL** with `!play <url>` — queue fills (may be slow the first time).

---

## 7. Where to get help

- [Red support Discord](https://discord.gg/red) — #support for Audio/Lavalink.
- Official command reference: [Audio cog guide](https://docs.discord.red/en/stable/cog_guides/audio.html).

---

## 8. Optional: update and backup

- **Update Red**: follow [docs](https://docs.discord.red/en/stable/update_red.html) (`pip install -U Red-DiscordBot` in the venv, then restart). Audio often ships a newer Lavalink jar on update.
- **Backup**: copy the **data path** from `!datapath` (configs, playlists, databases).
