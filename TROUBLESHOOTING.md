# Notion ToDo Skill - Troubleshooting Checklist

Use this checklist if you encounter any issues with the skill.

## Initial Setup Checklist

### ✓ Notion Integration Created
- [ ] Went to https://www.notion.so/my-integrations
- [ ] Created integration named "Claude ToDo Manager"
- [ ] Enabled Read, Update, and Insert capabilities
- [ ] Copied the Integration Secret (starts with `secret_`)

### ✓ Main ToDos Page Created
- [ ] Created a page in Notion called "ToDos"
- [ ] Connected the "Claude ToDo Manager" integration to this page
  - Open page → ••• menu → "Connect to" → Select integration
- [ ] Copied the page ID from the URL

### ✓ Skill Configuration
- [ ] Installed the `notion-todos.skill` file in Claude
- [ ] Opened the config file and replaced placeholder values
- [ ] Added correct API key (starts with `secret_`)
- [ ] Added correct parent page ID (32-character hex string without hyphens)

## Common Issues

### Issue: "Error: Invalid API key"

**Check:**
- [ ] API key in config file starts with `secret_`
- [ ] No extra spaces or quotes around the API key
- [ ] API key is from the correct integration
- [ ] Integration hasn't been deleted or disabled in Notion

**Fix:**
1. Go to https://www.notion.so/my-integrations
2. Find your integration
3. Copy the Integration Secret again
4. Update the config file with the new key

---

### Issue: "Error: Parent page not found"

**Check:**
- [ ] Page ID in config is correct
- [ ] Page ID has no hyphens (should be: `abc123...` not `abc-123-...`)
- [ ] The integration is connected to the ToDos page
- [ ] The ToDos page hasn't been deleted or moved

**Fix:**
1. Open your ToDos page in Notion
2. Copy the URL
3. Extract the page ID (everything after the last dash)
4. Remove any hyphens from the ID
5. Update the config file

---

### Issue: Tasks not appearing in Notion

**Check:**
- [ ] Got a success message from Claude
- [ ] Refreshed the Notion page
- [ ] Looking at the correct project sub-page
- [ ] Integration has permissions to create child pages

**Fix:**
1. Open your main ToDos page in Notion
2. Click ••• menu → "Connections"
3. Ensure "Claude ToDo Manager" is listed
4. Try adding a simple test task again

---

### Issue: New project pages not being created

**Check:**
- [ ] Integration has permission to create pages
- [ ] Main ToDos page exists and is accessible
- [ ] Project name is valid (no special characters causing issues)

**Fix:**
1. Verify integration permissions in Notion
2. Ensure "Insert content" capability is enabled
3. Try creating a sub-page manually to test permissions

---

### Issue: Task hierarchy not preserved

**Check:**
- [ ] Tasks are properly indented when you tell Claude
- [ ] Using consistent indentation (2 or 4 spaces)
- [ ] Not mixing tabs and spaces

**Fix:**
Format tasks clearly:
```
- Main task
  - Sub-task 1
  - Sub-task 2
- Another main task
```

---

### Issue: Skill not triggering

**Check:**
- [ ] Using trigger phrases like "/addtodo" or "add to Notion"
- [ ] Skill is installed and enabled in Claude
- [ ] Not just mentioning Notion in passing

**Fix:**
Be explicit:
- "Add these tasks to my Notion todos under [project]"
- "/addtodo [project] [tasks]"

---

## Testing Your Setup

### Quick Test
Ask Claude:
```
Add this test task to Notion under Music Production:
- Test task 1
```

If it works, you're all set! If not, use the checklist above.

### Verify Configuration
Ask Claude:
```
Can you check if my Notion skill is configured correctly?
```

Claude can read the config and identify issues.

---

## Permission Issues

### Integration Not Showing Up
1. Make sure you created the integration in the correct workspace
2. Try creating a new integration if needed
3. Ensure you're logged into the right Notion account

### Can't Create Pages
1. Check that "Insert content" capability is enabled
2. Verify integration has access to parent page
3. Try manually creating a sub-page to test workspace permissions

---

## Getting Help

If none of the above works, ask Claude:

- "Show me my Notion skill configuration"
- "Help me troubleshoot my Notion skill"
- "Can you explain how the Notion skill works?"
- "Test my Notion connection"

Claude can help diagnose and fix configuration issues!

---

## Reset and Start Over

If all else fails:

1. **Delete the skill** from Claude
2. **Revoke the integration** in Notion (optional)
3. **Follow the setup guide again** from the beginning
4. Test with a simple task first

Sometimes a fresh start is the fastest solution!
