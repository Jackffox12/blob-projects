---
name: projects-setup
description: Set up the Projects plugin after installing it - make its two tables and turn on auto-filing of new chats. Use when the user says "set up Projects", just installed the projects plugin, or the Projects folder button fails because its tables are missing.
---

# Set up Projects

1. Make the tables, skipping any that `listTables` already has:
   - `defineTable {"table": {"name": "session_projects", "title": "Session projects", "fields": [{"name": "project", "type": "text"}, {"name": "title", "type": "text"}, {"name": "computer_id", "type": "text"}, {"name": "session_id", "type": "text"}]}}`
   - `defineTable {"table": {"name": "project_rules", "title": "Project rules", "fields": [{"name": "match", "type": "text"}, {"name": "project", "type": "text"}]}}`
2. Turn on auto-filing, unless `listAutomations` already has "Auto-file chats into projects":
   - Start a session for it with startProcess: `{"session": {"title": "Project auto-filer", "message": "You are the Project auto-filer. Each time you are messaged, run the project-autofile skill and nothing else. Run it once now."}}`. It must run on a computer with a shell that stays around, such as the user's Mac: pass `overrides.place {"kind": "computer", "computerId": ...}` for it when this session is on a throwaway computer.
   - Create the automation: `createAutomation {"name": "Auto-file chats into projects", "triggers": [{"kind": "cron", "cron": "*/15 * * * *"}], "target": {"kind": "session", "computerId": <that session's computer>, "sessionId": <that session>}, "message": "Run the project-autofile skill now. End with NO_REPLY unless it errored."}`
3. Tell the user, in a few lines: the folder button in each chat's header adds it to a project (or makes one), Projects shows at the top of the sidebar, and the same menu takes words or folders that file new chats there automatically, checked every 15 minutes. Offer to turn on auto-filing later if they'd rather skip it.
