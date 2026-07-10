# Complete Beginner Setup — n8n + Telegram + Airtable on Mac M4 (macOS)

This assumes you have never used n8n or the Airtable API before. Follow in order.

Note on the API keys you mentioned (Codex / Anthropic): this lab's core, gradable
workflow does not use an LLM at all — Telegram → Set → Airtable is pure data plumbing.
You'd only need an Anthropic or OpenAI key for the optional "AI assist: summarize long
messages before storing" extension mentioned at the end of the lab, which is not required
to pass the evaluation criteria. I've noted where you'd plug a key in if you choose to do
that extension later.

---

## 1. Install n8n locally

Two good options on Apple Silicon (M4):

### Option A — Docker (recommended)

```bash
# Install Docker Desktop for Mac (Apple Silicon) if you don't have it:
# https://www.docker.com/products/docker-desktop/
# Then, from Terminal:

docker volume create n8n_data

docker run -it --rm \
  --name n8n \
  -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  docker.n8n.io/n8nio/n8n
```

Leave that terminal window running. Open **http://localhost:5678** in your browser —
create a local owner account (name/email/password, stored only locally). This is your
n8n editor.

To stop n8n: `Ctrl+C` in that terminal. To start it again later, re-run the same `docker
run` command — your workflows persist in the `n8n_data` volume.

### Option B — npm (if you'd rather not use Docker)

```bash
node -v          # check you have Node 18+
brew install node   # if you don't have Node
npx n8n
```

n8n prints a local URL (usually `http://localhost:5678`) — open it the same way.

---

## 2. Create your Telegram bot

1. Open Telegram (app or web) and search for **@BotFather**.
2. Send `/newbot`.
3. Choose a display name (e.g. "Client Requests Bot") and a unique username ending in
   `bot` (e.g. `walid_requests_bot`).
4. BotFather replies with an **HTTP API token** — looks like
   `123456789:AAExampleTokenStringHere`. Copy it. Treat this like a password — don't
   commit it to git or leave it visible in a screenshot.

---

## 3. Add Telegram credentials in n8n

1. In n8n, click your profile icon (bottom-left) → **Credentials** → **Add Credential** →
   search **Telegram API**.
2. Paste the bot token from BotFather into **Access Token**.
3. Save, name it `Telegram Bot (Lab)`.

---

## 4. Create the Airtable base

Follow `docs/airtable_base_schema.md` in this repo to create the base and table with the
exact columns needed, and to create a Personal Access Token scoped to that base.

---

## 5. Add Airtable credentials in n8n

1. In n8n: **Credentials → Add Credential** → search **Airtable Personal Access Token
   API**.
2. Paste the token you created in step 4.
3. Save, name it `Airtable (Lab)`.

---

## 6. Import the workflow

1. In n8n: top-right menu (**...**) → **Import from File**.
2. Select `workflow/telegram-to-airtable.json` from this repo.
3. The workflow appears with 7 nodes. Two credential fields show a warning icon
   ("REPLACE_WITH_YOUR_CREDENTIAL_ID") — click into the **Telegram Trigger** node and the
   **Airtable - Create Record** node and reselect your real credentials from steps 3 and
   5.
4. Click into **Airtable - Create Record** → use the Base and Table dropdown pickers to
   select your real base (`Client Requests Log`) and table (`Requests`) — this replaces
   the placeholder IDs automatically once your credential is connected.

---

## 7. Dry run without live Telegram traffic

1. Click the **Manual Trigger (Dry Run)** node → **Execute workflow**.
2. This feeds a built-in sample Telegram-shaped JSON payload through **Set → IF →
   Airtable**, so you can confirm the whole chain works without waiting on a real
   message.
3. Check Airtable — you should see one new row appear with the sample data.
4. If a node fails, click it — n8n shows the exact error and the JSON it had at that
   point. Common fixes are listed in the Troubleshooting section of `README.md`.

---

## 8. Go live

1. Delete the test row from Airtable if you want a clean start (optional).
2. Activate the workflow (toggle top-right of the canvas, "Active").
3. Open Telegram, message your bot directly (search its username, hit Start, send text).
4. Check Airtable again — a second row should appear with your real message.
5. You now have **2+ rows**, satisfying the submission requirement of two or more
   successful records.

---

## 9. Take your submission screenshots

- Screenshot 1: n8n canvas showing **Telegram Trigger → Set → IF → Airtable** connected
  (drag to fit the whole workflow in frame). Save as
  `screenshots/workflow_connected.png`.
- Screenshot 2: Airtable base showing 2+ rows. Save as `screenshots/airtable_rows.png`.
- Make sure no token/API key is visible in either screenshot before saving.

---

## 10. Push to GitHub

```bash
cd telegram-airtable-lab
git init
git add .
git commit -m "Telegram to Airtable lab: workflow, docs, helper scripts"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

Submit the repository URL in the lab's submission field.
