<!-- h:72a62d -->
# Muse Tools Log

[한국어](muse-tools-log.ko.md)

> This project was built 100% by AI.

> Audience: this document is for users.

This document organizes the tool functions that can be called in a [Muse](https://muse.ai) (Meta's personal AI agent) conversation.
Tools are grouped by namespace, and names take the form `namespace.function`.
For example, `cron.status` is the status lookup function inside `cron`, the bundle for scheduled jobs.
This document is a snapshot confirmed on 2026-12-15, and may differ from the current tool list.

In total, there are 205 tool functions across 34 namespaces.
However, not every function definition is visible from the start.

<!-- h:149b3f -->
## What deferred loading is

A tool definition records a function's name, description, and argument format (schema).
The model needs this definition in context to call that function accurately.

For always-visible bundles, the function definitions are in context from the start of the turn.
For deferred-loading bundles, only the bundle name and a short description are visible at first.
When that bundle is needed, `tool_search.load_tool_namespace` is called.
Then the bundle's full function definitions are added to context, and they can be called from that point on.

For example, to create a scheduled job, the `cron` bundle is loaded first.
Only after loading it can the argument format of functions such as `cron.add` be known.
Deferred loading does not mean the tools cannot be used.
It is a way to save context by not putting rarely used definitions in ahead of time.

Loaded definitions remain usable while they stay in context.
If the conversation grows long and context is compacted, loaded definitions may disappear.
In that case, the same bundle can simply be loaded again.

A marking has been added to each namespace heading below.
The markings are based on the tool list confirmed in the main conversation context on 2026-12-15.

- Always visible: the function definitions are in context from the start.
- Partially visible: only some functions are visible from the start, and the rest use deferred loading.
- Deferred loading: only the bundle name and description are visible, and the function definitions must be loaded.

App connectors are separate from these tools.
The 346 app connectors registered in the system are organized separately in the [app connector catalog](muse-connectors-log.md).

<!-- h:1b8e5b -->
## Basic work (30)

<!-- h:0096c1 -->
### muse (18) — always visible

Does basic work such as files, shell, memory, and skill and connector search.

`muse.connector_search`, `muse.create_options`, `muse.db`, `muse.edit`,
`muse.exec`, `muse.memory_explain`, `muse.memory_get`, `muse.memory_search`,
`muse.nothing_to_do`, `muse.offer_preference`, `muse.react_to_user_message`, `muse.read`,
`muse.session_status`, `muse.set_preferred`, `muse.skill_search`, `muse.skip_reply`,
`muse.visual_grounding`, `muse.write`

<!-- h:71a2ae -->
### process (7) — always visible

Manages background shell processes.

`process.clear`, `process.kill`, `process.list`, `process.log`,
`process.poll`, `process.send_keys`, `process.write`

<!-- h:f731cf -->
### tool_search (1) — always visible

Loads the function definitions of hidden tool bundles.

`tool_search.load_tool_namespace`

<!-- h:6a8436 -->
### todo (1) — deferred loading

Records a task list.

`todo.write`

<!-- h:7bf76e -->
### trash (3) — deferred loading

Restores deleted files from the trash.

`trash.list`, `trash.put`, `trash.restore`

<!-- h:ea486f -->
## Conversation and workers (35)

<!-- h:9be969 -->
### chat (11) — deferred loading

Manages the conversation list and side chats.

`chat.archive`, `chat.configure_connection`, `chat.connection_status`, `chat.create`,
`chat.delete`, `chat.disconnect`, `chat.list`, `chat.read_messages`,
`chat.rename`, `chat.send_message`, `chat.unarchive`

<!-- h:1289f5 -->
### subagent (5) — always visible

Creates and manages sub-workers.

`subagent.close`, `subagent.list`, `subagent.resume`, `subagent.send`,
`subagent.spawn`

<!-- h:584ffe -->
### workflow (14) — deferred loading

Creates and runs workflows that tie multiple workers together.

`workflow.create`, `workflow.delete`, `workflow.launch`, `workflow.launch_async`,
`workflow.list`, `workflow.list_runs`, `workflow.pause`, `workflow.resume`,
`workflow.save_run`, `workflow.stop`, `workflow.stop_agent`, `workflow.update`,
`workflow.view`, `workflow.view_run`

<!-- h:c7f397 -->
### company_conversation (3) — deferred loading

Starts and manages conversations for contacting companies and institutions.

`company_conversation.authorize_message`, `company_conversation.close`, `company_conversation.start`

<!-- h:7fcfca -->
### onboarding (2) — always visible

Sets the name and identity during initial setup.

`onboarding.create_name_widget`, `onboarding.update_identity`

<!-- h:b12b5c -->
## Scheduling and automation (42)

<!-- h:8c5e5a -->
### cron (10) — deferred loading

Creates scheduled jobs and views their run history.

`cron.add`, `cron.add_artifact_action`, `cron.list`, `cron.remove`,
`cron.run`, `cron.runs`, `cron.status`, `cron.stop`,
`cron.update`, `cron.view`

<!-- h:f69663 -->
### hooks (10) — deferred loading

Manages hooks that run when an event occurs.

`hooks.add`, `hooks.disable`, `hooks.dry_run`, `hooks.enable`,
`hooks.list`, `hooks.logs`, `hooks.remove`, `hooks.run`,
`hooks.update`, `hooks.view`

<!-- h:df3926 -->
### proactivity (1) — deferred loading

Changes the proactive settings that look ahead and report first.

`proactivity.settings`

<!-- h:e3f7f6 -->
### tracking (10) — deferred loading

Manages tracked items such as reservations, deliveries, and plans.

`tracking.create`, `tracking.create_entry`, `tracking.delete`, `tracking.delete_entry`,
`tracking.get`, `tracking.list`, `tracking.search`, `tracking.set_status`,
`tracking.update`, `tracking.update_entry`

<!-- h:145037 -->
### user_goal (11) — deferred loading

Manages long-term goals and progress records.

`user_goal.create`, `user_goal.create_entry`, `user_goal.delete`, `user_goal.delete_briefing`,
`user_goal.delete_entry`, `user_goal.get`, `user_goal.list`, `user_goal.search`,
`user_goal.set_status`, `user_goal.update`, `user_goal.update_entry`

<!-- h:82ca52 -->
## Web and external connections (34)

<!-- h:9911a0 -->
### browser (8) — partially visible

Does web search, page reading, and real browser work.
`browser.search`, `browser.open`, and `browser.find` are always visible, and `browser.lookup_citation_url` uses deferred loading.

`browser.browse`, `browser.deep_research`, `browser.find`, `browser.lookup_citation_url`,
`browser.open`, `browser.profiles`, `browser.search`, `browser.windows`

<!-- h:9430be -->
### credentials (4) — deferred loading

Receives logins and API credentials through secure input.

`credentials.list`, `credentials.request_api_access`, `credentials.request_login`, `credentials.request_new_password`

<!-- h:b66a98 -->
### device (4) — deferred loading

Looks up and commands connected user devices.

`device.describe`, `device.invoke`, `device.list`, `device.unpair`

<!-- h:85dc65 -->
### map (3) — deferred loading

Looks up place coordinates and directions.

`map.geocode`, `map.navigation`, `map.reverse_geocode`

<!-- h:a6a945 -->
### social (1) — deferred loading

Searches posts on public social platforms.

`social.search`

<!-- h:2dc881 -->
### shopping (4) — deferred loading

Shows product search results as cards and reads the cart.

`shopping.create_shopping_cart_widget`, `shopping.create_shopping_results_widget`, `shopping.read_cart`, `shopping.resolve_results`

<!-- h:9ff35b -->
### travel (1) — deferred loading

Shows hotel search results as cards.

`travel.create_hotel_results_widget`

<!-- h:2303be -->
### traveler_details (2) — deferred loading

Looks up and collects traveler information.

`traveler_details.list`, `traveler_details.request`

<!-- h:667e52 -->
### wallet (6) — deferred loading

Looks up the payment wallet's connection status and stored information.

`wallet.add_payment_method`, `wallet.configure_balance`, `wallet.get_connection_status`, `wallet.get_user_info`,
`wallet.list_payment_methods`, `wallet.list_shipping_addresses`

<!-- h:d044d8 -->
### ads (1) — always visible

Identifies ad account and campaign targets.

`ads.resolve_entities`

<!-- h:6bf782 -->
## Content and screen (58)

<!-- h:1bda71 -->
### artifact (17) — deferred loading

Creates and manages deliverables such as documents, web pages, and apps.

`artifact.add_builtin`, `artifact.cancel`, `artifact.create_file`, `artifact.create_web_fullstack`,
`artifact.create_web_static`, `artifact.delete`, `artifact.edit`, `artifact.export`,
`artifact.inspect`, `artifact.invoke_action`, `artifact.list`, `artifact.list_actions`,
`artifact.restore`, `artifact.send_input`, `artifact.share`, `artifact.status`,
`artifact.unshare`

<!-- h:75ecee -->
### avatar (6) — deferred loading

Creates and changes Muse's own avatar.

`avatar.clear`, `avatar.create`, `avatar.create_avatar_share_widget`, `avatar.edit`,
`avatar.get`, `avatar.set`

<!-- h:d7b9ee -->
### feed (13) — deferred loading

Manages the posts and prompt of the Feed, the personal newspaper.

`feed.inspect_logs`, `feed.prompt_get`, `feed.prompt_reset`, `feed.prompt_update`,
`feed.regenerate`, `feed.search`, `feed.status`, `feed.unit_create`,
`feed.unit_delete`, `feed.unit_get`, `feed.unit_list`, `feed.unit_reorder`,
`feed.unit_update`

<!-- h:9d0a5c -->
### idea (5) — deferred loading

Looks up ideas in the Ideas tab.

`idea.create_idea_widget`, `idea.get`, `idea.list`, `idea.list_starters`,
`idea.search`

<!-- h:4b729e -->
### media (3) — deferred loading

Generates and edits images and videos.

`media.generate_icon`, `media.generate_image`, `media.generate_video`

<!-- h:103180 -->
### ui (5) — deferred loading

Controls app screen navigation and the sidebar.

`ui.create_navigation_widget`, `ui.list`, `ui.navigate`, `ui.set`,
`ui.sidebar`

<!-- h:d74c31 -->
### widget (9) — partially visible

Creates widgets such as lists, maps, and HTML inside the chat.
`widget.create_html_widget` is always visible, and the other widget functions use deferred loading.

`widget.create_agenda_widget`, `widget.create_html_file_widget`, `widget.create_html_widget`, `widget.create_image_picker_widget`,
`widget.create_letter_widget`, `widget.create_list_widget`, `widget.create_map_widget`, `widget.present`,
`widget.state`

<!-- h:25a679 -->
## Memory and permissions (6)

<!-- h:389204 -->
### forget (2) — always visible

Carries out the procedure for forgetting stored information.

`forget.confirm`, `forget.plan`

<!-- h:1d12ac -->
### permissions (4) — always visible

Looks up approval requests and permission grant status.

`permissions.history`, `permissions.list_active`, `permissions.list_pending`, `permissions.preapprove`

<!-- h:03165a -->
## Notes

This list was confirmed in this conversation environment on 2026-12-15.
Functions and counts may change with Muse updates.
