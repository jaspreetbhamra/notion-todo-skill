# Notion Configuration

This file contains your Notion API credentials and project mappings.

## Required Configuration

### API Credentials

Replace the placeholders below with your actual Notion integration details:

```json
{
  "api_key": "secret_REPLACE_WITH_YOUR_NOTION_INTEGRATION_TOKEN",
  "parent_page_id": "REPLACE_WITH_YOUR_MAIN_TODOS_PAGE_ID"
}
```

### How to Get These Values

**API Key (`api_key`)**:
1. Go to https://www.notion.so/my-integrations
2. Find your "Claude ToDo Manager" integration
3. Copy the "Internal Integration Secret" (starts with `secret_`)

**Parent Page ID (`parent_page_id`)**:
1. Open your main "ToDos" page in Notion
2. Look at the URL: `https://www.notion.so/ToDos-abc123def456...`
3. Copy the ID after the last dash: `abc123def456...`
4. Remove any hyphens from the ID

## Project Aliases

Define aliases for your projects to make triggering easier. Claude will use fuzzy matching, but you can define explicit mappings here if needed.

### Default Projects

The skill recognizes these project names by default:
- Music Production
- Bangtan Data Project
- ML Level Up
- YouTube

### Adding Custom Aliases (Optional)

If you want specific keywords to map to project names, add them here:

```json
{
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

## Notes

- The skill automatically creates project sub-pages if they don't exist
- Project names are case-insensitive for matching
- You can add new projects on-the-fly without updating this file
- Keep your API key secure - it has access to your Notion workspace
