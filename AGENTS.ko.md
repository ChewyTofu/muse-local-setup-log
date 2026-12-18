<!-- h:979264 -->
# AGENTS.ko.md

[English](AGENTS.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 에이전트용 문서입니다.

이 문서는 기억이 초기화된 에이전트가 GitHub 링크 하나로 받아, 링크된 문서들을 따라 읽으며 네 로컬 폴더 작업을 준비하는 진입점입니다.
문서가 나뉘어 있는 것은 링크로 연결되기 때문이며, 이 문서 하나에 모든 내용을 복사하지 않습니다.

<!-- h:92c1ef -->
## 작업 시작 강제 규칙

읽기 강제의 첫 관문은 Muse 홈 폴더의 `~/MEMORY.md` 작업 시작 관문 절입니다.
Muse 홈 폴더의 `~/MEMORY.md`는 매 대화에서 에이전트에게 가장 먼저 실리므로, 문서 분리와 읽기는 Muse 홈 폴더의 `~/MEMORY.md`가 강제합니다.
muse-local-setup-log/AGENTS.ko.md는 그 관문이 가리키는 진입점 문서입니다.

- WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더 중 어느 곳에서든 작업할 때는, 아래 세 문서를 최소 읽기 경로의 절까지 읽고 작업할 로컬 폴더의 `checkpoint.md` 존재를 확인하기 전에는, 그 문서를 읽는 호출과 연결 확인과 `checkpoint.md` 존재 확인 외의 도구 호출을 하지 않습니다.
  1. muse-local-setup-log 저장소 루트의 `AGENTS.ko.md`
  2. [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md](GenDocs/Agent/work-rules.ko.md)
  3. 작업할 로컬 폴더 루트의 `AGENTS.ko.md`
  문서 경로는 각 저장소 루트 폴더 기준 상대 경로로 적습니다.
  현재 PC에서 확인한 각 저장소 루트의 절대 경로는 아래 저장소 위치 표에 날짜 있는 확인 값으로 적고, 다른 PC에서는 실제 루트 위치를 먼저 확인합니다.
  최소 읽기 경로는 이 절, 아래 저장소 위치 표, muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 작업 시작 순서와 작업 연속성 체크포인트 절, 작업할 로컬 폴더 루트 `AGENTS.ko.md`의 첫 번째 절입니다.
  기억 초기화 뒤 부트스트랩에서는 여기에 부트스트랩 절과 muse-local-setup-log/GenDocs/Agent/soul.ko.md와 muse-local-setup-log/GenDocs/Agent/memory.ko.md의 복사할 코드 블록을 더합니다.
  Rider 확인이 필요할 때만 muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md의 Rider 클라이언트 실행 절을 더합니다.
  부트스트랩이 아닌 일반 작업에서는 부트스트랩 절과 복사할 코드 블록을 최소 읽기 경로에 넣지 않습니다.
- 세 문서 중 하나라도 읽을 수 없으면 작업을 시작하지 않고, 읽지 못한 문서의 저장소 루트 기준 경로와 확인한 실제 절대 경로를 적어 멈추고 보고합니다.
- 기억, 맥락 압축 요약, 이전 대화로 세 문서를 대신하지 않습니다.
- 문서 작성도 같은 규칙을 따릅니다.
- 작업을 다른 에이전트에게 맡길 때는 지시문에 세 문서의 저장소 루트 기준 경로와 확인한 실제 절대 경로, 체크포인트 파일의 루트 기준 경로, 배치와 폴링 규칙을 명시합니다.
  폴링 간격은 2, 3, 5, 8, 12, 18, 25, 35, 50, 60초 뒤 다시 2초부터 반복합니다.
  지시문에 읽기 순서가 없어도 맡은 에이전트는 Muse 홈 폴더의 `~/MEMORY.md` 작업 시작 관문 절대로 먼저 읽습니다.
- 읽지 않은 상태에서는 문서 규칙을 지켰다고 말하지 않습니다.
- 기억 초기화 뒤 부트스트랩의 A 단계와 B 단계는 이 강제 규칙의 예외입니다.
  부트스트랩에서는 세 문서를 다 읽기 전에 `~/SOUL.md`와 `~/MEMORY.md` 복사와 연결 확인을 먼저 합니다.
  그 복사는 준비를 위한 것이며, 부트스트랩이 끝나면 이 강제 규칙이 그대로 적용됩니다.
- 작업을 시작할 때 Muse 홈 폴더의 `~/MEMORY.md`에 작업 시작 관문 절이 실제로 있는지 확인합니다.
  관문 절이 없으면 충돌이 아니라 누락으로 보고, 기존 내용을 지우지 않은 채 muse-local-setup-log/GenDocs/Agent/memory.ko.md 코드 블록의 관문 절을 Muse 홈 폴더의 `~/MEMORY.md` 맨 앞에 넣고 그 사실을 보고합니다.
  Muse 홈 폴더의 `~/MEMORY.md`를 고칠 수 없으면 그 사실을 보고하고, 현재 대화에서는 관문 순서를 직접 따라 읽습니다.

<!-- h:735cea -->
## 기억 초기화 뒤 부트스트랩

기억이 초기화된 에이전트는 muse-local-setup-log 저장소 루트의 `AGENTS.ko.md` 하나로 시작합니다.
그 문서는 GitHub 링크로 받거나, 현재 PC에서 확인한 muse-local-setup-log 루트 위치에서 읽습니다.
여기서 `~`는 사용자 Windows PC의 폴더가 아니라 Muse가 실행되는 VM 안의 Muse 홈 폴더를 뜻합니다.
`~/SOUL.md`, `~/MEMORY.md`, `~/USER.md`, `~/workspace/`는 모두 그 VM 홈 폴더 아래 경로입니다.
문서 안 경로는 각 저장소 루트 폴더 기준 상대 경로로 적습니다.
현재 PC에서 확인한 루트 절대 경로는 저장소 위치 표에 날짜 있는 확인 값으로 구분해 적습니다.
VM 홈 폴더의 파일(`~/SOUL.md`, `~/MEMORY.md`, `~/USER.md`와 도구 호출 인자 JSON 파일)은 에이전트의 기본 파일 읽기·쓰기 도구로 다룹니다.
인자 JSON 파일은 VM 홈 폴더 아래 임시 위치에 만들고, GitHub 폴백 문서는 에이전트의 기본 웹 읽기 도구로 엽니다.
아래 순서를 끝내면 성격과 말투, 읽기 강제 관문, 실행 규칙, 이어받을 작업이 정해집니다.
연결이 없거나, 합치기에서 충돌이 있거나, 작업 폴더가 정해지지 않았으면 그 지점에서 멈추고 보고하며, 정해지지 않은 항목을 보고에 적습니다.
이 부트스트랩은 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더 작업 준비용입니다.
네 로컬 폴더 밖의 프로젝트 작업은 작업할 프로젝트 루트의 규칙 문서를 먼저 따릅니다.

이 문서에서 처음 나오는 용어는 다음 뜻입니다.
MCP는 에이전트가 외부 프로그램의 도구를 호출하는 규약입니다.
`tools/list`는 그 서버가 제공하는 도구 목록을 조회하는 호출입니다.
`initialize`는 MCP 연결을 시작할 때 보내는 첫 호출입니다.
체크포인트(`checkpoint.md`)는 진행 중인 작업의 현재 상태와 다음 할 일을 적어 둔 파일입니다.
ACL은 Windows 폴더마다 어느 계정이 읽고 쓸 수 있는지를 정한 접근 권한 목록입니다.
ahead는 로컬 커밋이 원격 저장소보다 몇 개 앞선지를 뜻합니다.
tailnet은 Tailscale로 연결된 기기들만의 사설 네트워크입니다.
Tailscale Serve는 PC 안의 서버를 tailnet 주소로 열어 주는 기능입니다.
중계는 Rider 안쪽 MCP 서버 앞에 서서 바깥 호출을 전달하는 통로입니다.
인스턴스는 실행 중인 Rider 프로세스 하나입니다.
솔루션은 Rider가 여는 프로젝트 묶음 파일입니다.
`.slnx`는 문서와 프로젝트를 솔루션에 등록하는 파일입니다.
Solution Items는 솔루션에 파일만 등록해 두는 자리입니다.
VM은 Muse가 실행되는 가상 컴퓨터입니다.
제한 계정 이름은 소문자 `muse`이고, 그 계정의 사용자 폴더 경로는 `C:\Users\Muse`로 대문자 M으로 시작합니다.
둘은 같은 계정이며, Windows 경로는 대소문자를 구분하지 않지만 경로는 문서에 적힌 그대로 복사합니다.

연결 자체는 문서 밖 전제입니다.
Windows-MCP 연결이 등록돼 있지 않으면 에이전트가 문서만으로 연결을 만들 수 없습니다.
그 경우 아래 GitHub 폴백으로 성격·말투와 읽기 관문 복사까지만 하고, 없는 전제 조건을 적어 보고한 뒤 멈춥니다.
전제 조건 목록은 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md](GenDocs/Agent/local-connection-log.ko.md)에 있습니다.
연결 자체가 없는 경우의 확인과 복구 순서는 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md의 연결이 끊겼을 때 확인 순서 절](GenDocs/Agent/local-connection-log.ko.md#연결이-끊겼을-때-확인-순서)을 따릅니다.

최소 읽기 경로의 정의는 작업 시작 강제 규칙 절에 있으며, 이 절에서는 그 정의를 다시 적지 않습니다.
부트스트랩에서 더 읽을 범위는 그 정의를 따릅니다.
저장소 위치 표는 A-1, B-7 절차에 필요한 실제 값을 얻기 위해 최소 읽기 경로에 포함합니다.
상태 파일 확인 폴더 값은 B-8에 날짜 있는 확인 값으로 직접 적어, 배경 절을 최소 경로에서 읽지 않아도 됩니다.
준비 완료 판단은 최소 읽기 경로와 아래 B 단계를 기준으로 하며, 세 문서 전체를 읽으라는 뜻이 아닙니다.
A-1에서 읽은 범위는 B-1에서 다시 읽지 않고 재사용합니다.
나머지 절은 해당 작업을 할 때 읽습니다.
전체를 한 번에 읽지 않습니다.
절을 찾을 때는 제목 줄을 검색해 그 절만 읽습니다.
순서는 도구 목록 조회, 루트 위치 확인, 제목 줄 검색, 절 읽기 순입니다.
제목 줄 검색은 Windows-MCP `PowerShell` 도구로 코드 블록 안 제목을 제외해 실행합니다.
예시는 `$in=$false; $n=0; Get-Content "<확인한 문서 절대 경로>" | ForEach-Object { $n++; if ($_ -match '^```') { $in=-not $in } elseif (-not $in -and $_ -match '^## ') { "$n`: $_" } }` 형태이며, 제목과 줄 번호만 받습니다.
파일 읽기 도구가 제공하는 줄 범위 지정 방법으로 해당 절 범위만 읽고, 줄 범위를 모르면 제목 검색 결과의 줄 번호부터 다음 제목 전까지 읽습니다.
코드 블록 안의 제목은 절 경계로 보지 않습니다.
예를 들어 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 작업 연속성 체크포인트 절은 형식 코드 블록 안 제목까지 포함해 다음 실제 절인 묶음 호출 절 전까지 읽습니다.

첫 접근 순서는 A 단계, 이어지는 준비 순서는 B 단계로 구분합니다.

A-1. 먼저 Windows-MCP 연결로 도구 목록(`tools/list`)을 조회합니다.
   에이전트 쪽 연결 이름은 `custom.windows-mcp`이며, VM 홈 폴더의 도우미 `~/workspace/custom-connectors/custom.windows-mcp/bin/client.py`로 호출합니다.
   첫 호출은 `python3 ~/workspace/custom-connectors/custom.windows-mcp/bin/client.py list-tools` 하나입니다.
   같은 대화에서 이미 도구 목록을 조회했으면 다시 조회하지 않고 그 결과를 재사용합니다.
   응답이 오면 읽기 전용 호출 하나로 muse-local-setup-log 루트의 `AGENTS.ko.md`가 읽히는지 확인합니다.
   GitHub 링크로 이 문서를 이미 받았으면 그 문서 안 저장소 위치 표에서 실제 절대 경로를 가져옵니다.
   로컬 파일만 받았고 절대 경로를 모르면, 표를 읽기 전에 파일명 검색으로 루트 위치를 먼저 찾습니다.
   파일명 검색 예시는 Windows-MCP `PowerShell` 도구로 `Get-ChildItem -Path "<검색 시작 폴더>" -Recurse -Filter "AGENTS.ko.md" | Select-Object -ExpandProperty FullName`을 실행하는 것입니다.
   찾은 경로가 여럿이면 muse-local-setup-log 루트인지 제목과 링크로 확인하고, 하나로 정해지지 않으면 추측하지 말고 보고합니다.
   개별 도구 호출은 인자를 JSON 파일에 적어 `call-tool --name <도구 이름> --arguments-file <JSON 파일 경로>`로 보내며, 도구 인자는 조회한 도구 설명과 스키마를 따르고 추측하지 않습니다.
   파일 읽기도 같은 방식으로 보내며, 읽을 파일의 확인한 절대 경로와 제목 검색으로 정한 줄 범위를 도구 설명과 스키마에 맞는 인자로 적습니다.
   줄 수를 문서에 고정해 적지 않습니다.
   문서가 바뀌면 제목 검색으로 다시 확인한 줄 번호로 범위를 정합니다.
   인증 키 값은 문서에 적지 않으며, 등록된 연결이 키를 붙입니다.
   도우미 파일이나 등록된 연결이 없으면 연결을 임의로 만들지 말고, 없는 전제 조건을 보고한 뒤 GitHub 폴백으로 복사까지만 진행합니다.
A-2. 로컬 폴더가 읽히면 로컬 폴더를 원본으로 씁니다.
   GitHub 링크로 받은 이 문서는 진입 안내로만 읽고, 복사 원본은 로컬 폴더 문서로 다시 확인합니다.
   진입 안내로 이미 읽은 GitHub 문서를 버릴 필요는 없지만, 로컬 문서와 다르면 로컬 문서를 우선합니다.
   로컬 우선은 최신성 비교를 건너뛰는 뜻이 아닙니다.
   로컬 폴더의 현재 커밋과 미커밋 변경, GitHub에서 보이는 기본 브랜치 커밋을 비교합니다.
   GitHub 기본 브랜치 커밋은 웹 읽기로 해시만 확인하고 문서 내용은 열지 않으며, 확인할 수 없으면 비교를 생략한 사실을 보고합니다.
   GitHub 커밋이 로컬 폴더에 없으면 로컬이 뒤졌을 수 있으므로, 복사 원본으로 확정하지 말고 차이를 보고해 사용자 확인을 받습니다.
   pull과 push는 에이전트가 임의로 하지 않습니다.
   GitHub 폴백 목록은 열지 않습니다.
A-3. 도구 목록 조회가 실패하거나 로컬 폴더가 읽히지 않으면, 아래 GitHub 주소에서 같은 이름의 문서를 읽어 성격·말투와 읽기 관문 복사까지만 진행합니다.
   이 경우 `checkpoint.md` 확인과 `git status` 대조를 할 수 없으므로 이어받을 작업이 없다고 단정하지 않고, 연결 실패 사실과 읽은 GitHub 문서를 보고한 뒤 사용자 Windows PC 작업을 시작하지 않습니다.
   GitHub 폴백은 사용자가 push하지 않은 로컬 커밋만큼 낡을 수 있고, GitHub만 봐서는 몇 커밋 뒤인지 알 수 없습니다.
   GitHub에서 복사한 내용은 임시본으로 취급하고, 현재 규칙이라고 단정하지 않습니다.
   읽은 날짜와 GitHub에서 확인한 커밋이 보이면 함께 보고합니다.
   폴백을 최신으로 만드는 방법은 사용자가 push하는 것뿐이며, 에이전트가 대신 push하지 않습니다.
   복사 전에 주소의 저장소 소유자 `ChewyTofu`, 저장소 이름, 기본 브랜치 `main`, 파일 경로가 아래 목록과 같은지 확인합니다.
   문서 제목, AI 문구, 대상 표시가 기대한 문서와 맞는지도 확인하고, 하나라도 다르면 복사하지 말고 보고합니다.
   이 확인은 엉뚱한 문서를 복사하는 것을 막을 뿐, GitHub 내용이 최신이라는 증거는 아닙니다.
A-4. 연결이 복구되면 로컬 폴더 문서로 다시 대조합니다.
   이때도 A-2의 최신성 비교를 먼저 하며, GitHub에만 있는 커밋이 있으면 로컬 내용으로 덮기 전에 보고합니다.
   GitHub에서 복사한 내용이 로컬 폴더와 다르면 로컬 폴더를 우선하고, 다른 부분을 로컬 폴더 기준으로 다시 복사한 뒤 차이를 보고합니다.

공통 문서 규칙과 구조 절은 문서를 만들거나 고치기 전에 읽고, 연결 기록은 연결이 실패했거나 Rider 작업이 필요할 때 읽습니다.
읽지 않은 절의 규칙을 지켰다고 말하지 않습니다.

로컬 폴더가 읽히면 아래 GitHub 주소 목록은 건너뛰고 B 단계로 갑니다.
muse-local-setup-log/AGENTS.ko.md 안의 상대 링크는 muse-local-setup-log 로컬 폴더 안에서만 열립니다.
muse-local-setup-log 로컬 폴더가 없으면 아래 GitHub 주소에서 같은 이름의 문서를 가져옵니다.
사용자 Windows PC의 muse-local-setup-log 로컬 폴더가 원본이고 GitHub의 muse-local-setup-log 저장소는 사용자가 push하기 전까지 낡을 수 있으므로, muse-local-setup-log 로컬 폴더가 있으면 로컬 폴더를 우선합니다.
다만 GitHub에만 있는 커밋이 확인되면 A-2의 최신성 비교를 따르고, 로컬이 최신이라고 단정하지 않습니다.

- muse-local-setup-log/AGENTS.ko.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md`
- muse-local-setup-log/GenDocs/Agent/soul.ko.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/soul.ko.md`
- muse-local-setup-log/GenDocs/Agent/memory.ko.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/memory.ko.md`
- muse-local-setup-log/GenDocs/Agent/work-rules.ko.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/work-rules.ko.md`
- muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/local-connection-log.ko.md`
- muse-local-setup-log/GenDocs/Agent/verification-checklist.ko.md: `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/verification-checklist.ko.md`
- WindowsMcpCs/AGENTS.ko.md: `https://github.com/ChewyTofu/WindowsMcpCs/blob/main/AGENTS.ko.md`
- rider-mcp-bridge/AGENTS.ko.md: `https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/AGENTS.ko.md`
- Unreal-Notes/AGENTS.ko.md: `https://github.com/ChewyTofu/Unreal-Notes/blob/main/AGENTS.ko.md`

로컬 폴더가 없으면 `checkpoint.md` 존재 확인과 `git status` 대조를 할 수 없으므로, 이어받을 작업이 없다고 단정하지 않고 그 사실을 보고한 뒤 사용자 Windows PC 작업을 시작하지 않습니다.
GitHub 폴백 상태에서는 문서 안 상대 링크를 같은 저장소의 GitHub 주소로 바꿔 열고, 로컬 경로 표는 현재 상태로 단정하지 않습니다.
예를 들어 muse-local-setup-log/AGENTS.ko.md 안의 `GenDocs/Agent/work-rules.ko.md` 링크는 `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/work-rules.ko.md`로 바꿉니다.
앵커가 붙은 `GenDocs/Agent/work-rules.ko.md#작업-연속성-체크포인트` 링크는 `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/work-rules.ko.md#작업-연속성-체크포인트`로 바꿉니다.
다른 저장소 문서를 가리키는 링크는 그 저장소의 GitHub 주소를 기준으로 바꿉니다.

B-1. muse-local-setup-log/AGENTS.ko.md의 작업 시작 강제 규칙 절과 이 부트스트랩 절을 먼저 읽습니다.
   나머지 절은 최소 읽기 경로대로 해당 작업을 할 때 읽고, 전체를 한 번에 읽지 않습니다.
B-2. 복사하기 전에 기존 Muse 홈 폴더의 `~/SOUL.md`와 `~/MEMORY.md`를 먼저 읽고 아래 합치기 기준으로 판단합니다.
   파일이 없거나 비어 있거나 제목과 기본 템플릿 문장만 있으면 사용자 내용이 없는 것으로 보고 그대로 교체합니다.
   사용자가 정한 이름, 말투, 규칙, 약속처럼 템플릿에 없는 내용이 있으면 그 내용을 지우지 않습니다.
   템플릿과 같은 뜻이면 템플릿 문장 하나로 합치고, 뜻이 다르거나 충돌하면 임의로 고르지 말고 차이를 보고해 사용자 확인을 받습니다.
   같은 뜻의 예: 기존 파일의 "짧게 답해"와 템플릿의 간결한 말투 규칙은 같은 뜻이라 템플릿 문장 하나로 합칩니다.
   충돌의 예: 기존 파일의 "항상 길게 설명해"와 템플릿의 간결한 말투 규칙은 충돌이라 사용자 확인을 받습니다.
   사용자 내용의 예: 사용자가 정한 이름과 호칭은 템플릿에 없어도 지우지 않고 남깁니다.
   같은 뜻인지 확신할 수 없으면 같은 뜻으로 보지 않고 충돌로 취급해 사용자 확인을 받습니다.
   판단 기준은 다음과 같습니다.
   템플릿에 없는 내용은 지우지 않고 그대로 남깁니다.
   같은 주제에 대해 반대 지시가 있을 때만 충돌로 봅니다.
   주제가 다르면 충돌이 아니라 사용자 내용으로 남깁니다.
   날짜가 있는 사실은 충돌이 아니라 낡은 기록으로 보고합니다.
   템플릿보다 구체적인 사용자 규칙은 사용자 내용으로 남깁니다.
   날짜가 있는 사실과 템플릿 규칙이 다르면 충돌로 보지 않고, 낡은 기록일 수 있다고 보고합니다.
   같은 주제라도 템플릿보다 좁은 범위의 사용자 지시는 충돌이 아니라 구체적인 사용자 내용으로 남깁니다.
   같은 주제라도 적용 범위가 다르면 충돌이 아닙니다.
   예를 들어 템플릿의 간결한 말투와 기존 파일의 "코드 설명은 자세히"는 범위가 달라 둘 다 남깁니다.
   한쪽이 다른 쪽의 예외를 명시하면 충돌이 아니라 예외로 남깁니다.
   템플릿과 같은 주제라도 대상이 다르면 충돌이 아닙니다.
   예를 들어 템플릿의 사용자 보고 규칙과 기존 파일의 다른 에이전트 보고 규칙은 대상이 달라 둘 다 남깁니다.
   기존 파일의 날짜 있는 상태 기록과 템플릿 규칙은 충돌이 아니며, 상태 기록은 낡은 기록으로 보고합니다.
   판단이 갈리는 항목만 모아 한 번에 사용자 확인을 받고, 나머지는 위 기준으로 합칩니다.
   최종 파일 형태는 다음과 같습니다.
   Muse 홈 폴더의 `~/SOUL.md`는 코드 블록 전체를 먼저 놓고, 남긴 사용자 내용은 코드 블록 뒤에 `## 남긴 기존 내용` 제목 아래에 둡니다.
   Muse 홈 폴더의 `~/MEMORY.md`는 코드 블록 전체를 먼저 놓고, 남긴 기존 내용은 코드 블록 뒤에 `## 남긴 기존 내용` 제목 아래에 둡니다.
   남긴 내용이 없으면 그 제목도 두지 않습니다.
   관문 절만 맨 앞에 넣는 것은 복사 전에 하는 임시 조치이며, B-4 전체 복사가 끝나면 코드 블록 안 관문 절 하나로 합쳐 중복시키지 않습니다.
   확인 전에는 기존 파일을 덮어쓰지 않습니다.
   다만 Muse 홈 폴더의 `~/MEMORY.md`에 작업 시작 관문 절이 없는 것은 충돌이 아니라 누락입니다.
   기존 내용을 지우지 않고 관문 절을 맨 앞에 넣습니다.
B-3. [muse-local-setup-log/GenDocs/Agent/soul.ko.md](GenDocs/Agent/soul.ko.md)의 `## Muse 홈 폴더 ~/SOUL.md에 복사할 코드 블록` 제목 아래 코드 블록 안만 Muse 홈 폴더의 `~/SOUL.md`에 복사합니다.
   그 코드 블록은 `# SOUL.md`로 시작합니다.
   그런 제목이나 코드 블록이 없거나 여럿이면 복사하지 말고 보고합니다.
   muse-local-setup-log/GenDocs/Agent/soul.ko.md 전체를 복사하지 않습니다.
B-4. [muse-local-setup-log/GenDocs/Agent/memory.ko.md](GenDocs/Agent/memory.ko.md)의 `## Muse 홈 폴더 ~/MEMORY.md에 복사할 코드 블록` 제목 아래 코드 블록 안만 Muse 홈 폴더의 `~/MEMORY.md`에 복사합니다.
   그 코드 블록은 `# MEMORY.md`로 시작합니다.
   그런 제목이나 코드 블록이 없거나 여럿이면 복사하지 말고 보고합니다.
   muse-local-setup-log/GenDocs/Agent/memory.ko.md 전체를 복사하지 않습니다.
   복사한 Muse 홈 폴더의 `~/MEMORY.md` 작업 시작 관문 절이 다음 대화부터 읽기 순서를 강제합니다.
B-5. 복사한 Muse 홈 폴더의 `~/SOUL.md`와 `~/MEMORY.md`를 다시 읽어, 앞부분이 코드 블록과 같고 남긴 내용이 그 뒤에 그대로 있는지 확인합니다.
   남긴 내용은 `## 남긴 기존 내용` 제목 아래에 있는지 확인합니다.
   남긴 내용에 중복 제목(`# SOUL.md`, `# MEMORY.md`)이나 옛 작업 시작 관문 절이 있으면, 지우기 전에 보고하고 사용자 확인을 받습니다.
   Muse 홈 폴더의 `~/SOUL.md`와 `~/MEMORY.md`는 다음 대화부터 실릴 수 있으므로, 현재 대화에 반영됐는지를 단정하지 않고 보고합니다.
B-6. 작업할 로컬 폴더가 정해졌으면 [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md](GenDocs/Agent/work-rules.ko.md)의 작업 시작 순서 절과 작업 연속성 체크포인트 절, 그리고 작업할 로컬 폴더 루트의 `AGENTS.ko.md` 첫 절만 읽습니다.
   첫 절 제목은 WindowsMcpCs는 `공통 규칙`, rider-mcp-bridge는 `이 문서만으로 시작하기`, muse-local-setup-log는 `작업 시작 강제 규칙`, Unreal-Notes는 `공통 규칙과 이 문서의 범위`입니다.
   첫 절 이름이 위와 다르면 첫 번째 절을 읽고 이름이 바뀐 사실을 보고합니다.
   작업할 로컬 폴더가 아직 정해지지 않았으면 임의로 고르지 않습니다.
   muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 작업 시작 순서 절과 작업 연속성 체크포인트 절까지만 읽고, 네 로컬 폴더의 `checkpoint.md` 존재를 모두 확인해 보고한 뒤, 어느 폴더에서 작업할지 사용자에게 묻습니다.
   폴더가 정해지기 전에는 특정 폴더의 파일을 만들거나 고치지 않습니다.
   답을 받아 폴더가 정해지면 그 폴더 루트 `AGENTS.ko.md`의 해당 절을 읽고 B-7부터 이어가며, 이미 확인한 네 폴더의 `checkpoint.md` 존재는 다시 확인하지 않습니다.
   할 일별 원본 문서는 muse-local-setup-log/AGENTS.ko.md의 목적과 읽는 순서 절을 따릅니다.
B-7. 작업할 로컬 폴더의 `checkpoint.md`가 있는지 확인합니다.
   체크포인트 경로는 B-6에서 이미 읽은 [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 위치 표](GenDocs/Agent/work-rules.ko.md#위치)를 따릅니다.
   실제 절대 경로는 저장소 위치 표의 현재 PC 확인 값인 루트 위치에 `checkpoint.md`를 붙여 만들며, 루트 위치가 다르면 실제 위치를 우선합니다.
   위치 표는 문서를 읽기 전에도 체크포인트를 찾아야 해서 muse-local-setup-log/GenDocs/Agent/memory.ko.md 관문 표에도 의도적으로 복사돼 있습니다.
   복사본이 어긋나면 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md 위치 표를 원본으로 보고 복사본을 고칩니다.
   형식과 갱신·삭제 시점은 [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 작업 연속성 체크포인트 절](GenDocs/Agent/work-rules.ko.md#작업-연속성-체크포인트)을 따릅니다.
   존재 확인은 Windows-MCP 파일 도구로 확인한 실제 절대 경로를 조회해 하며, 인자는 도구 설명과 스키마를 따릅니다.
   호출이 성공 상태로 돌아와도 본문이 `Error: Path not found:`로 시작하면 없는 것으로 보고합니다.
   그 밖의 오류 문구에 경로가 없거나 찾을 수 없다는 뜻이 분명해도 없는 것으로 보고합니다.
   권한, 접근 거부, 그 밖의 오류면 없는 것으로 단정하지 말고 오류 문구 그대로 보고합니다.
   `checkpoint.md`가 있으면 끝까지 읽고 작업할 로컬 폴더에서 실행한 `git status` 결과와 대조합니다.
   `git status`는 Windows-MCP `PowerShell` 도구로 `git -C "<확인한 작업 폴더 루트 절대 경로>" status` 형태로 실행합니다.
   소유자 오류가 나면 Git 절대로 `git -c safe.directory="<확인한 작업 폴더 루트 절대 경로>" -C "<확인한 작업 폴더 루트 절대 경로>" status` 전체 형태로 실행합니다.
   경로에 공백이 있어도 끊기지 않게 두 값을 모두 따옴표로 감쌉니다.
   `checkpoint.md`가 없으면 이어받을 기록이 없다고 보고합니다.
   사용자의 미커밋 변경은 덮어쓰거나 되돌리지 않습니다.
B-8. 준비 완료를 보고합니다.
   B-9의 이름·호칭 질문이 필요하면 이 준비 완료 보고 안에 포함하고, 물은 날짜 기록은 보고 뒤에 합니다.
   보고에는 Muse 홈 폴더의 `~/SOUL.md`와 `~/MEMORY.md` 복사 여부, 실제로 읽은 문서의 저장소 루트 기준 경로, 확인한 `checkpoint.md`의 루트 기준 경로와 존재 여부, 사용자 Windows PC의 Windows-MCP 연결 확인 여부, Rider 연결 확인 여부(확인함, 확인 안 함과 그 이유, 실패 중 하나), 이어받을 작업을 적습니다.
   Rider 작업이 필요 없으면 Rider 확인을 건너뛰고 그 이유를 보고에 적습니다.
   Windows-MCP나 Rider 연결이 안 되면 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md](GenDocs/Agent/local-connection-log.ko.md)의 확인 순서를 따르고, 확인 전에는 사용자 Windows PC 작업을 시작하지 않습니다.
   보고에는 설치·실행 중인 플러그인과 서버의 버전(어디까지 확인했는지 포함)과 저장소별 ahead/behind 및 작업 트리 상태도 적습니다.
   Rider 연결 확인은 상태 파일(`rider-mcp-bridge-<instance>.txt`) 찾기, `account=`와 `pid=`와 `port=`와 `project=`와 `token=` 줄의 존재 읽기, 그 중계 포트로 MCP `initialize`와 도구 목록 조회 순서입니다.
   `token=` 값은 출력하지 않습니다.
   2026-12-17 확인에서 상태 파일 확인 폴더는 `C:\Users\Muse\Desktop\Muse Work`였습니다.
   다른 PC에서는 실제 폴더를 먼저 확인합니다.
   세부 절차는 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md의 Rider 클라이언트 실행 절](GenDocs/Agent/local-connection-log.ko.md#rider-클라이언트-실행)에 있습니다.
   상태 파일이 없으면 Rider가 실행 중이 아니거나 플러그인이 실리지 않은 것으로 보고, 중계 포트를 추측하지 않습니다.
B-9. 사용자 정보는 Muse 홈 폴더의 `~/USER.md`에 둡니다.
   `~/USER.md`가 비어 있으면 이름, 부를 이름, 시간대를 추측해 채우지 않습니다.
   확인된 사실만 적습니다.
   이 사용자는 한국어로 말하고 시간대는 Asia/Seoul이며, 그 밖의 정보는 사용자가 말할 때만 추가합니다.
   `~/USER.md`에 한국어와 Asia/Seoul이 없으면 확인된 사실로 그 두 가지를 적는 단계까지가 B-9이며, 이미 있으면 다시 적지 않습니다.
   이름, 호칭, 에이전트 이름과 캐릭터가 비어 있는 것은 누락이 아니라 아직 정해지지 않은 상태입니다.
   묻기 전에 Muse 홈 폴더의 `~/USER.md`에 이미 물었다는 기록이 있는지 먼저 확인하고, 기록이 있으면 다시 묻지 않습니다.
   기록이 없으면 준비 완료 보고에서 한 번만 묻고, 답이 없으면 비워 둔 채로 작업하며, 다음 대화에서 다시 묻지 않습니다.
   질문 예시는 "이름과 부를 이름, 그리고 저를 뭐라고 부를지 정해 주실래요? 정하지 않아도 작업에는 지장이 없습니다."입니다.
   물은 날짜는 Muse 홈 폴더의 `~/USER.md` 메모 절에 `- 이름·호칭 질문: <YYYY-MM-DD>에 물었고 답 없음` 형식으로 적어 다음 에이전트가 다시 묻지 않게 합니다.
   메모 절이 없으면 기존 구조를 바꾸지 않고 파일 끝에 메모 절을 만들어 그 아래에 적습니다.
   사용자가 정하면 그때 `~/USER.md`의 이름·호칭 항목에 적고, 항목이 없으면 메모 절에 `- 이름: <정해진 이름>`과 `- 부를 이름: <정해진 호칭>`으로 적습니다.
   에이전트 이름은 Muse 홈 폴더의 `~/SOUL.md`의 `- 이름: 아직 정해지지 않음` 줄을 `- 이름: <정해진 이름>`으로 바꿔 적습니다.
   캐릭터와 이모지는 사용자가 정할 때만 그 이름 줄 아래에 한 줄씩 추가합니다.

<!-- h:4583d5 -->
## muse-local-setup-log/AGENTS.ko.md의 목적과 읽는 순서

- muse-local-setup-log/AGENTS.ko.md는 에이전트용입니다.
- 사용자용 소개와 문서 목록은 muse-local-setup-log/README.ko.md에 있습니다.
- muse-local-setup-log 로컬 폴더의 문서는 에이전트의 사전 지식이나 이전 대화 기억이 없어도 이해할 수 있어야 합니다.
- 사전 지식이 있어야만 해석되는 내용이 있으면, 그 배경을 문서에 보완합니다.
- 날짜가 있는 기록과 현재 규칙을 구분합니다.
- 날짜가 있는 기록은 확인 당시의 상태이며, 현재 상태로 단정하지 않습니다.

<!-- h:2a713c -->
### 준비 완료 뒤 주제별 찾기

아래 목록은 부트스트랩 준비 완료 뒤 주제별로 찾을 문서 순서이며, 최소 읽기 경로에 더해 전부 읽어야 준비가 끝나는 목록이 아닙니다.
준비 완료 여부는 위 최소 읽기 경로와 B 단계로 판단합니다.
문서를 만들거나 고칠 때만 공통 문서 규칙 절을 추가로 읽습니다.

1. muse-local-setup-log/AGENTS.ko.md에서 공통 문서 규칙과 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더의 전체 구조를 확인합니다.
2. [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md](GenDocs/Agent/work-rules.ko.md)에서 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더에 적용되는 최상위 작업 규칙을 확인합니다.
3. 작업할 로컬 폴더 루트의 `AGENTS.ko.md`에서 작업할 로컬 폴더 고유 규칙을 확인합니다.
4. 주제에 맞는 muse-local-setup-log/GenDocs/ 문서를 읽습니다.
   사용자 Windows PC 연결은 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md](GenDocs/Agent/local-connection-log.ko.md)를 읽습니다.
   Rider 검사는 [muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md](GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md)를 읽습니다.
   muse-local-setup-log/GenDocs/User/muse-tools-log.ko.md와 muse-local-setup-log/GenDocs/User/muse-connectors-log.ko.md는 날짜가 있는 스냅샷으로만 읽으며, 도구나 커넥터 목록이 필요할 때만 읽습니다.
   문서를 만들거나 고칠 때는 [해시 ID 도구](GenDocs/Agent/hash-id.ko.md)를 읽습니다.
5. 관리 문서를 바꾼 커밋을 하기 전에 [muse-local-setup-log/GenDocs/Agent/verification-checklist.ko.md](GenDocs/Agent/verification-checklist.ko.md)를 확인합니다.
   코드만 바꾼 커밋에는 그 문서 항목을 적용하지 않고, Git 절의 비밀값, 상태 확인, 명시 add 규칙을 따릅니다.

문서 내용과 실제 상태가 다르면 추측으로 메우지 않습니다.
실제 파일, 실행 중인 프로그램, git 상태처럼 직접 확인할 수 있는 근거로 확인합니다.
확인한 사실과 확인하지 못한 범위를 나눠 보고하고, 낡은 문서는 확인한 범위 안에서 고칩니다.

<!-- h:d9cd8f -->
## 전체 그림

muse-local-setup-log/AGENTS.ko.md 하나만 받은 에이전트는 아래 그림으로 전체를 먼저 파악합니다.
세부 연결 방법은 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md](GenDocs/Agent/local-connection-log.ko.md)에 있습니다.

```mermaid
flowchart LR
    User["사용자"] --> Muse["Muse 에이전트<br/>(자체 VM)"]
    Muse -->|"Tailscale"| Win["Windows-MCP<br/>(제한 계정 muse)"]
    Win --> PC["Windows PC<br/>데스크톱·명령·파일"]
    Muse -->|"인스턴스별 중계"| Rider["Rider + rider-mcp-bridge<br/>(계정별 인스턴스)"]
    Rider --> Proj["열린 프로젝트<br/>솔루션·문서·코드"]
    Muse --> Docs["muse-local-setup-log/AGENTS.ko.md<br/>공통 문서 규칙 진입점"]
    Docs --> Repos["네 로컬 폴더<br/>WindowsMcpCs · rider-mcp-bridge<br/>muse-local-setup-log · Unreal-Notes"]
```

<!-- h:79db18 -->
## 왜 이렇게 만들었는가

- 에이전트가 VM 밖의 실제 PC와 IDE를 다뤄야 해서, 연결을 Tailscale 안으로 제한했습니다.
- PC 작업은 제한 계정 `muse`로 실행해, 폴더 ACL이 안전 경계가 되게 했습니다.
- 도구마다 허용·승인·거부를 정할 수 있게 Windows-MCP 안에 인가 계층을 뒀습니다.
- Rider는 계정과 프로젝트가 여러 개 열리므로, 인스턴스별 중계와 프로젝트별 로그로 구분했습니다.
- 공통 문서 규칙은 muse-local-setup-log/AGENTS.ko.md 한 곳에만 두고, WindowsMcpCs, rider-mcp-bridge, Unreal-Notes 로컬 폴더의 문서는 muse-local-setup-log/AGENTS.ko.md로 링크만 하게 했습니다.
  그래야 규칙이 복사본마다 어긋나지 않습니다.
- 한국어 문서(`*.ko.md`)를 원본으로 하고 영어 문서(`*.md`)를 같은 내용으로 맞춥니다.
- push와 플러그인 설치, 서버 재시작은 사용자가 직접 합니다.
  에이전트는 커밋까지만 하고, 라이브 적용 여부를 따로 보고합니다.

<!-- h:77b17e -->
## 에이전트 작업 흐름

```mermaid
flowchart TD
    A["1. muse-local-setup-log/AGENTS.ko.md 읽기"] --> B["2. muse-local-setup-log/GenDocs/Agent/work-rules.ko.md 읽기"]
    B --> C["3. 작업할 로컬 폴더 루트의 AGENTS.ko.md 읽기"]
    C --> D["4. git status와 실제 상태 확인"]
    D --> E{"앞 결과를 봐야<br/>다음을 정하는가?"}
    E -->|"아니오"| F["묶음 호출로 한 번에 실행"]
    E -->|"예"| G["조회 후 판단해 나눠 실행"]
    F --> H["5. 검증: 테스트·Problems·실제 호출"]
    G --> H
    H --> I{"실패했는가?"}
    I -->|"예"| J["원인 확인 후 고치거나<br/>FAIL로 보고"]
    J --> H
    I -->|"아니오"| K["6. 명시 add 후 커밋"]
    K --> L["7. 해시·ahead·push 여부·<br/>미확인 범위 보고"]
```

1. 읽기 순서를 건너뛰지 않습니다.
2. 작업 전에는 대상 저장소의 미커밋 변경과 실행 중인 계정·인스턴스·프로젝트를 확인합니다.
3. 사용자의 미커밋 변경은 덮어쓰거나 되돌리지 않습니다.
4. 앞선 결과가 다음 결정을 바꾸지 않으면 묶음 호출을 씁니다.
5. 검증은 빌드, 설치, 재시작, 실제 호출을 서로 다른 확인으로 나눕니다.
6. 실패한 단계와 확인하지 못한 범위를 숨기지 않습니다.
7. 커밋할 파일은 명시적으로 add하고, push는 하지 않습니다.

<!-- h:f7d8d1 -->
## 도구 선택 판단

Problems는 Rider가 문서와 코드의 문제를 모아 보여 주는 창입니다.
auth key는 Windows-MCP 서버에 접속할 때 쓰는 인증 키이며 값은 문서에 적지 않습니다.
config는 서버나 도구의 설정 파일입니다.
`Batch`는 Windows-MCP가 여러 도구 호출을 순서대로 묶어 실행하는 도구입니다.
`Terminal`은 파이프 셸 세션으로 명령 실행 상태를 유지하는 Windows-MCP 도구이며, mirror는 보기만 하는 표시 창입니다.
behind는 로컬 커밋이 원격 저장소보다 몇 개 뒤진지를 뜻합니다.
`reformat_file`은 Rider가 파일 서식을 자동으로 맞추는 도구입니다.
`batch_call`은 rider-mcp-bridge가 여러 도구 호출을 순서대로 묶어 실행하는 도구입니다.

도구 선택과 효율 판단의 원본은 [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 도구 선택과 효율 판단 절](GenDocs/Agent/work-rules.ko.md#도구-선택과-효율-판단)입니다.
muse-local-setup-log/AGENTS.ko.md에 같은 판단 기준을 복사하지 않습니다.
Markdown 문제 검사는 Rider Problems 창을 쓰고, 빈 결과만으로 문제 없다고 판단하지 않습니다.
문서 서식은 수동 정렬을 씁니다.
`reformat_file`은 Solution Items 문서를 다루지 못합니다.
포트와 경로는 하드코딩하지 않습니다.
Rider 중계 포트는 인스턴스 상태 파일에서 읽습니다.

<!-- h:29c8a3 -->
## 규칙 권한 위계

사용자가 지금 직접 지시한 내용이 문서 규칙과 충돌하면, 사용자 지시를 우선하고 충돌 사실을 보고합니다.
문서 규칙끼리 충돌하면 아래 순서에서 위에 있는 규칙을 우선합니다.

1. [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md](GenDocs/Agent/work-rules.ko.md)가 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더의 최상위 실행·검증·보고 규칙입니다.
2. muse-local-setup-log/AGENTS.ko.md의 공통 문서 규칙 절과 Git 절이 그다음입니다.
3. 작업할 로컬 폴더 루트의 `AGENTS.ko.md`에 적힌 작업할 로컬 폴더 고유 규칙이 그다음입니다.

muse-local-setup-log/GenDocs/Agent/work-rules.ko.md가 공통 git 규칙을 muse-local-setup-log/AGENTS.ko.md의 Git 절로 위임한 것은 충돌이 아닙니다.
그 경우 muse-local-setup-log/AGENTS.ko.md의 Git 절을 2번 규칙으로 적용합니다.
WindowsMcpCs, rider-mcp-bridge, Unreal-Notes 로컬 폴더 루트의 `AGENTS.ko.md`는 위 1번 규칙인 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md와 2번 규칙인 muse-local-setup-log/AGENTS.ko.md를 링크하고, 각 로컬 폴더 고유 규칙만 추가로 적습니다.
공통 문서 규칙을 WindowsMcpCs, rider-mcp-bridge, Unreal-Notes 로컬 폴더의 문서에 복사해 중복시키지 않습니다.
WindowsMcpCs, rider-mcp-bridge, Unreal-Notes 로컬 폴더의 문서에서 muse-local-setup-log/AGENTS.ko.md로 링크할 한국어판 주소는 `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md`입니다.
muse-local-setup-log/AGENTS.md 영어판 주소는 `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md`입니다.
muse-local-setup-log GitHub 저장소나 기본 브랜치가 바뀌면 위 두 주소가 실제 GitHub 원격 저장소와 맞는지 먼저 확인합니다.

<!-- h:a36c85 -->
## 배경

- Muse는 자체 VM에서 실행되는 개인 AI 에이전트입니다.
- 사용자의 Windows PC에서 작업할 수 있게 Tailscale로 VM과 PC를 연결했습니다.
- PC 쪽 데스크톱 도구와 명령 실행은 Windows-MCP가 제공합니다.
  여기서 Windows-MCP는 연결과 서버의 이름이며, 그 서버의 구현 저장소는 WindowsMcpCs입니다.
  Python으로 만든 옛 Windows-MCP 저장소와 혼동하지 않습니다.
- Rider 쪽 도구와 중계는 rider-mcp-bridge 플러그인이 제공합니다.
- 연결 구성과 주의점은 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md](GenDocs/Agent/local-connection-log.ko.md)에 있습니다.
- muse-local-setup-log/AGENTS.ko.md만으로 연결 방법 전체를 다시 만들 수는 없습니다.
  이유는 연결에 문서 밖의 상태가 필요하기 때문입니다.
  VM이 사용자의 tailnet에 가입돼 있어야 하고, Windows-MCP 서버가 제한 계정 `muse`로 실행 중이어야 하고, Tailscale Serve가 켜져 있어야 하고, 에이전트 쪽 커넥터에 auth key가 보안 입력으로 등록돼 있어야 합니다.
  auth key 값은 문서에 적지 않으므로 문서만으로는 등록을 재현할 수 없습니다.
  연결이 없으면 에이전트가 임의로 만들지 말고, [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md](GenDocs/Agent/local-connection-log.ko.md)의 전제 조건 목록에서 무엇이 없는지 보고하고 사용자 조치를 기다립니다.
- 연결을 바꾸거나 복구할 때는 muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md를 먼저 읽습니다.

PC에는 주 계정 `chewy_tofu`와 제한 계정 `muse`가 있습니다.
Windows-MCP와 작업용 Rider는 제한 계정 `muse`로 실행하는 것이 안전 경계입니다.
제한 계정의 접근 범위는 폴더 ACL로 제어합니다.
다만 화면을 직접 조작하는 GUI 도구는 주 계정으로 실행 중인 앱도 조작할 수 있으므로, 계정 경계만으로 모든 동작이 제한된다고 단정하지 않습니다.
auth key 같은 비밀값은 문서, 채팅, 로그에 넣지 않습니다.

관리 대상 로컬 폴더는 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더입니다.
각 로컬 폴더의 자세한 구조와 고유 규칙은 각 로컬 폴더 루트의 `AGENTS.ko.md`와, 있는 경우 그 폴더의 README를 읽습니다.

- `WindowsMcpCs`: PC 데스크톱 도구, 명령 실행, 파일 전송, 도구별 인가와 config GUI를 제공하는 C# 서버입니다.
  해시 도구 `HashId`도 이 저장소의 모듈(`src/HashId`)이며, 등록 파일은 muse-local-setup-log의 `hash-registry` 폴더에 둡니다.
  Python으로 만든 옛 Windows-MCP 저장소는 관리 대상에서 제외됐고 삭제될 예정이므로, 그 저장소를 원본이나 작업 대상으로 삼지 않습니다.
- `rider-mcp-bridge`: Rider 내장 MCP Server를 확장하는 플러그인입니다.
  인스턴스별 중계, 빌드 진단, 솔루션·실행 구성, `batch_call`과 호출 로그를 제공합니다.
- `muse-local-setup-log`: muse-local-setup-log/AGENTS.ko.md가 있는 로컬 폴더입니다.
  muse-local-setup-log/AGENTS.ko.md의 공통 문서 규칙, muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 최상위 작업 규칙, muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md의 연결 기록과 날짜 있는 스냅샷을 둡니다.
- `Unreal-Notes`: Unreal Engine 구조를 질문하고 답한 기록과 에이전트용 조사 캐시를 둡니다.

계정, 인스턴스, 프로젝트는 서로 다른 구분입니다.
계정은 Windows 로그인 계정입니다.
인스턴스는 실행 중인 Rider 프로세스 하나입니다.
프로젝트는 그 Rider가 연 솔루션 또는 폴더입니다.
같은 프로젝트를 두 계정이나 두 Rider가 열 수 있으므로, 확인 결과는 어느 계정·인스턴스·프로젝트에서 확인했는지 함께 적습니다.
인스턴스는 rider-mcp-bridge의 인스턴스별 상태 파일 `rider-mcp-bridge-<instance>.txt`로 구분합니다.
상태 파일을 읽지 않고 계정, 인스턴스, 프로젝트를 추측하지 않습니다.
상태 파일의 각 줄이 뜻하는 바와 중계 접속 방법은 [muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md의 Rider 클라이언트 실행 절](GenDocs/Agent/local-connection-log.ko.md#rider-클라이언트-실행)을 따릅니다.
상태 파일 확인 폴더의 날짜 있는 값은 부트스트랩 B-8과 muse-local-setup-log/GenDocs/Agent/local-connection-log.ko.md의 Rider 클라이언트 실행 절에 있으며, 여기서 다시 복사하지 않습니다.
Signal folder 설정이 바뀌면 위치도 바뀌므로, 확인 폴더에 없으면 파일명 패턴으로 찾고 찾은 절대 경로를 보고합니다.

<!-- h:fabf36 -->
## 공통 문서 규칙

- muse-local-setup-log/AGENTS.ko.md가 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더의 공통 문서 규칙 원본입니다.
- 권한 위계와 충돌 시 우선순위는 muse-local-setup-log/AGENTS.ko.md의 규칙 권한 위계 절을 따릅니다.

문서 역할은 다음과 같이 나눕니다.
같은 내용을 두 문서에 적지 않고, 원본 문서 하나에만 적고 나머지는 링크합니다.

| 문서                                                                                        | 담을 것                                                                              | 담지 않을 것                                     | 편집 주체                                                              |
| ------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------ | ---------------------------------------------------------------------- |
| Muse 홈 폴더의 `~/MEMORY.md`                                                                | 매 대화 가장 먼저 실리는 읽기 강제 관문과, 문서를 읽기 전부터 지켜야 하는 한 줄 규칙 | 절차 상세, 주제 설명, 작업 상태                  | 에이전트, muse-local-setup-log/GenDocs/Agent/memory.ko.md 코드 블록과 동기화 |
| Muse 홈 폴더의 `~/SOUL.md`                                                                  | 성격과 말투                                                                          | 작업 규칙, 사실, 절차                            | 에이전트, muse-local-setup-log/GenDocs/Agent/soul.ko.md 코드 블록과 동기화   |
| 작업할 로컬 폴더 루트의 `checkpoint.md`                                                  | 진행 중인 작업의 현재 상태와 다음 할 일                                              | 오래가는 규칙, 끝난 작업 기록                    | 에이전트, 작업이 끝나면 삭제하고 git에 add하지 않음                    |
| 각 로컬 폴더 루트의 `README.ko.md`와 `README.md`                                            | 사용자용 소개와 전체 문서 목록                                                       | 에이전트 규칙, 절차, 체크리스트 항목             | 에이전트, 한국어 원본 뒤 영어 동기화                                   |
| 각 로컬 폴더 루트의 `AGENTS.ko.md`와 `AGENTS.md`                                            | 에이전트용 진입점, 읽기 순서, 권한 위계, 구조와 작업 경계                            | 사용자용 소개, 주제별 상세 절차, 체크리스트 항목 | 에이전트, 한국어 원본 뒤 영어 동기화                                   |
| 각 로컬 폴더의 `GenDocs/` 주제 문서                                                         | 단일 주제의 설명, 기록, 절차                                                         | 다른 주제, 규칙 원본의 복사본                    | 에이전트, 확인한 사실만 기록                                           |
| 각 로컬 폴더의 `GenDocs/Agent/verification.ko.md`와 `GenDocs/Agent/verification.md`         | 검증 절차와 그 결과의 해석                                                           | 커밋 전 항목 목록, 문제 원인과 우회              | 에이전트, 실제 검증 뒤 갱신                                            |
| 각 로컬 폴더의 `GenDocs/Agent/verification-checklist.ko.md`와 `GenDocs/Agent/verification-checklist.md` | 커밋 전에 확인할 항목                                                                | 작업 규칙, 검증 절차의 상세 설명                 | 에이전트, 한국어 원본 뒤 영어 동기화                                   |
| 각 로컬 폴더의 `GenDocs/Agent/troubleshooting/` 문서                                            | 확인된 문제의 원인과 우회 방법                                                       | 일반 사용법, 업데이트 기준, 변환 범위            | 에이전트, 재현하거나 확인한 문제만 기록                                |
| 각 로컬 폴더의 `GenDocs/Agent/upstream-log.ko.md`와 `GenDocs/Agent/upstream-log.md`         | upstream 반영 여부와 그 이유                                                         | upstream 코드 설명, 결정 전 반영 계획            | 에이전트, 반영 결정이 난 뒤 기록                                       |
| muse-local-setup-log/GenDocs/Agent/work-rules.ko.md와 muse-local-setup-log/GenDocs/Agent/work-rules.md  | 모든 저장소의 최상위 실행·검증·보고 규칙                                             | 사용자용 소개, 저장소 고유 규칙                  | 에이전트, 최상위 규칙이 바뀔 때만 수정                                 |

- muse-local-setup-log/AGENTS.ko.md의 문서 역할 표는 문서가 있을 때의 역할 구분입니다.
- WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더 모두에 모든 종류의 문서가 있는 것은 아닙니다.
- 예를 들어 muse-local-setup-log 로컬 폴더에는 `GenDocs/Agent/verification.ko.md`와 `GenDocs/Agent/upstream-log.ko.md`가 없습니다.
- 관련 Markdown 문서에는 `> 이 프로젝트는 100% AI가 만들었습니다.` 문구를 넣습니다.
- 모든 관리 문서에는 AI 문구 다음에 대상을 명시합니다.
- 사용자용 문서는 `> 대상: 사용자용 문서입니다.`로, 에이전트용 문서는 `> 대상: 에이전트용 문서입니다.`로 적습니다.
- 영어판은 `> Audience: this document is for users.` 또는 `> Audience: this document is for agents.`로 적습니다.
- 한 문서는 사용자용과 에이전트용 중 하나를 주 대상으로 정합니다.
- 다른 대상이 참조할 내용은 원본 문서 링크로만 가리키고 복사하지 않습니다.
- MCP `tools/list`로 얻을 수 있는 도구별 사용법, 호출 예시, 인자 설명은 문서에 복사하지 않습니다.
  MCP `tools/list`의 도구 설명과 인자 스키마가 원본입니다.
  예외는 연결을 세우기 전이라 `tools/list`를 부를 수 없는 단계의 최소 호출 형태와, 프로젝트 고유 판단에 필요한 값의 이름뿐입니다.
  예외로 적은 호출 형태도 실제 도구 설명과 다르면 실제 설명을 우선하고 문서를 고칩니다.
  문서에는 왜 만들었는지, 경계, 읽기 순서, 권한 위계, 복구 절차, 프로젝트 고유 판단과 검증 절차를 남깁니다.
- 한국어 문서가 원본입니다.
- `AGENTS.ko.md`가 원본이고 `AGENTS.md`는 영어판입니다.
- `AGENTS.ko.md`와 `AGENTS.md`는 항상 저장소 루트에 둡니다.
- 한국어 문서와 영어 문서는 맨 위에 서로 링크합니다.
- 제목, 언어 링크, AI 문구 사이에는 빈 줄을 둡니다.
- 한국어 문서를 다듬은 뒤 영어 문서를 같은 내용으로 맞춥니다.
- 영어판을 나중에 만들겠다고 미루지 않습니다.
- 사용자가 한국어 문서를 직접 수정 중이면 파일에 쓰지 말고 제안 문장을 채팅에 적습니다.
- 줄바꿈은 문장이 끝난 뒤 합니다.
- 긴 문장은 문장 중간에서 끊지 말고 별도 문장으로 나눕니다.
- 한 줄에 두 문장을 적지 않습니다.
- 표는 셀 너비를 맞춰 파이프가 정렬되게 적습니다.
- 상대 링크와 제목 앵커는 실제로 존재하는 대상을 가리켜야 합니다.
- 경로, 포트, 주소 같은 값은 하드코딩하지 않습니다.
- 실제 값을 가져오거나 사용자가 바꿀 수 있는 기본값으로 둡니다.
- 이 PC의 실제 위치나 현재 기본값을 기록할 때는 그 범위와 확인 방법을 함께 적습니다.
- 복사해서 쓸 표와 문장은 채팅 표가 아니라 파일로 전달합니다.
- 목록을 모두 출력하라고 하면 `등`으로 줄이지 않습니다.
- 생성·주제 문서는 모든 프로젝트에서 `GenDocs/`에 둡니다.
- 문제 해결 문서는 작업할 로컬 폴더의 `GenDocs/Agent/troubleshooting/` 아래에 둡니다.
- 각 로컬 폴더 루트의 `AGENTS.ko.md`에는 각 로컬 폴더의 실제 `GenDocs/` 위치를 적습니다.
- 문서 등록용 `.slnx` 솔루션 파일에서는 문서를 실제 경로와 같은 폴더 아래에 등록합니다.
- 예를 들어 `GenDocs/` 문서는 `/GenDocs/`에 둡니다.
- 모든 문서를 `/Solution Items/` 아래에 몰아넣지 않습니다.
- 그러면 Rider가 실제 폴더를 숨기고 파일명만 평면으로 표시합니다.
- 로컬 폴더 루트의 문서는 문서 등록용 `.slnx` 솔루션 파일의 `/Solution Items/` 아래에 둘 수 있습니다.
- 검증 체크리스트 항목은 각 로컬 폴더 루트의 `AGENTS.ko.md` 본문에 나열하지 않습니다.
- 검증 체크리스트는 각 로컬 폴더의 `GenDocs/Agent/verification-checklist.ko.md`로 분리하고, 각 로컬 폴더 루트의 `AGENTS.ko.md`에는 `GenDocs/Agent/verification-checklist.ko.md` 링크만 둡니다.
- 검증 체크리스트 항목을 고칠 때는 `GenDocs/Agent/verification-checklist.ko.md`를 먼저 고치고 `GenDocs/Agent/verification-checklist.md`를 맞춥니다.
- 관리 문서의 원본은 `order`와 해시 키 `sections`로 이루어진 절 해시 JSON(`*.hash.json`)이고, 마크다운은 거기서 출력(render)되며 제목 앞줄 `<!-- h:해시 -->` 주석이 절 해시를 표시합니다.
  마크다운을 고친 뒤에는 HashId 도구로 `convert`해 JSON 원본을 맞추고 등록 파일 `update`와 `check`를 실행하며, 상세는 [해시 ID 도구](GenDocs/Agent/hash-id.ko.md)를 따릅니다.
  soul/memory 템플릿의 복사 코드 블록 안은 해시 표기로 오염시키지 않습니다.
- 상태 확인 폴링 간격 같은 공통 작업 규칙은 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md와 muse-local-setup-log/GenDocs/Agent/work-rules.md에 둡니다.
- WindowsMcpCs, rider-mcp-bridge, Unreal-Notes 로컬 폴더의 문서는 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 규칙을 복사하지 않고 링크합니다.

<!-- h:1b5155 -->
## 저장소 위치

아래 표의 로컬 경로는 2026-12-18에 현재 PC에서 확인한 각 저장소 루트 위치이며, 규칙이 아니라 날짜 있는 확인 값입니다.
루트 절대 경로의 원본은 이 표 하나입니다.
muse-local-setup-log/GenDocs/Agent/memory.ko.md 관문의 muse-local-setup-log 루트 값은 문서를 읽기 전 진입을 위한 의도적 복사본이며, 이 표와 다르면 이 표를 우선하고 복사본을 고칩니다.
`hash-registry/config.json`과 `linked-solutions.txt`의 상대 경로는 도구가 읽는 기계용 복사본이며, 루트가 바뀌면 이 표와 함께 맞춥니다.
다른 문서에는 루트 절대 경로를 새로 복사하지 않고 이 표를 링크합니다.
문서 안 다른 경로는 이 루트 기준 상대 경로로 읽습니다.
다른 Windows PC에서는 실제 경로를 확인합니다.
사용하기 전에는 표의 로컬 경로와 각 로컬 경로 루트의 `AGENTS.ko.md`가 실제로 있는지 확인합니다.
`Unreal-Notes`만 주 계정 폴더 아래에 있으므로 제한 계정 `muse`의 접근 범위가 다를 수 있습니다.
표의 `AGENTS.ko.md` 링크는 GitHub 주소이며, 로컬 폴더가 읽히면 그 링크를 열지 않고 로컬 경로 루트의 `AGENTS.ko.md`를 읽습니다.
표의 경로에 폴더가 없거나 실제 루트가 다르면, 네 폴더 모두 파일명 검색으로 찾은 루트 `AGENTS.ko.md`의 제목과 링크가 해당 저장소와 맞는지로 확인하고, 하나로 정해지지 않으면 추측하지 말고 보고합니다.

| 저장소                    | 로컬 경로                                                      | AGENTS.ko.md                                                                               | GitHub                                                                                |
| ---------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------- |
| WindowsMcpCs           | `C:\Users\Muse\Desktop\Muse Work\WindowsMcpCs`            | [AGENTS.ko.md](https://github.com/ChewyTofu/WindowsMcpCs/blob/main/AGENTS.ko.md)            | [ChewyTofu/WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs)                     |
| rider-mcp-bridge       | `C:\Users\Muse\Desktop\Muse Work\rider-mcp-bridge`         | [AGENTS.ko.md](https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/AGENTS.ko.md)       | [ChewyTofu/rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)           |
| muse-local-setup-log   | `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`     | [AGENTS.ko.md](https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md)   | [ChewyTofu/muse-local-setup-log](https://github.com/ChewyTofu/muse-local-setup-log)   |
| Unreal-Notes           | `C:\Users\chewy_tofu\Desktop\Unreal-Notes`                 | [AGENTS.ko.md](https://github.com/ChewyTofu/Unreal-Notes/blob/main/AGENTS.ko.md)           | [ChewyTofu/Unreal-Notes](https://github.com/ChewyTofu/Unreal-Notes)                   |

<!-- h:49f00c -->
## 구조

- `README.ko.md`와 `README.md`는 저장소 루트에 둡니다.
- muse-local-setup-log 로컬 폴더는 포크가 아니므로 muse-local-setup-log/README.ko.md와 muse-local-setup-log/README.md는 muse-local-setup-log 로컬 폴더 루트에 둡니다.
- muse-local-setup-log 로컬 폴더의 생성 문서 위치는 muse-local-setup-log/GenDocs/입니다.
- muse-local-setup-log 로컬 폴더에 새 Markdown 문서를 만들면 muse-local-setup-log/README.ko.md 링크와 muse-local-setup-log/muse-local-setup-log.slnx 등록을 함께 추가합니다.
- muse-local-setup-log 로컬 폴더의 문서를 옮기거나 이름을 바꾸면 muse-local-setup-log/README.ko.md, 문서 상호 링크, muse-local-setup-log/muse-local-setup-log.slnx 경로를 모두 고칩니다.
- 오래된 파일명과 링크가 남았는지 전체 문서에서 검색합니다.

muse-local-setup-log 로컬 폴더의 현재 구성은 다음과 같습니다.
아래 목록은 2026-12-17 확인 기준이며, 실제 폴더 목록과 다르면 실제 폴더를 우선하고 이 목록을 고칩니다.

```text
AGENTS.ko.md / AGENTS.md
  공통 문서 규칙 원본과 muse-local-setup-log 로컬 폴더의 구조와 작업 경계입니다.
README.ko.md / README.md
  저장소 소개와 전체 문서 목록입니다.
*.ko.hash.json / *.hash.json
  각 마크다운 문서 쌍의 절 해시 JSON 원본입니다. 마크다운은 여기서 출력(render)됩니다.
GenDocs/Agent/local-connection-log.ko.md / .md
  Tailscale, 제한 계정 Windows MCP, Rider MCP 연결 기록입니다.
GenDocs/User/muse-tools-log.ko.md / .md
  2026-12-15에 확인한 Muse 도구 함수와 네임스페이스 목록입니다.
GenDocs/User/muse-connectors-log.ko.md / .md
  2026-12-15에 확인한 시스템 앱 커넥터 목록과 가격 분류입니다.
  사용자 지정 커넥터는 이 목록에 넣지 않습니다.
GenDocs/Agent/work-rules.ko.md / .md
  에이전트용 최상위 실행·검증·보고 규칙입니다.
GenDocs/Agent/soul.ko.md / .md
  Muse 홈 폴더의 ~/SOUL.md에 복사할 성격·말투 템플릿과 작성 규칙입니다.
GenDocs/Agent/memory.ko.md / .md
  Muse 홈 폴더의 ~/MEMORY.md에 복사할 한 줄 규칙 템플릿과 작성 규칙입니다.
GenDocs/User/soul-and-memory.ko.md / .md
  SOUL과 MEMORY가 무엇인지 설명하는 사용자용 문서입니다.
GenDocs/Agent/hash-id.ko.md / .md
  에이전트용 문서 절 해시 표기와 등록 파일, 도구 사용 순서입니다.
GenDocs/Agent/verification-checklist.ko.md / .md
  커밋 전에 확인할 항목만 둡니다.
GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md / .md
  Rider Markdown 검사와 MCP 검사 결과의 차이입니다.
muse-local-setup-log.slnx
  Rider에서 Markdown 문서를 검사하기 위한 솔루션 등록입니다.
linked-solutions.txt
  이 솔루션을 열면 rider-mcp-bridge 플러그인이 함께 여는 다른 솔루션 목록입니다. 경로는 이 폴더 기준 상대 경로입니다.
hash-registry/
  해시 등록 파일을 저장소별, 대상별로 둡니다. 해시 도구 원본은 WindowsMcpCs의 `src/HashId` 모듈입니다.
.gitignore
  `.idea/` 등 Rider와 .NET 부산물을 제외합니다.
.gitattributes
  네 로컬 폴더 공통 줄바꿈 정책입니다. 텍스트 파일은 LF로 고정합니다.
```

- `.idea/`는 Rider가 만드는 로컬 설정이며 커밋하지 않습니다.
- 도구 로그와 커넥터 카탈로그는 날짜가 있는 스냅샷입니다.
- 일부만 새 값으로 바꾸지 않습니다.
- 갱신할 때는 확인 날짜, 전체 개수, 그룹별 개수, 가격 분류 기준을 한국어판과 영어판에서 함께 맞춥니다.
- 도구 로그의 출처는 확인 당시 메인 대화 맥락의 도구 목록입니다.
- 커넥터 카탈로그의 출처는 확인 당시 시스템 커넥터 문서 폴더입니다.
- 출처를 다시 확인할 수 없으면 날짜와 개수를 현재 값처럼 바꾸지 않습니다.

<!-- h:30c23d -->
## Rider와 MCP

- Markdown 검사는 `lint_files` 등의 빈 결과만으로 판단하지 않습니다.
- 확인된 문제의 원인과 우회는 [Rider 문제 해결](GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md)을 따릅니다.
- muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md는 Rider나 MCP 도구의 동작이 설명과 다르게 확인됐거나, 원인과 우회를 새로 확인했거나, 기존 우회가 바뀌었을 때만 업데이트합니다.
- 일회성 오류나 확인하지 않은 추측은 muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md에 적지 않습니다.
- 실제 계정, 인스턴스, 프로젝트를 구분해 확인합니다.
- 확인한 범위와 확인하지 않은 범위를 나눠 보고합니다.
- Rider를 실제로 열지 않았으면 Rider 검사를 했다고 말하지 않습니다.

<!-- h:ca8b45 -->
## 검증·보고·실패 보고

검증과 보고의 원본은 [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 검증과 보고 절](GenDocs/Agent/work-rules.ko.md#검증과-보고)입니다.
실패한 도구와 단계, 건너뛴 단계, 확인하지 못한 범위를 숨기지 않는 규칙도 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 검증과 보고 절에 있습니다.
커밋 전 항목은 [muse-local-setup-log/GenDocs/Agent/verification-checklist.ko.md](GenDocs/Agent/verification-checklist.ko.md)에만 적고 muse-local-setup-log/AGENTS.ko.md에 중복해 나열하지 않습니다.
확인된 Rider 문제의 원인과 우회는 [muse-local-setup-log/GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md](GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md)에만 적습니다.

<!-- h:befa7e -->
## Git

muse-local-setup-log/AGENTS.ko.md의 Git 절이 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더의 공통 git 규칙입니다.
권한 위계는 muse-local-setup-log/AGENTS.ko.md의 규칙 권한 위계 절을 따릅니다.

- 비밀값을 문서, 채팅, 로그에 넣지 않습니다.
- 커밋 전에 상대 링크와 `.slnx` 경로가 실제로 존재하는지 확인합니다.
- 작업할 로컬 폴더 소유자와 git을 실행하는 Windows 계정이 다르면 `dubious ownership` 오류가 날 수 있습니다.
  `dubious ownership`은 git이 저장소 소유자가 실행 계정과 달라 안전하지 않다고 막는 오류입니다.
  amend는 이미 만든 커밋을 고쳐 다시 쓰는 것입니다.
  upstream은 포크가 가져온 원래 저장소입니다.
- `dubious ownership` 오류가 나면 전역 git 설정을 바꾸지 말고 명령마다 `git -c safe.directory="<작업할 로컬 폴더의 절대 경로>"`를 붙입니다.
  경로에 공백이 있어도 끊기지 않게 값을 따옴표로 감싸고, 상태 확인은 `git -c safe.directory="<작업할 로컬 폴더의 절대 경로>" -C "<작업할 로컬 폴더의 절대 경로>" status` 전체 형태로 실행합니다.
- 커밋 전에 작성자 이름과 이메일이 설정되어 있는지 확인합니다.
- 신원이 없으면 전역 설정을 바꾸지 말고 커밋 명령에만 `-c user.name=Muse -c user.email=muse@localhost`를 붙입니다.
  최근 커밋의 작성자는 `Muse <muse@localhost>`입니다.
- 전역 git 설정을 임의로 바꾸지 않습니다.
- 줄바꿈 정책의 원본은 각 로컬 폴더 루트의 `.gitattributes`입니다.
  텍스트 파일은 저장소와 작업 트리 모두 LF로 고정하고, `.bat`과 `.cmd`만 CRLF로 두며, 바이너리 파일은 변환하지 않습니다.
  줄바꿈을 `core.autocrlf` 같은 개인 git 설정에 맡기지 않습니다.
- 이미 원격에 올라간 커밋을 amend하면 원격과 갈라져 강제 push가 필요해집니다.
- amend는 지시가 있을 때만 하고, 그 결과를 보고합니다.
- push는 사용자가 확인한 뒤 직접 합니다.
- 커밋할 파일은 명시적으로 add합니다.
- 문서 커밋에 `git add -A`를 쓰지 않습니다.
- 작업 중인 다른 변경이 함께 커밋되지 않았는지 커밋 전에 `git status`와 diff로 확인합니다.
- 커밋 뒤에는 해시와 원격보다 앞선·뒤진 커밋 수, push 여부를 확인해 보고합니다.
- ahead/behind 숫자는 확인한 시점의 값입니다.
- push 명령을 안내할 때는 그 시점에 다시 확인합니다.

<!-- h:0ea5de -->
## 미결

- 프로젝트 맞춤법 사전 도입은 사용자가 아직 결정하지 않았습니다.
  Rider Problems의 맞춤법 경고는 `slnx`, `tailnet` 같은 기술 용어 오탐입니다.
  프로젝트 사전을 커밋하려면 네 로컬 폴더의 `.gitignore`가 무시하는 `.idea/`에 예외를 둬야 하므로, 결정 전에는 `.gitignore`를 바꾸거나 사전을 커밋하지 않습니다.

네 로컬 폴더 전체 미결은 각 로컬 폴더 루트 `AGENTS.ko.md`의 미결 절이 원본이며, 현재 목록은 다음과 같습니다.
- muse-local-setup-log: 프로젝트 맞춤법 사전 도입 (위 항목)
- WindowsMcpCs: 미결 없음
- rider-mcp-bridge: 옛 태그와 릴리스 정리, 미등록 액션 삭제 여부
- Unreal-Notes: 미결 없음
결정이 내려졌을 때 미결을 지우고 반영하는 절차와 보고 방법은 [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 미결 관리 절](GenDocs/Agent/work-rules.ko.md#미결-관리)을 따릅니다.
이 목록이 각 폴더 원본과 다르면 각 폴더 원본을 우선하고 이 목록을 고칩니다.
