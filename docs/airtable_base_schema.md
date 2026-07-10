# Airtable Base Schema — create this BEFORE importing the workflow

Create a new Airtable base (suggested name: **Client Requests Log**) with a single table
(rename the default `Table 1` to `Requests`) containing exactly these fields. Names and
types must match exactly — Airtable's API will reject or silently drop a value sent to a
field name that doesn't match character-for-character (including case and spaces).

| Field name     | Field type     | Notes                                          |
|----------------|----------------|--------------------------------------------------|
| Timestamp      | Date (include time) | When n8n received the event                |
| Sender         | Single line text | Telegram username or first name              |
| Chat           | Single line text | Chat id, plus chat title if it's a group      |
| Message text   | Long text      | Full message body                                 |
| Status         | Single select  | Add one option: `New` (add `In progress`, `Done` later if you want) |

## Steps in Airtable

1. Go to **airtable.com** → **+ Create a base** → **Start from scratch**. Name it
   `Client Requests Log`.
2. Rename the default table (bottom-left, `Table 1`) to `Requests`.
3. Airtable gives you a default `Name` field — you can leave it as the primary field, or
   rename it; it isn't used by this workflow directly.
4. Add each field above using the **+** button at the right end of the column headers,
   picking the matching field type.
5. For `Status` (Single select), add one option named exactly `New`.
6. Delete any default sample rows so your base starts empty.

## Finding your Base ID and Table ID (needed for the workflow)

1. Open your base, then open the **Requests** table.
2. Go to **airtable.com/api**, or click **Help → API documentation** from within the base.
3. The Base ID is shown at the top of that page and looks like `appXXXXXXXXXXXXXX`.
4. The Table ID (or table name — n8n accepts either) is listed under the table's section
   on the same page, or you can just use the table name `Requests` directly in n8n's
   table picker instead of hunting for the ID.
5. Paste the Base ID into `base.value` and the table ID/name into `table.value` on the
   Airtable node in n8n — or simpler: in n8n's UI, use the dropdown pickers on the
   Airtable node, which list your bases and tables by name once your credential is
   connected, so you often don't need to copy IDs manually at all.

## Creating your Airtable API credential (Personal Access Token)

Airtable retired the old API key in favor of Personal Access Tokens (PATs):

1. Go to **airtable.com/create/tokens**.
2. Click **Create new token**.
3. Name it (e.g. "n8n Lab Token").
4. Under **Scopes**, add: `data.records:read` and `data.records:write`.
5. Under **Access**, add the specific base you created (`Client Requests Log`) — don't
   grant access to all your bases.
6. Click **Create token** and copy it immediately — Airtable only shows it once.
7. In n8n: **Credentials → Add Credential → Airtable Personal Access Token API**, paste
   the token, save.
