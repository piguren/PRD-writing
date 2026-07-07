# Data Field Standard

Every data field defined in a PRD obeys these rules. `scripts/check-data-fields.py` enforces the mechanical ones; the judgment ones are on you.

## Mechanical rules (the script checks these)

1. **Naming:** `snake_case`. No camelCase, no spaces, no leading digits. Boolean fields start with `is_`, `has_`, or `can_`.
2. **Type is explicit and from the allowed set:**
   `string` · `text` · `integer` · `decimal` · `boolean` · `timestamp` · `date` · `enum` · `uuid` · `json` · `array<T>`
3. **Required is declared:** every field row states `yes` or `no` for Required. No blanks.
4. **enum fields list their values:** in Constraints, e.g. `one of: pending, active, closed`.
5. **Timestamps are UTC and named with `_at`:** `created_at`, `updated_at`, `deleted_at`.
6. **IDs:** primary identifier is `id` (uuid); foreign keys are `<entity>_id`.

## Judgment rules (you, not the script)

- **A field exists because a requirement needs it.** If you can't point to the REQ-id that needs a field, cut it.
- **No premature fields.** Don't add "might need later" columns — that's what schema migrations are for.
- **Names use glossary terms.** If the field represents a glossary concept (`../context/glossary.md`), the name must derive from the canonical term, not a synonym.
- **Money is `decimal` + an explicit currency field, never `float`.**
- **Avoid `json` blobs as a dumping ground.** If you reach for `json`, ask whether the structure deserves real fields.

## Example (good)

| Field name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| id | uuid | yes | Primary key | — |
| order_id | uuid | yes | FK to orders | — |
| status | enum | yes | Lifecycle state | one of: pending, paid, refunded |
| amount | decimal | yes | Charge amount | >= 0 |
| currency | string | yes | ISO 4217 | length 3 |
| is_test | boolean | no | Sandbox flag | default false |
| created_at | timestamp | yes | Creation time (UTC) | — |

## Deviating from this standard

Justify the deviation in the PRD itself (next to the field). No silent exceptions. If the same deviation recurs across PRDs, promote it to a general rule in `standards/lessons-learned.md`.
