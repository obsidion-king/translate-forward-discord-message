# Discord Russian → English Forwarder

Automatically forwards and translates messages from a Russian Discord channel into your own server using Google Translate.

---

## Files
- `main.py` — the bot script
- `requirements.txt` — Python dependencies
- `Procfile` — tells Railway how to start the script

---

## Setup Guide

### 1. Get Your Discord Token
1. Open Discord in your **browser** (discord.com)
2. Press `F12` to open DevTools → go to the **Console** tab
3. Paste this and hit Enter:
   ```
   webpackChunkdiscord_app.push([[Math.random()],{},e=>{m=[];for(let c in e.c)m.push(e.c[c])}]);m.filter(m=>m?.exports?.default?.getToken!==void 0).map(m=>m.exports.default.getToken())
   ```
4. Copy the token that appears (a long string of letters/numbers)
⚠️ Never share this token with anyone.

### 2. Get the Source Channel ID
1. In Discord, go to **Settings → Advanced → Enable Developer Mode**
2. Go to the Russian job server
3. Right-click the channel → **Copy Channel ID**

### 3. Create a Webhook in Your Server
1. Go to your server → the channel you want updates posted in
2. **Edit Channel → Integrations → Webhooks → New Webhook**
3. Copy the **Webhook URL**

### 4. Deploy to Railway
1. Go to [railway.app](https://railway.app) and sign up (free)
2. Click **New Project → Deploy from GitHub repo**
   - Push these 3 files to a GitHub repo first, then connect it
   - Or use **New Project → Empty Project** and upload files via Railway CLI
3. Go to your project → **Variables** tab and add:
   | Variable | Value |
   |---|---|
   | `DISCORD_TOKEN` | Your Discord token from Step 1 |
   | `SOURCE_CHANNEL_ID` | Channel ID from Step 2 |
   | `WEBHOOK_URL` | Webhook URL from Step 3 |
4. Railway will auto-detect the `Procfile` and start the script

---

## How It Works

Every time a message is posted in the Russian channel, the script:
1. Catches it in real-time
2. Translates it from Russian → English via Google Translate (free)
3. Posts both the original and translation as a clean embed in your server

---

## Notes
- Works 24/7 on Railway's free tier
- No character limits (Google Translate free tier is generous)
- Image-only messages are skipped (no text to translate)
- If translation fails, the original Russian text is forwarded as a fallback
