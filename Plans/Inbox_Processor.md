# Inbox Processor

## Purpose
Agent skill for processing incoming files in the `/Inbox` folder and preparing them for review.

## Workflow

### 1. Scan Inbox
- List all files in `/Inbox`
- Identify files that need processing

### 2. Process Each File
For each file found in `/Inbox`:

a. **Read the file content** - Understand what the file contains

b. **Create a summary** - Add a short summary at the top of the file:
   - What the file is about
   - Key points or action items (if any)
   - Date processed

c. **Move to Needs_Action** - Relocate the file from `/Inbox` to `/Needs_Action`

## Rules

- **Do not delete anything** - Preserve all original content
- **Do not act on the content** - Only summarize, do not execute tasks or make changes beyond adding the summary header
- **Just prepare it for review** - The goal is to make files ready for human review

## Summary Format

Add this template at the top of each processed file:

```markdown
---
processed_date: YYYY-MM-DD
summary: <brief 1-2 sentence description>
status: pending_review
---

```

## Approval Tier
Bronze - Read/write files only. No external actions.
