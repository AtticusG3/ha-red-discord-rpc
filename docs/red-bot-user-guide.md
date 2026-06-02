# User guide: music, playlists, Spotify, YouTube

For people using our Discord server with the Red bot's **Audio** cog. Replace `!` with the bot's real prefix (ask the admin if unsure).

**Important:** Use these commands **in a server text channel**, not in DMs — Audio does not work in direct messages.

---

## Before you play music

1. **Join a voice channel** (the one where the bot should play).
2. In **text**, run commands in a channel where the bot can read messages (and where you are allowed to use commands).

The bot joins **your** current voice channel when you use playback commands, unless your server uses different rules.

---

## Basic playback

| Command | What it does |
| ------- | ------------ |
| `!play` | Play a **song**, **search words**, or a **link** (YouTube, Spotify, SoundCloud, etc., depending on setup). Example: `!play lo-fi beats` or paste a URL. |
| `!search` | Search **YouTube** interactively (follow the bot's reactions/menus). |
| `!stop` | Stop and clear the queue. |
| `!pause` | Pause / resume toggle. |
| `!skip` | Skip to the next track. |
| `!prev` | Go back to the previous track. |
| `!queue` | Show the queue and repeat/shuffle state. |
| `!now` | What is playing now. |
| `!volume` | Set volume (server may cap max volume). |

Tip: `!help play` lists options and examples for your bot version.

---

## Spotify: how it behaves here

The bot **does not play Spotify's own audio stream**. It takes **Spotify links**, figures out which songs they are, and plays **matching audio from YouTube** (that is how Red's Audio cog stays within service rules).

- **Single track or album/playlist URL**: usually use **`!play <paste the Spotify link>`**.
- First time through a **long** playlist, the bot may add tracks in chunks; be patient.

If Spotify links never work, the server may still be configuring API keys — ask an admin.

---

## YouTube

- Paste a **video** or **playlist** URL with `!play <url>`.
- Or search: `!play some song name`.

---

## Saved playlists (Red playlists)

These are **playlists stored on the bot** with a name you choose. They are **not** the same as pasting a YouTube or Spotify URL once — they are for **reusing** a list you like often.

### Save an online playlist into the bot

Give it a **one-word name** you will remember:

```text
!playlist save SummerHits https://open.spotify.com/playlist/...
```

You can also use YouTube playlist URLs the same way.

Scopes (who can see the playlist):

- Default: **this server only** (guild).
- Your own lists across servers: add `--scope User` (if your bot allows it).
- Server-wide "everyone" lists: sometimes `--scope Global` (owner-controlled on many bots).

Ask an admin if a scope you want is blocked.

### List and play saved playlists

```text
!playlist list
!playlist start SummerHits
```

### Build or edit a playlist by hand

```text
!playlist create MyMix
!playlist append MyMix https://www.youtube.com/watch?v=...
!playlist append MyMix https://open.spotify.com/track/...
!playlist start MyMix
```

Other useful commands: `playlist info`, `playlist remove`, `playlist delete` — use `!help playlist` for the full list.

### Save what is playing right now

If you like the current queue:

```text
!playlist queue MyQueueName
```

---

## Queue tips

| Command | What it does |
| ------- | ------------ |
| `!shuffle` | Toggle shuffle mode. |
| `!queue shuffle` | Shuffle the current queue order once. |
| `!repeat` | Toggle repeat behavior (what repeats depends on settings). |
| `!remove` | Remove a track by **position** in the queue, e.g. `!remove 3`. |

---

## Home Assistant quick actions

If your server admin connected Home Assistant to this Red bot, you can trigger the same music actions without typing Discord commands.

### Play by song name (typed or voice)

- Type a song name into a Home Assistant text input and run an automation/script that calls `redbot_media_player.bumpplay` with `query: "{{ states('input_text.red_song_query') }}"`.
- For voice, create an Assist sentence or intent script that captures free text and passes it to `redbot_media_player.bumpplay` as `query`.
- This maps to Red `!bumpplay <text>` behavior so the track starts immediately instead of only appending to queue.

### Save and start a playlist from URL

- Paste a YouTube or Spotify playlist URL in Home Assistant and call `redbot_media_player.playlist_save_start` with `playlist_url`.
- The integration saves in guild scope (server playlists) and starts the new saved playlist immediately.
- If the playlist name already exists in guild scope, it auto-saves as `Name (2)`, `Name (3)`, and so on.

Example service call payload:

```yaml
service: redbot_media_player.playlist_save_start
data:
  playlist_url: https://open.spotify.com/playlist/xxxxxxxxxxxxxxxxxxxxxx
```

Full copy-paste helper + script examples are in `docs/home-assistant-quick-actions.yaml`.

---

## If something goes wrong

- **Bot does not join voice**: you must be in a voice channel; check permissions (bot needs **Connect** and **Speak**).
- **Nothing plays from Spotify**: admin may need to finish Spotify/YouTube API setup.
- **"Video unavailable" or search fails**: often temporary YouTube/Lavalink issues; try another link or ask an admin to update the bot.
- **Wrong channel for "now playing" messages**: admins can tune that with `audioset` options.

---

## One-page cheat sheet

```text
!play <search or URL>
!queue
!skip
!stop

!playlist save MyName <Spotify or YouTube playlist URL>
!playlist list
!playlist start MyName
```

For every command: `!help <command>` on the server.

---
