# Task Planner

## Purpose
Agent skill for converting items in `/Needs_Action` into structured plans with actionable checkboxes.

## Workflow

### 1. Scan Needs_Action
- List all files in `/Needs_Action`
- Identify items that need planning

### 2. Process Each Item
For each file found in `/Needs_Action`:

a. **Read the file content** - Understand the task or request

b. **Create a plan** - Generate a `Plan.md` file in `/Plans` with:
   - Clear objective
   - Breakdown of steps as checkboxes
   - Any dependencies or prerequisites
   - Estimated effort (if discernible)

c. **Link back to source** - Reference the original `/Needs_Action` file

### 3. Plan Structure

Each plan file should follow this format:

```markdown
# Plan: <Task Name>

**Source:** [[../Needs_Action/<filename>]]
**Created:** YYYY-MM-DD
**Status:** pending

## Objective
<Clear statement of what needs to be accomplished>

## Tasks

- [ ] Step 1: <first action>
- [ ] Step 2: <second action>
- [ ] Step 3: <third action>
- [ ] Review and verify

## Notes
<Any relevant context or considerations>

## Approval Required
- [ ] Plan reviewed and approved
```

## Rules

- **Do not execute the plan** - Only create the plan document
- **Use checkboxes** - All actionable items must be `- [ ]` format
- **One plan per task** - Each `/Needs_Action` item gets its own `Plan.md`
- **Preserve original files** - Do not modify or delete `/Needs_Action` files

## Approval Tier
Bronze - Read/write files only. No external actions.
