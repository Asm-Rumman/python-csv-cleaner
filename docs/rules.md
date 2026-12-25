# Rules file reference

A rules file is a JSON object with three optional keys.

| Key | Type | Meaning |
|-----|------|---------|
| `columns` | object | Maps a column name to a cleaner. Columns not listed are only trimmed. |
| `dedupe_on` | list | Columns that together identify a duplicate. The first row wins; rows with an empty key are never treated as duplicates. |
| `required` | list | A row is dropped when any of these columns is empty after cleaning. |

## Cleaners

| Name | Example in | Example out |
|------|-----------|-------------|
| `text` | `"  a   b "` | `a b` |
| `name` | `aBU  sayed` | `Abu Sayed` |
| `phone` | `01712-345678` | `8801712345678` (default country code 880) |
| `email` | `ABU@Example.com` | `abu@example.com` (invalid becomes empty) |
| `date` | `05/03/2025` | `2025-03-05` (day first) |
| `number` | `Tk 1,250.50` | `1250.5` |

Markers such as `N/A`, `null`, `none` and `-` become empty in every column.
