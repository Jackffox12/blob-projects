---
name: project-autofile
description: File new Blob chats into sidebar projects (the session_projects table the Projects mods draw) by the rules in the project_rules table, and keep filed chats' titles current. Use when the "Auto-file chats into projects" automation fires, or when the user asks to apply project rules or re-file chats now.
---

# Auto-file chats into projects

The Projects mods draw folders in the sidebar from `session_projects` ({project, title, computer_id, session_id}). Rules live in `project_rules` ({match, project}): a chat whose title or folder contains `match` (any case) goes to `project`. A rule only files chats created after the rule was made; a blank `match` is a removed rule. A chat already in `session_projects` is never re-filed, even with a blank project (the user took it out by hand).

Run, from this skill's base directory, with no other work:

```bash
python3 "<this skill's base directory>/autofile.py" --skip "${BLOB_SESSION%.}"
```

- `--dry-run` prints what it would do and writes nothing.
- `--all` also files chats made before their rule (only when the user asks to apply a rule to older chats).

If the tables don't exist yet, run the projects-setup skill first.

On an automation fire, end your reply with a line that is exactly NO_REPLY unless the script errored; then say the error in one line.
