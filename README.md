# Projects for Blob

Group your Blob chats into project folders in the sidebar.

- **Projects** at the top of the sidebar: collapsible folders of chats, each with a colored dot and a count. Click a chat to open it.
- **Folder button** in each chat's header: add the chat to a project, make a new one, or take it out.
- **Auto-file rules**: in the same menu, add a word or folder ("Freddy", "~/code/app"). New chats whose title or folder contains it are filed there every 15 minutes, and filed chats keep their names current when renamed.
- A small **colored dot** on each filed chat's row.

## Install

Tell Blob:

> Install the plugin from github.com/Jackffox12/blob-projects, then set up Projects.

The setup makes two tables (`session_projects`, `project_rules`) and an automation that runs the auto-filer.

## Limits

Mods add to the sidebar rather than reorganize it: a filed chat still appears in the main session list, and adding goes through the folder button (no drag and drop).
