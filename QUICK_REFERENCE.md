# Notion ToDo Skill - Quick Reference

## Installation
1. Download `notion-todos.skill`
2. Claude → Profile → Skills → Install Skill
3. Select the downloaded file

## Initial Setup (One Time Only)

### Get Your Credentials
1. **API Key**: https://www.notion.so/my-integrations → Your integration → Copy "Internal Integration Secret"
2. **Page ID**: Open your "ToDos" page → Copy ID from URL (after last dash)

### Configure the Skill
Say to Claude: **"Open my Notion ToDo skill config"**

Replace these values:
```json
{
  "api_key": "secret_YOUR_TOKEN_HERE",
  "parent_page_id": "YOUR_PAGE_ID_HERE"
}
```

### Connect Integration to Notion
1. Open your "ToDos" page in Notion
2. Click ••• menu → "Connect to" → Select "Claude ToDo Manager"

## Usage

### Trigger Phrases
- `/addtodo music [tasks]`
- "Add these to my Notion todos under [project]: [tasks]"
- "Create Notion tasks for [project]: [tasks]"

### Default Projects
- Music Production
- Bangtan Data Project
- ML Level Up
- YouTube

*(New projects auto-create!)*

### Example
**You**: "Add to Notion under music production:
- Record vocals
  - Set up mic
  - Warm up voice
- Mix the track"

**Claude**: "I'll add these 2 tasks to your Music Production page. Correct?"

**You**: "yes"

**Claude**: "✅ Added to your Music Production page in Notion!"

## Common Commands
- "Show my Notion config" - View current configuration
- "Add [project] alias" - Create shortcut for project name
- "Test Notion connection" - Verify setup is working

## Troubleshooting
| Issue | Solution |
|-------|----------|
| Invalid API key | Check config file for correct token |
| Page not found | Verify page ID and integration connection |
| Tasks not appearing | Ensure integration has page permissions |

## Support
Just ask Claude! Examples:
- "How do I update my Notion credentials?"
- "Can you help me troubleshoot Notion?"
- "Show me an example of adding tasks"
