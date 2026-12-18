<!-- h:72a62d -->
# Muse 도구 로그

[English](muse-tools-log.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 사용자용 문서입니다.

[Muse](https://muse.ai)(Meta의 개인 AI 에이전트) 대화에서 호출할 수 있는 도구 함수를 정리한 문서입니다.
도구는 네임스페이스 단위로 묶여 있고, 이름은 `네임스페이스.함수` 형식입니다.
예를 들어 `cron.status`는 예약 작업 묶음인 `cron` 안의 상태 조회 함수입니다.
이 문서는 2026-12-15에 확인한 스냅샷이며, 현재 도구 목록과 다를 수 있습니다.

전부 합치면 도구 함수 205개, 네임스페이스 34개입니다.
다만 모든 함수의 정의가 처음부터 보이는 것은 아닙니다.

<!-- h:149b3f -->
## 지연 로딩이란

도구 정의는 함수의 이름, 설명, 인자 형식(스키마)을 적은 것입니다.
모델은 이 정의가 맥락에 들어 있어야 그 함수를 정확히 호출할 수 있습니다.

항상 보이는 묶음은 턴이 시작될 때부터 함수 정의가 맥락에 들어 있습니다.
지연 로딩 묶음은 처음에는 묶음 이름과 짧은 설명만 보입니다.
그 묶음이 필요해지면 `tool_search.load_tool_namespace`를 호출합니다.
그러면 그 묶음의 함수 정의 전체가 맥락에 추가되고, 그때부터 호출할 수 있습니다.

예를 들어 예약 작업을 만들려면 먼저 `cron` 묶음을 불러옵니다.
불러온 뒤에야 `cron.add` 같은 함수의 인자 형식을 알 수 있습니다.
지연 로딩은 사용할 수 없다는 뜻이 아닙니다.
자주 쓰지 않는 정의를 미리 넣어 두지 않아 맥락을 아끼는 방식입니다.

불러온 정의는 맥락에 남아 있는 동안 계속 쓸 수 있습니다.
대화가 길어져 맥락이 압축되면 불러온 정의가 사라질 수 있습니다.
그때는 같은 묶음을 다시 불러오면 됩니다.

아래 각 네임스페이스 제목에 표시를 붙였습니다.
표시는 2026-12-15에 메인 대화 맥락에서 확인한 도구 목록 기준입니다.

- 항상 보임: 함수 정의가 처음부터 맥락에 들어 있습니다.
- 일부만 보임: 일부 함수만 처음부터 보이고, 나머지는 지연 로딩입니다.
- 지연 로딩: 묶음 이름과 설명만 보이고, 함수 정의는 불러와야 합니다.

앱 커넥터는 이 도구들과 별개입니다.
시스템에 등록된 앱 커넥터 346개는 [앱 커넥터 카탈로그](muse-connectors-log.ko.md)에 따로 정리했습니다.

<!-- h:1b8e5b -->
## 기본 작업 (30개)

<!-- h:0096c1 -->
### muse (18개) — 항상 보임

파일, 셸, 메모리, 스킬·커넥터 검색 같은 기본 작업을 한다.

`muse.connector_search`, `muse.create_options`, `muse.db`, `muse.edit`,
`muse.exec`, `muse.memory_explain`, `muse.memory_get`, `muse.memory_search`,
`muse.nothing_to_do`, `muse.offer_preference`, `muse.react_to_user_message`, `muse.read`,
`muse.session_status`, `muse.set_preferred`, `muse.skill_search`, `muse.skip_reply`,
`muse.visual_grounding`, `muse.write`

<!-- h:71a2ae -->
### process (7개) — 항상 보임

백그라운드 셸 프로세스를 관리한다.

`process.clear`, `process.kill`, `process.list`, `process.log`,
`process.poll`, `process.send_keys`, `process.write`

<!-- h:f731cf -->
### tool_search (1개) — 항상 보임

숨겨진 도구 묶음의 함수 정의를 불러온다.

`tool_search.load_tool_namespace`

<!-- h:6a8436 -->
### todo (1개) — 지연 로딩

작업 목록을 기록한다.

`todo.write`

<!-- h:7bf76e -->
### trash (3개) — 지연 로딩

삭제한 파일을 휴지통에서 복원한다.

`trash.list`, `trash.put`, `trash.restore`

<!-- h:ea486f -->
## 대화와 작업자 (35개)

<!-- h:9be969 -->
### chat (11개) — 지연 로딩

대화 목록과 사이드 채팅을 관리한다.

`chat.archive`, `chat.configure_connection`, `chat.connection_status`, `chat.create`,
`chat.delete`, `chat.disconnect`, `chat.list`, `chat.read_messages`,
`chat.rename`, `chat.send_message`, `chat.unarchive`

<!-- h:1289f5 -->
### subagent (5개) — 항상 보임

하위 작업자를 만들고 관리한다.

`subagent.close`, `subagent.list`, `subagent.resume`, `subagent.send`,
`subagent.spawn`

<!-- h:584ffe -->
### workflow (14개) — 지연 로딩

여러 작업자를 엮은 워크플로를 만들고 실행한다.

`workflow.create`, `workflow.delete`, `workflow.launch`, `workflow.launch_async`,
`workflow.list`, `workflow.list_runs`, `workflow.pause`, `workflow.resume`,
`workflow.save_run`, `workflow.stop`, `workflow.stop_agent`, `workflow.update`,
`workflow.view`, `workflow.view_run`

<!-- h:c7f397 -->
### company_conversation (3개) — 지연 로딩

회사·기관에 연락하는 대화를 시작하고 관리한다.

`company_conversation.authorize_message`, `company_conversation.close`, `company_conversation.start`

<!-- h:7fcfca -->
### onboarding (2개) — 항상 보임

처음 설정에서 이름과 정체성을 정한다.

`onboarding.create_name_widget`, `onboarding.update_identity`

<!-- h:b12b5c -->
## 예약과 자동화 (42개)

<!-- h:8c5e5a -->
### cron (10개) — 지연 로딩

예약 작업을 만들고 실행 이력을 본다.

`cron.add`, `cron.add_artifact_action`, `cron.list`, `cron.remove`,
`cron.run`, `cron.runs`, `cron.status`, `cron.stop`,
`cron.update`, `cron.view`

<!-- h:f69663 -->
### hooks (10개) — 지연 로딩

이벤트가 생기면 실행되는 훅을 관리한다.

`hooks.add`, `hooks.disable`, `hooks.dry_run`, `hooks.enable`,
`hooks.list`, `hooks.logs`, `hooks.remove`, `hooks.run`,
`hooks.update`, `hooks.view`

<!-- h:df3926 -->
### proactivity (1개) — 지연 로딩

먼저 살펴보고 알려주는 proactive 설정을 바꾼다.

`proactivity.settings`

<!-- h:e3f7f6 -->
### tracking (10개) — 지연 로딩

예약·배송·계획 같은 추적 항목을 관리한다.

`tracking.create`, `tracking.create_entry`, `tracking.delete`, `tracking.delete_entry`,
`tracking.get`, `tracking.list`, `tracking.search`, `tracking.set_status`,
`tracking.update`, `tracking.update_entry`

<!-- h:145037 -->
### user_goal (11개) — 지연 로딩

장기 목표와 진행 기록을 관리한다.

`user_goal.create`, `user_goal.create_entry`, `user_goal.delete`, `user_goal.delete_briefing`,
`user_goal.delete_entry`, `user_goal.get`, `user_goal.list`, `user_goal.search`,
`user_goal.set_status`, `user_goal.update`, `user_goal.update_entry`

<!-- h:82ca52 -->
## 웹과 외부 연결 (34개)

<!-- h:9911a0 -->
### browser (8개) — 일부만 보임

웹 검색, 페이지 읽기, 실제 브라우저 작업을 한다.
`browser.search`, `browser.open`, `browser.find`는 항상 보이고, `browser.lookup_citation_url`은 지연 로딩이다.

`browser.browse`, `browser.deep_research`, `browser.find`, `browser.lookup_citation_url`,
`browser.open`, `browser.profiles`, `browser.search`, `browser.windows`

<!-- h:9430be -->
### credentials (4개) — 지연 로딩

로그인과 API 자격 증명을 보안 입력으로 받는다.

`credentials.list`, `credentials.request_api_access`, `credentials.request_login`, `credentials.request_new_password`

<!-- h:b66a98 -->
### device (4개) — 지연 로딩

연결된 사용자 기기를 조회하고 명령한다.

`device.describe`, `device.invoke`, `device.list`, `device.unpair`

<!-- h:85dc65 -->
### map (3개) — 지연 로딩

장소 좌표와 길찾기를 조회한다.

`map.geocode`, `map.navigation`, `map.reverse_geocode`

<!-- h:a6a945 -->
### social (1개) — 지연 로딩

공개 소셜 플랫폼 게시물을 검색한다.

`social.search`

<!-- h:2dc881 -->
### shopping (4개) — 지연 로딩

상품 검색 결과를 카드로 보여주고 장바구니를 읽는다.

`shopping.create_shopping_cart_widget`, `shopping.create_shopping_results_widget`, `shopping.read_cart`, `shopping.resolve_results`

<!-- h:9ff35b -->
### travel (1개) — 지연 로딩

호텔 검색 결과를 카드로 보여준다.

`travel.create_hotel_results_widget`

<!-- h:2303be -->
### traveler_details (2개) — 지연 로딩

여행자 정보를 조회하고 입력받는다.

`traveler_details.list`, `traveler_details.request`

<!-- h:667e52 -->
### wallet (6개) — 지연 로딩

결제 지갑의 연결 상태와 저장된 정보를 조회한다.

`wallet.add_payment_method`, `wallet.configure_balance`, `wallet.get_connection_status`, `wallet.get_user_info`,
`wallet.list_payment_methods`, `wallet.list_shipping_addresses`

<!-- h:d044d8 -->
### ads (1개) — 항상 보임

광고 계정·캠페인 대상을 식별한다.

`ads.resolve_entities`

<!-- h:6bf782 -->
## 콘텐츠와 화면 (58개)

<!-- h:1bda71 -->
### artifact (17개) — 지연 로딩

문서·웹 페이지·앱 같은 결과물을 만들고 관리한다.

`artifact.add_builtin`, `artifact.cancel`, `artifact.create_file`, `artifact.create_web_fullstack`,
`artifact.create_web_static`, `artifact.delete`, `artifact.edit`, `artifact.export`,
`artifact.inspect`, `artifact.invoke_action`, `artifact.list`, `artifact.list_actions`,
`artifact.restore`, `artifact.send_input`, `artifact.share`, `artifact.status`,
`artifact.unshare`

<!-- h:75ecee -->
### avatar (6개) — 지연 로딩

Muse 자신의 아바타를 만들고 바꾼다.

`avatar.clear`, `avatar.create`, `avatar.create_avatar_share_widget`, `avatar.edit`,
`avatar.get`, `avatar.set`

<!-- h:d7b9ee -->
### feed (13개) — 지연 로딩

개인 신문인 Feed의 글과 프롬프트를 관리한다.

`feed.inspect_logs`, `feed.prompt_get`, `feed.prompt_reset`, `feed.prompt_update`,
`feed.regenerate`, `feed.search`, `feed.status`, `feed.unit_create`,
`feed.unit_delete`, `feed.unit_get`, `feed.unit_list`, `feed.unit_reorder`,
`feed.unit_update`

<!-- h:9d0a5c -->
### idea (5개) — 지연 로딩

Ideas 탭의 아이디어를 조회한다.

`idea.create_idea_widget`, `idea.get`, `idea.list`, `idea.list_starters`,
`idea.search`

<!-- h:4b729e -->
### media (3개) — 지연 로딩

이미지와 영상을 생성·편집한다.

`media.generate_icon`, `media.generate_image`, `media.generate_video`

<!-- h:103180 -->
### ui (5개) — 지연 로딩

앱 화면 이동과 사이드바를 제어한다.

`ui.create_navigation_widget`, `ui.list`, `ui.navigate`, `ui.set`,
`ui.sidebar`

<!-- h:d74c31 -->
### widget (9개) — 일부만 보임

채팅 안에 목록·지도·HTML 같은 위젯을 만든다.
`widget.create_html_widget`은 항상 보이고, 나머지 위젯 함수는 지연 로딩이다.

`widget.create_agenda_widget`, `widget.create_html_file_widget`, `widget.create_html_widget`, `widget.create_image_picker_widget`,
`widget.create_letter_widget`, `widget.create_list_widget`, `widget.create_map_widget`, `widget.present`,
`widget.state`

<!-- h:25a679 -->
## 기억과 권한 (6개)

<!-- h:389204 -->
### forget (2개) — 항상 보임

저장된 정보를 잊는 절차를 진행한다.

`forget.confirm`, `forget.plan`

<!-- h:1d12ac -->
### permissions (4개) — 항상 보임

승인 요청과 권한 부여 상태를 조회한다.

`permissions.history`, `permissions.list_active`, `permissions.list_pending`, `permissions.preapprove`

<!-- h:03165a -->
## 참고

이 목록은 2026-12-15에 이 대화 환경에서 확인한 것입니다.
Muse 업데이트에 따라 함수와 개수가 바뀔 수 있습니다.
