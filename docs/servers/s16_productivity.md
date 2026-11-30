# s16 · Productivity and collaboration (actions)

**What it is:** the only server that acts in the outside world: draft/send email, create tasks, schedule reviews, post messages, export reports.
**Who uses it:** everyone, after an answer ("send this to my team", "create a task").
**Wave:** 5. Deployed separately from read-only servers.

## Sources (all T5, per tenant)
Microsoft Graph (mail, calendar, Teams, Planner), Google Workspace (Gmail, Calendar, Drive), Slack Web API, Jira / ServiceNow / Asana / Smartsheet, internal report renderers.

## Tools to build
Read/compose (no approval): `compile_citation_locked_report`, `create_saved_search_monitor`, `draft_email`.
Write (class A): `send_email`, `create_task`, `schedule_review`, `post_message`, `notify_project_members`, `share_report_externally`.

## Hard rule (AC-7)
Every class-A tool requires a one-time approval token bound to the SHA-256 hash of the exact payload the user approved. No token, or a changed payload: the call is refused and audited.
