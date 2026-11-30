# Integrations and available tools
Use personal accounts and official developer APIs; no firm data. Availability of specific hosted MCP tools and OAuth permissions must be checked against your account. Adapter names below are proposed contracts, not claims of existing MCP tool names.
| Source | Available technology | Proposed tools | Setup |
|---|---|---|---|
| Google Calendar | Google Calendar API | list_events, get_event | OAuth desktop app, readonly scope |
| Gmail | Gmail API | search_mail, get_thread, create_draft | OAuth; restricted scopes may require verification |
| GitHub | GitHub REST API / official GitHub MCP server | list_issues, list_pull_requests, get_check_runs | fine-grained token or GitHub App |
| Project management | GitHub Issues first; Jira Cloud REST or Linear API later | list_blockers, get_issue | test project, scoped credentials |
| Outlook | Microsoft Graph | list_events, read_mail, create_draft | Entra app registration and delegated consent |
| Teams | Microsoft Teams bot / Microsoft Graph as appropriate | notify_owner | bot installation and conversation reference; tenant policy |
| Zoom | Zoom REST API | list_meetings | developer app and scopes |
| Local | inbox table | notify_owner | implemented, no external delivery |
## Tool contracts
Read tools take bounded time range, pagination cursor and source account; return records with source IDs, timestamps and links. Write tools take an approved immutable action ID, target and payload, return provider receipt or uncertain outcome. Never pass arbitrary endpoint URLs from model output. OAuth credentials resolved in activity, not workflow arguments.
## Links
- https://developers.google.com/calendar/api/guides/overview
- https://developers.google.com/gmail/api/guides
- https://github.com/github/github-mcp-server
- https://learn.microsoft.com/graph/overview
- https://developers.zoom.us/docs/api/
- https://docs.agno.com/
- https://docs.temporal.io/develop/python
- https://docs.temporal.io/develop/python/integrations/mcp (pre-release integration; optional, not assumed)
