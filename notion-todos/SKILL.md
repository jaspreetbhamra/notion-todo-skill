---
name: notion-todos
description: Automatically manage todo lists in Notion with smart project categorization and sub-page creation. Use when the user wants to add tasks from our conversation to their Notion workspace, particularly when they mention phrases like "add to Notion", "create todos", "/addtodo", or reference their Notion todo system. Supports automatic project page creation and hierarchical task structures for ADHD-friendly task management.
---

# Notion ToDo Manager

Automatically create and manage todo lists in Notion with smart categorization and automatic sub-page creation.

## Configuration

**FIRST TIME SETUP**: Before using this skill, the user must configure their Notion credentials. Check if `references/config.md` contains valid API credentials. If the config shows placeholder values (starting with `REPLACE_`), inform the user they need to add their Notion API key and parent page ID first. Provide clear instructions from the config file.

## When to Use This Skill

Trigger this skill when the user:
- Asks to add tasks/todos to Notion
- Says phrases like "/addtodo", "add these to my Notion", "create Notion todos"
- References managing their Notion todo list
- Wants to organize tasks by project (music, ML, Bangtan data, YouTube, etc.)

## Workflow

### 1. Read Configuration

Always start by reading the config file to get credentials:

```bash
view /home/claude/notion-todos/references/config.md
```

Extract the `api_key` and `parent_page_id` from the configuration. If they're placeholder values, stop and ask the user to configure the skill first.

### 2. Extract Tasks from Conversation

Parse the recent conversation to identify:
- Main tasks (top-level todos)
- Sub-tasks (nested items with indentation)
- Task hierarchy and structure

Convert tasks to JSON format:
```json
[
  {
    "text": "Master the track",
    "checked": false,
    "children": [
      {"text": "EQ the vocals", "checked": false},
      {"text": "Add compression to drums", "checked": false}
    ]
  },
  {
    "text": "Export final mix",
    "checked": false
  }
]
```

### 3. Identify Project Category

Determine which project the tasks belong to based on:
- User's explicit mention (e.g., "for music production")
- Context from the conversation
- Project aliases in config (if defined)

**Default project names**:
- Music Production
- Bangtan Data Project
- ML Level Up
- YouTube

Use fuzzy matching - "music" → "Music Production", "ML" → "ML Level Up", etc.

### 4. Confirm with User

ALWAYS confirm before creating todos:

```
I'll add these [N] task(s) to your [Project Name] page in Notion:

[List the main tasks here]

Is this correct?
```

Wait for user confirmation before proceeding.

### 5. Execute the Script

Once confirmed, run the notion_manager.py script:

```bash
python3 scripts/notion_manager.py \
  "<api_key>" \
  "<parent_page_id>" \
  "<project_name>" \
  '<todos_json>'
```

**Important**: The todos_json parameter must be a properly escaped JSON string.

### 6. Handle Results

The script will:
- Automatically find or create the project sub-page
- Add all todos with proper hierarchy
- Report success or failure

**If the page was created**: Inform the user that a new project page was created.

**If successful**: Confirm the tasks were added and optionally provide a link to the page.

**If failed**: Report the error and suggest troubleshooting (check API key, page permissions, etc.).

## Example Usage

**User**: "I need to add these music production tasks to Notion:
- Master the track
  - EQ vocals
  - Compress drums
- Upload to SoundCloud"

**Claude**:
1. Reads config to get credentials
2. Parses the 2 main tasks with 1 having 2 sub-tasks
3. Identifies project as "Music Production"
4. Confirms: "I'll add these 2 tasks to your Music Production page in Notion. Correct?"
5. User confirms: "yes"
6. Runs the script with the tasks
7. Reports: "✅ Added to your Music Production page in Notion!"

## Trigger Phrases

Common phrases that should trigger this skill:
- "/addtodo [project]"
- "add these to my Notion todos"
- "create Notion tasks for [project]"
- "add to my [project] todo list"
- "put this in Notion under [project]"

## ADHD-Friendly Features

The skill is designed to minimize friction:
- ✅ Single command to add tasks
- ✅ Automatic project organization
- ✅ Automatic page creation (no setup required)
- ✅ Preserves task hierarchy and structure
- ✅ Confirmation step to prevent mistakes
- ✅ No need to switch contexts or manually copy tasks

## Troubleshooting

**"Error: Invalid API key"**: User needs to update the API key in `references/config.md`

**"Error: Parent page not found"**: User needs to verify the parent_page_id and ensure the integration has access to the page

**Page permissions**: Remind user that the integration must be connected to both the parent "ToDos" page AND can create child pages

## Resources

- `scripts/notion_manager.py` - Python script that handles all Notion API interactions
- `references/config.md` - Configuration file for API credentials and project aliases

## Notes

- The skill automatically creates project sub-pages if they don't exist
- Task hierarchy (nested todos) is preserved
- All tasks are created as Notion "to_do" blocks with checkboxes
- The script uses Notion API v2022-06-28
