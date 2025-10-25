# Notion ToDo Skill - Setup Guide

Your custom Notion ToDo skill is ready! Follow these steps to get it set up.

## What This Skill Does

✨ **Automatically adds tasks from our conversations to your Notion workspace**
- Creates organized todo lists with proper hierarchy
- Automatically creates project sub-pages if they don't exist
- Smart categorization based on project names
- Preserves nested sub-tasks with proper indentation
- One-command workflow perfect for ADHD task management

## Installation Steps

### 1. Install the Skill

1. Download the skill file: `notion-todos.skill`
2. In Claude, click your profile icon → Skills
3. Click "Install Skill" and select the downloaded file
4. The skill will appear in your Skills list

### 2. Set Up Notion Integration

#### Create the Integration
1. Go to https://www.notion.so/my-integrations
2. Click **"+ New integration"**
3. Name it: **"Claude ToDo Manager"**
4. Select your workspace
5. Enable these capabilities:
   - ✅ Read content
   - ✅ Update content
   - ✅ Insert content
6. Click **"Submit"**
7. **COPY the Integration Secret** (starts with `secret_...`) - you'll need this!

#### Create Your Main ToDos Page
1. In Notion, create a new page called **"ToDos"**
2. This will be your master todo list page
3. Leave it empty for now - project sub-pages will be created automatically

#### Connect the Integration
1. Open your **"ToDos"** page
2. Click the **"•••"** menu (top right)
3. Scroll to **"Connect to"** or **"Add connections"**
4. Select **"Claude ToDo Manager"**

#### Get the Page ID
1. With your "ToDos" page open, look at the URL:
   ```
   https://www.notion.so/ToDos-abc123def456789...
   ```
2. Copy the ID after the last dash: `abc123def456789...`
3. Remove any hyphens from the ID if present

### 3. Configure the Skill

Once the skill is installed, you need to add your credentials:

1. In Claude, say: **"Open my Notion ToDo skill config"**
2. I'll open the config file for you
3. Replace these two values:
   ```json
   {
     "api_key": "secret_YOUR_ACTUAL_TOKEN_HERE",
     "parent_page_id": "YOUR_ACTUAL_PAGE_ID_HERE"
   }
   ```
4. Save the file

**Example config:**
```json
{
  "api_key": "secret_AbCd1234EfGh5678IjKl9012MnOp3456",
  "parent_page_id": "1234567890abcdef1234567890abcdef"
}
```

### 4. Test It Out!

Try it with a simple test:

**You**: "Add these music production tasks to Notion:
- Record vocals
- Mix the track
- Export final version"

**Me**: "I'll add these 3 tasks to your Music Production page in Notion. Correct?"

**You**: "yes"

**Me**: ✅ Creates the tasks in Notion!

## How to Use

### Basic Usage

Just tell me what tasks you want to add and mention the project:

- **"Add these to my Music Production todos in Notion: [tasks]"**
- **"Create Notion todos for my ML project: [tasks]"**
- **"/addtodo bangtan [tasks]"**

### Default Projects

The skill recognizes these projects by default:
- Music Production
- Bangtan Data Project
- ML Level Up
- YouTube

You can also create new projects on-the-fly! Just mention a new project name and the skill will create a sub-page for it automatically.

### Task Hierarchy

I'll preserve your task structure with sub-tasks:

**You say:**
```
- Master the track
  - EQ vocals
  - Compress drums
  - Add reverb
- Upload to SoundCloud
```

**In Notion, you get:**
- ☐ Master the track
  - ☐ EQ vocals
  - ☐ Compress drums
  - ☐ Add reverb
- ☐ Upload to SoundCloud

## Workflow

1. **We discuss tasks** in our conversation
2. **You trigger the skill** with phrases like "add to Notion" or "/addtodo"
3. **I confirm** which project and what tasks
4. **You say "yes"**
5. **Tasks appear in Notion** automatically organized!

## Tips

✅ **Use natural language** - I'll figure out which project you mean
✅ **Shortcuts work** - "ML" → "ML Level Up", "music" → "Music Production"  
✅ **New projects auto-create** - No setup needed for new categories
✅ **Nested tasks preserved** - Indentation = sub-tasks in Notion
✅ **One confirmation** - I'll always confirm before creating

## Troubleshooting

### "Error: Invalid API key"
- Double-check your API key in the config file
- Make sure you copied the complete token (starts with `secret_`)

### "Error: Parent page not found"
- Verify the page ID in your config
- Make sure there are no hyphens in the ID
- Ensure the integration is connected to your ToDos page

### Tasks not appearing
- Check that the integration has permission to the ToDos page
- Try reconnecting the integration to the page
- Verify the page ID is correct

### Need to add a new project alias?
- Edit the config file and add to the `aliases` section
- Example: `"bts": "Bangtan Data Project"`

## Security Note

Your API key stays on your local machine in the skill's config file. It's never shared with anyone else.

## Questions?

Just ask me! Say things like:
- "How do I update my Notion config?"
- "Show me the config file"
- "Can you add a new project category?"
- "Test my Notion connection"

---

**Ready to start?** Let's add your credentials to the config and test it out! 🚀
