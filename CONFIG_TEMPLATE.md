# Config Template for Notion ToDo Skill

Copy this template and fill in your actual values.

## Basic Configuration (Required)

```json
{
  "api_key": "secret_YOUR_INTEGRATION_TOKEN_HERE",
  "parent_page_id": "YOUR_MAIN_TODOS_PAGE_ID_HERE"
}
```

### Where to Find These Values

**api_key**: 
- Go to: https://www.notion.so/my-integrations
- Find: "Claude ToDo Manager" integration
- Copy: The "Internal Integration Secret"
- Should start with: `secret_`

**parent_page_id**:
- Open: Your "ToDos" page in Notion
- Look at: The URL in your browser
- Format: `https://www.notion.so/ToDos-abc123def456...`
- Copy: Everything after the last dash (`abc123def456...`)
- Remove: Any hyphens from the ID

---

## Full Configuration (Optional)

If you want to add project aliases for easier triggering:

```json
{
  "api_key": "secret_YOUR_INTEGRATION_TOKEN_HERE",
  "parent_page_id": "YOUR_MAIN_TODOS_PAGE_ID_HERE",
  "aliases": {
    "music": "Music Production",
    "bangtan": "Bangtan Data Project",
    "bts": "Bangtan Data Project",
    "ml": "ML Level Up",
    "machine learning": "ML Level Up",
    "yt": "YouTube",
    "video": "YouTube"
  }
}
```

---

## Example (Filled In)

**DO NOT USE THESE VALUES - They are examples only!**

```json
{
  "api_key": "secret_Ab1Cd2Ef3Gh4Ij5Kl6Mn7Op8Qr9St0Uv1Wx2Yz3",
  "parent_page_id": "1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p"
}
```

With aliases:

```json
{
  "api_key": "secret_Ab1Cd2Ef3Gh4Ij5Kl6Mn7Op8Qr9St0Uv1Wx2Yz3",
  "parent_page_id": "1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p",
  "aliases": {
    "music": "Music Production",
    "bangtan": "Bangtan Data Project",
    "bts": "Bangtan Data Project",
    "ml": "ML Level Up",
    "machine learning": "ML Level Up",
    "yt": "YouTube",
    "video": "YouTube",
    "finance": "Personal Finance Tracker"
  }
}
```

---

## Validation Checklist

Before saving your config, check:

✓ API key starts with `secret_`
✓ API key has no spaces or quotes around it
✓ Page ID is alphanumeric (letters and numbers only)
✓ Page ID has no hyphens
✓ Page ID is approximately 32 characters long
✓ JSON syntax is valid (matching braces, proper commas)

---

## Testing Your Config

After setting up your config, test it by asking Claude:

```
Add a test task to Notion under Music Production:
- Test task 1
```

If it works, you're all set! If not, check the TROUBLESHOOTING.md file.

---

## Updating Your Config Later

To add new project aliases or update credentials:

1. Ask Claude: "Open my Notion skill config"
2. Edit the values
3. Save the file
4. Test with a simple task

That's it! No need to reinstall the skill.
