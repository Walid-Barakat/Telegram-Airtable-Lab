# LAB | Telegram screams, Sheets remembers (Airtable track)

Ironhack AI Consulting & Integration Bootcamp — Week 10 lab, using the suggested fast
path: **Telegram → Airtable**.

## What this is

A minimal n8n workflow: **Telegram Trigger → Set (normalize) → IF (guard) → Airtable
(create record)**, plus a Manual Trigger + sample payload branch for offline dry-run
testing without needing live Telegram traffic.

## Folder structure

```
telegram-airtable-lab/
├── README.md                       ← this file
├── lab_summary.md                  ← required reflective write-up (root, per submission rules)
├── workflow/
│   └── telegram-to-airtable.json   ← importable n8n workflow export
├── helper/
│   ├── validate_payload.py         ← standalone script: checks a sample Telegram JSON payload
│   │                                  has the fields the Set node expects
│   └── lab_notebook.ipynb          ← notebook version of the same checks, with notes
├── docs/
│   ├── setup_mac_m4.md             ← full beginner setup walkthrough (n8n + Airtable + Telegram, macOS)
│   └── airtable_base_schema.md     ← exact Airtable columns/types to create first, PAT setup
└── screenshots/                    ← put your two required screenshots here before submitting
    ├── workflow_connected.png      ← (you add) source → Set → destination, connected
    └── airtable_rows.png           ← (you add) 2+ successful rows in Airtable
```

## How to run it

1. Read `docs/setup_mac_m4.md` first if this is your first time with n8n or Airtable — it
   covers installing n8n, creating the Telegram bot, and creating the Airtable base and
   Personal Access Token, in order.
2. Create the Airtable base using `docs/airtable_base_schema.md` **before** importing the
   workflow — the Airtable node's field mapping depends on those columns already
   existing with the exact names/types.
3. In n8n: **Workflows → Import from File** → select `workflow/telegram-to-airtable.json`.
4. Reconnect credentials (Telegram API, Airtable Personal Access Token API) — these are
   stripped from the export for security and show as "REPLACE_WITH_YOUR_CREDENTIAL_ID"
   placeholders.
5. On the Airtable node, use the Base/Table dropdown pickers to select your real base and
   table once your credential is connected.
6. Dry-run first: run from **Manual Trigger (Dry Run)** → confirms the Set/IF/Airtable
   chain works using the built-in sample payload, with no live Telegram message needed.
7. Activate the workflow, message your bot for real, and confirm a live row appears in
   Airtable.
8. Run `helper/validate_payload.py` (or the notebook) any time you want to sanity-check a
   captured Telegram JSON payload against the field paths the Set node reads — useful if
   Telegram sends a shape you didn't expect (e.g. a message with no `username`).

## Mapping the lab's practice checklist to this repo

| Lab requirement | Where it's satisfied |
|---|---|
| Chose a source + destination pair, named the scenario, real-world setting | `lab_summary.md` |
| Built Trigger → Set → Destination | `workflow/telegram-to-airtable.json` |
| Mapped fields from source JSON to destination schema | Set node in the workflow; documented in `lab_summary.md` and `docs/airtable_base_schema.md` |
| Ran at least one successful execution with real or representative data | Manual Trigger (Dry Run) branch built into the workflow, plus the live Telegram path |

## Troubleshooting

**Destination shows empty fields** — Compare the Set node's output keys to your Airtable
column names character-for-character; watch for nested paths (`message.text` vs `text`).
Run `helper/validate_payload.py` against a real captured payload to check this
automatically.

**Authentication fails on one side** — Regenerate the token in the provider's UI
(BotFather for Telegram, airtable.com/create/tokens for Airtable); re-select the
credential in the node afterward.

**Telegram Trigger never fires** — Confirm the workflow is Active, the bot token matches,
and you aren't running the same bot on two active Telegram Trigger workflows at once
(Telegram only allows one active trigger per bot).

**Airtable returns permission or table errors** — Verify the PAT's scopes include
`data.records:write`, and that the PAT's **Access** list includes the specific base you
created.

**Different integration pair than Telegram/Airtable** — Read your trigger node's
execution payload first (pin it), then map fields after you see the real keys — generic
tutorials won't match every node's exact JSON shape.

## Notes on scope

This repo intentionally contains only this lab's materials, per the submission hygiene
rules (no unrelated projects/dumps).
