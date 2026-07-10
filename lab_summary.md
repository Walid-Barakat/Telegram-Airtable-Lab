# Lab Summary — Telegram → Airtable Client Requests Log

## Real-world justification

A small consulting practice or two-person team often gets client questions and requests
through an informal channel first — a Telegram chat, a support bot, a shared group —
before anything reaches a formal ticketing system. Whoever happens to be online has to
manually scroll back and copy anything important into a tracker, which means messages
sent overnight or during a busy day are easy to lose, and there's no shared record of what
came in or when.

This workflow removes that manual step. Any message sent to the team's Telegram bot is
automatically captured, normalized, and appended as a row in an Airtable base that
functions as a lightweight client-request tracker. Whoever owns follow-up (a team lead,
account manager, or a solo consultant juggling several clients) can check the Airtable
base each morning instead of re-reading chat history. This matches a real pattern for a
consulting practice fielding ad hoc client questions across time zones: it creates a
timestamped audit trail, prevents dropped requests, and adds visibility without changing
the client-facing channel at all.

**Who benefits:** whoever triages incoming client requests — a team lead, an ops person,
or a solo consultant covering multiple accounts.
**What it replaces:** manually re-reading a Telegram thread and copy-pasting anything
important into a spreadsheet or tracker.
**Why these two tools:** Telegram is already where informal client traffic happens;
Airtable is a lightweight, shareable database that a non-technical team member can also
open and triage directly, with no new destination tool to learn.

## Technical summary

**Integration pair:** Telegram Trigger → Set → Airtable (Create record).

The Telegram Trigger node listens for new `message` updates from the bot and emits a
nested JSON payload (`message.text`, `message.from.username`, `message.chat.id`, etc.).
A Set node flattens this into five destination-shaped fields — `Timestamp`, `Sender`,
`Chat`, `Message text`, and `Status` — using expressions such as
`{{ $json.message.from.username || $json.message.from.first_name }}` to fall back to a
first name when a Telegram account has no username set (common on personal accounts).
An IF node guards against empty message bodies (e.g. sticker-only or edited-message
update events) so only real text ever reaches Airtable. The Airtable node then creates a
new record per event, mapping the flattened Set fields onto matching Airtable columns of
matching type (single line text for Sender/Chat/Status, long text for Message text,
date/time for Timestamp).

**Hardest part:** n8n cached the Airtable table's schema (including the Status field's
select options) the first time the node loaded — before the "New" option had actually
been saved in Airtable. Every retry kept failing with "'Status' expects one of the
following values: []" even after fixing the value being sent, because n8n was validating
against a stale, empty options list rather than the real one. The fix was deleting and
recreating the Airtable node entirely so it pulled a fresh schema. A second, separate
issue then appeared: Airtable's Date field rejected the Timestamp value's timezone offset
format, solved by enabling the node's "Typecast" option so Airtable could coerce the type
itself. Both issues were only visible by reading the exact error text n8n and Airtable
returned rather than guessing from the mapping alone.

**Extension idea:** add a second downstream branch (fan-out) that posts a short
confirmation message back to the same Telegram chat once the Airtable record is created,
so the sender gets a "logged, we'll follow up" acknowledgement instead of silence.
