# Muse를 로컬 PC에 연결하기

[English](local-connection-log.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 에이전트용 문서입니다.

[Muse](https://muse.ai)(Meta의 개인 AI 에이전트)를 개발 협업을 위해 로컬 Windows PC에 연결한 기록입니다.
아래 명령의 포트와 실행 파일 이름은 이 PC에서 확인한 현재 값입니다.
다른 PC나 이후 버전에서는 실제 config와 설치 경로를 먼저 확인합니다.
날짜가 붙은 문장은 확인 당시 기록이며 현재 절차가 아닙니다.
날짜 없는 명령과 절차가 현재 절차이며, 날짜 있는 기록과 다르면 실제 config와 실행 상태를 확인한 쪽을 우선합니다.

## 개요

Muse는 자체 VM에서 실행됩니다.
로컬 PC에서 작업할 수 있게 세 가지 연결을 구성했습니다.

1. **Tailscale** — Muse 내장 Tailscale 커넥터가 VM을 사용자의 tailnet에 연결합니다.
   그래서 공개 인터넷에 아무것도 노출하지 않고 PC의 서비스에 접근할 수 있습니다.
2. **Windows MCP** — [WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs) 서버가 PC에서 실행되며 Muse에 데스크톱 도구를 제공합니다.
   Windows-MCP는 연결과 서버의 이름이고, 구현 저장소는 WindowsMcpCs입니다.
   Tailscale Serve를 통해 HTTPS로 노출됩니다.
3. **Rider MCP** — JetBrains Rider 내장 MCP Server를 [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)로 확장했습니다.
   빌드 진단과 외부 중계를 제공합니다.

## 연결 전제 조건

연결은 문서만으로 재현할 수 없습니다.
아래 상태가 모두 있어야 하며, 하나라도 없으면 에이전트가 임의로 만들지 않고 무엇이 없는지 보고한 뒤 사용자 조치를 기다립니다.

1. Muse VM이 사용자의 tailnet에 가입돼 있습니다.
   가입은 Muse 내장 Tailscale 커넥터로 하며, 에이전트가 문서만으로 가입을 대신할 수 없습니다.
2. Windows-MCP 서버가 제한 계정 `muse`로 실행 중입니다.
   서버 시작과 재시작은 사용자 몫입니다.
3. Tailscale Serve가 Windows-MCP 포트를 HTTPS로 중계하고 있습니다.
   Serve 설정은 주 계정 터미널에서 합니다.
4. 에이전트 쪽 커넥터에 Serve 주소와 auth key가 보안 입력으로 등록돼 있습니다.
   auth key 값은 문서에 적지 않으므로, 키가 없거나 어긋나면 보안 입력으로 다시 등록해야 합니다.
5. Rider 작업이 필요하면 Rider가 제한 계정 `muse`로 실행 중이고 rider-mcp-bridge 플러그인이 설치돼 있습니다.
   플러그인 설치는 사용자 몫입니다.

위 전제가 갖춰진 뒤의 확인과 복구 순서는 아래 절을 따릅니다.

## 연결 자체가 없을 때

연결 자체가 없으면 PC 쪽 상태를 에이전트가 대신 확인할 수 없습니다.
어느 단계에서 막혔는지 먼저 분류하고, 확인하지 못한 PC 쪽 상태는 확인한 것처럼 말하지 않습니다.

1. VM 홈 폴더 도우미나 등록된 연결이 없으면 에이전트가 문서만으로 연결을 만들 수 없습니다.
   없는 전제 조건을 적어 보고하고, Serve 주소와 auth key 등록은 사용자가 보안 입력으로 합니다.
   등록 전에는 GitHub 폴백으로 성격·말투와 읽기 관문 복사까지만 하고 PC 작업을 시작하지 않습니다.
2. tailnet 가입이나 Tailscale Serve가 꺼져 있으면 PC에 닿지 못하므로, 주 계정에서 확인하는 일은 사용자 몫입니다.
   에이전트는 닿지 못했다는 사실과 막힌 단계만 보고합니다.
3. Windows-MCP 서버가 꺼져 있으면 제한 계정 `muse`로 다시 시작하는 일은 사용자 몫입니다.
   에이전트는 임의로 서버를 시작하거나 재시작하지 않습니다.
4. 인증 오류면 키가 어긋났을 수 있으며, 재발급과 보안 입력 갱신은 사용자 몫입니다.
   키 값을 채팅이나 파일에 적지 않습니다.
5. 복구 뒤에는 도구 목록 조회와 읽기 전용 호출 하나로 확인합니다.
   로컬 문서를 복사 원본으로 확정하기 전에 muse-local-setup-log/AGENTS.ko.md A-2의 최신성 비교를 합니다.

## 제한 권한으로 실행하는 Windows MCP

Windows MCP는 임의의 명령을 실행할 수 있으므로 주 사용자 계정으로 실행하지 않습니다.

관리자 권한이 없는 Windows 계정 `muse`를 만들었습니다.
**Settings → Accounts → Other users**에서 Microsoft 계정 없이 사용자를 추가하면 됩니다.

`muse` 계정의 접근 범위는 폴더 ACL로 제어합니다.

### 유용한 명령

계정과 그룹 확인:

```cmd
net user
net user muse
net localgroup Administrators
whoami
```

`muse` 계정으로 터미널 열기:

```cmd
runas /user:muse cmd
```

Windows MCP 시작:

```cmd
windows-mcp-cs serve
```

이 명령은 제한 계정 `muse`의 터미널에서 실행합니다.
주 계정에서 실행하면 서버가 주 계정 권한으로 돌므로 안전 경계가 깨집니다.
2026-12-18 확인에서는 제한 계정 `muse`로 실행된 서버가 `windows-mcp-cs serve`로 떠 있었습니다.
실행 파일은 `muse` 계정 PATH에 등록된 WindowsMcpCs Release 빌드 폴더의 `windows-mcp-cs.exe`로 풀립니다.
PATH에 그 폴더가 없으면 명령을 찾지 못하므로, 실행 전에 `where windows-mcp-cs`로 실제 경로를 확인합니다.
서버가 떠 있으면 config의 포트에서 수신을 기다립니다.
2026-12-18 확인에서는 `0.0.0.0:8000`에서 수신 중이었습니다.

주의할 점은 화면을 직접 조작하는 GUI 도구가 주 사용자로 실행 중인 앱도 조작할 수 있다는 것입니다.
그래서 예상 권한을 넘어서는 동작이 가능합니다.

Tailscale로 Windows MCP의 기본 포트를 중계합니다.
아래 8000은 현재 기본값이며, 실제 포트는 서버 config와 `tailscale serve status`로 확인합니다.

```cmd
tailscale serve --bg http://127.0.0.1:8000
tailscale serve status
```

Tailscale은 주 계정 `chewy_tofu`로 실행 중이므로, Serve 설정과 상태 확인은 주 계정의 터미널에서 합니다.
2026-12-17 확인에서는 제한 계정 `muse`에서 `tailscale serve status`를 실행하면 주 계정이 이미 사용 중이라는 401 오류가 났습니다.
그 오류만으로 Serve가 꺼졌다고 판단하지 않습니다.

auth key를 발급하여 보안 입력으로 에이전트 쪽 연결에 맞춥니다.
에이전트 쪽 연결은 Tailscale Serve의 HTTPS 주소를 호스트로 등록하고, auth key를 bearer 헤더로 보내는 방식입니다.
Serve 주소는 `tailscale serve status`로 확인하며, 키 값은 문서와 채팅에 적지 않습니다.
등록한 뒤에는 도구 목록 조회로 연결을 확인합니다.
config는 제한 계정 폴더의 `C:\Users\Muse\.windows-mcp\config.toml`입니다.
`windows-mcp-cs auth`는 실행한 계정의 사용자 폴더 아래 `.windows-mcp\config.toml`에 저장하므로, 제한 계정 `muse`의 터미널에서 실행해야 이 config에 씁니다.
주 계정에서 실행하면 주 계정 폴더에 따로 저장되어 서버가 읽는 config와 어긋납니다.
`windows-mcp-cs serve`도 같은 이유로 제한 계정에서 실행합니다.
기본 config 위치가 실행 계정의 사용자 폴더 기준이기 때문입니다.
재발급은 `--force`를 붙이며, 키를 바꾸면 에이전트 쪽 연결 키도 보안 입력으로 다시 맞춰야 합니다.
채팅에 키를 적지 마세요.

```cmd
windows-mcp-cs auth
windows-mcp-cs auth --force
```

서버 기본값은 `streamable-http`, host `0.0.0.0`, 포트 8000입니다.
host에 따옴표를 넣으면 시작에 실패하고, `localhost`로 두면 Tailscale 경유 접속이 Host 검사에 막힐 수 있습니다.

2026-12-16 확인 기준 권한은 `도구.모드` leaf 규칙만 씁니다.
활성 모드 `Development`의 기본값에서는 명령 실행도 `allow`이므로, 실제 config의 활성 모드와 규칙을 작업 전에 확인합니다.
도구 사용법, 호출 예시, 인자 설명의 원본은 MCP `tools/list`의 도구 설명과 인자 스키마입니다.
인가 모델과 파일 전송의 경계, 왜 그렇게 만들었는지는 [WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs) 저장소 문서가 원본입니다.
이 문서에는 그 기능 목록을 복사하지 않습니다.
창 캡처에서 확인된 문제는 WindowsMcpCs 저장소의 [문제 해결](https://github.com/ChewyTofu/WindowsMcpCs/blob/main/GenDocs/troubleshooting/windows-mcp.ko.md)을 따릅니다.

### 연결이 끊겼을 때 확인 순서

도구 사용법과 호출 예시는 MCP `tools/list`가 주는 도구 설명과 인자 스키마가 원본입니다.
여기에는 연결이 끊겼을 때 무엇을 어떤 순서로 확인하는지만 적습니다.
아래 2번부터 5번까지는 PC에서 사용자가 확인하는 항목이며, 연결 자체가 없으면 에이전트가 대신 확인할 수 없습니다.

1. 에이전트 쪽에서 도구 목록(`tools/list`)을 조회하고 결과를 분류합니다.
   첫 호출 예시는 도구 목록 조회 하나이며, 응답이 오면 읽기 전용 호출 하나로 로컬 폴더 문서가 읽히는지 확인합니다.
   도구 인자는 조회한 도구 설명과 스키마를 따르고 추측하지 않습니다.
   로컬 폴더가 읽히면 최신성 비교 뒤 로컬 폴더를 원본으로 쓰고, 실패하면 GitHub 폴백으로 복사까지만 진행하고 PC 작업은 시작하지 않습니다.
   응답이 없으면 서버나 중계가 꺼진 쪽을, 인증 오류면 키가 어긋난 쪽을 먼저 봅니다.
   한 번의 조회만으로 원인을 단정하지 않습니다.
2. PC에서 Windows-MCP 서버 창이 떠 있는지 확인합니다.
   서버는 제한 계정 `muse`로 실행되며, 콘솔 로그의 마지막 줄이 단서입니다.
   서버 창이 없으면 재시작이 필요한 상태입니다.
   서버 재시작은 사용자 몫이므로, 에이전트는 재시작이 필요하다는 사실과 근거를 보고하고 임의로 재시작하지 않습니다.
3. 주 계정의 터미널에서 `tailscale serve status`로 Serve가 켜져 있는지 확인합니다.
   프록시 대상 포트가 config의 포트와 같은지도 확인합니다.
   제한 계정에서 실행한 401 오류는 Serve가 꺼졌다는 증거가 아닙니다.
4. config는 제한 계정 폴더의 `C:\Users\Muse\.windows-mcp\config.toml`입니다.
   transport, host, port, 제외 도구, 활성 모드와 auth key 존재 여부만 확인하고 키 값은 출력하지 않습니다.
   config를 통째로 다시 쓰지 않습니다.
5. 인증 오류가 계속될 때만 제한 계정의 터미널에서 키를 재발급하고, 보안 입력으로 에이전트 쪽 연결을 갱신합니다.
   키를 채팅이나 파일에 적지 않습니다.
6. 복구 뒤에는 도구 목록 조회와 읽기 전용 호출 하나로 확인합니다.
   확인한 범위와 실패한 단계를 함께 보고합니다.

## Rider 연결

[rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) 플러그인을 사용합니다.

Rider는 `muse` 계정으로 실행합니다.

```cmd
runas /user:muse "rider64.exe"
```

`rider64.exe`의 실제 경로는 Rider 설치 위치에 따라 다르므로 실행 전에 확인합니다.
Rider 프로필은 계정별로 분리되므로 플러그인 설치와 관련 설정은 해당 계정에서 다시 해야 합니다.

Rider 연결 절차는 다음 순서입니다.

1. 상태 파일을 찾습니다.
   검색 예시는 Windows-MCP `PowerShell` 도구로 `Get-ChildItem -Path "<아래 날짜 있는 기록의 확인 폴더>" -Filter "rider-mcp-bridge-*.txt" | Select-Object -ExpandProperty FullName`을 실행하는 것입니다.
   그 폴더에 없으면 작업 폴더 아래를 같은 파일명 패턴으로 다시 찾고, 찾은 절대 경로를 보고합니다.
   파일 이름은 `rider-mcp-bridge-<instance>.txt`이며, `<instance>` 부분은 계정과 프로필을 구분하는 실제 값으로 바뀝니다.
   예를 들어 제한 계정 인스턴스 파일은 `rider-mcp-bridge-muse-<8자리 해시>.txt` 형태입니다.
2. 상태 파일에서 `account=`, `pid=`, `port=`, `project=` 줄을 읽습니다.
   작업할 계정과 프로젝트가 맞는 인스턴스를 고릅니다.
   `port=stopped`이면 중계가 꺼진 상태이므로 연결을 시도하지 않고 보고합니다.
3. `pid=` 줄의 프로세스가 실제로 살아 있는지 확인합니다.
   죽은 프로세스의 상태 파일은 낡은 파일로 보고 연결에 쓰지 않습니다.
4. tailnet 호스트 이름과 `port=` 값으로 `http://<tailnet 호스트 이름>:<중계 포트>/stream`에 MCP `initialize`를 보냅니다.
   VM의 일반 네트워크로는 tailnet에 직접 닿지 않으므로, VM에서는 런타임 HTTP 프록시를 거쳐 보냅니다.
   프록시 포트 `3130`은 Muse 런타임이 정한 터널 포트이며, PC나 Rider가 정한 값이 아닙니다.
   프록시 호스트는 VM 환경 변수 `HTTPS_PROXY`에서 가져오고 포트만 `3130`으로 바꿉니다.
   `HTTPS_PROXY`가 비어 있거나 `호스트:포트` 형태가 아니면 임의로 만들지 말고, 프록시를 확인하지 못한 범위로 보고합니다.
   완성된 `initialize` 명령은 다음과 같습니다.
   `tunnel_proxy="${HTTPS_PROXY%:*}:3130"; curl --proxy "$tunnel_proxy" --fail-with-body -i -X POST -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"muse","version":"1.0"}}}' "http://<tailnet 호스트 이름>:<중계 포트>/stream"`
   처음 닿는 주소는 승인 대기가 생길 수 있습니다.
   승인 대기 표시는 명령이 응답 없이 멈춰 있고 사용자 승인 요청이 떠 있는 상태입니다.
   그 상태에서는 시간 초과로 단정하거나 같은 명령을 다시 보내지 말고, 사용자가 승인하거나 거절할 때까지 기다립니다.
   승인 대기에는 임의로 정한 시간 상한이 없으므로, 오래 걸린다는 이유만으로 포기하거나 재시도하지 않습니다.
   승인이 끝나면 멈춰 있던 명령의 응답으로 이어서 판단하고, 거절되거나 응답이 실패로 끝나면 그 결과를 보고합니다.
   `<tailnet 호스트 이름>`과 `<중계 포트>`는 실제 값으로 바꿉니다.
   호스트 이름은 VM 터미널에서 `tailscale status`를 실행해 읽습니다.
   출력의 기기 줄은 `<이름>\t<IP>` 형태입니다.
   PC 기기 줄은 등록된 Windows-MCP 연결 호스트의 첫 이름 부분과 기기 이름이 같은 줄입니다.
   등록된 연결 호스트는 VM 홈 폴더의 `~/workspace/custom-connectors/custom.windows-mcp/CONNECTOR.md`에 적힌 `api_hosts` 값에서 확인합니다.
   그 파일이나 값이 없으면 `tailscale status`의 기기 줄을 모두 보고하고 추측하지 않습니다.
   예를 들어 연결 호스트가 `<이름>.tail<...>.ts.net` 형태이면 `<이름>`과 같은 기기 줄을 고릅니다.
   그런 줄이 없거나 여럿이면 이름과 IP를 함께 보고하고 추측하지 않습니다.
   중계 포트는 상태 파일로 확인하며 하드코딩하지 않습니다.
   VM에서 그 명령을 쓸 수 없으면 호스트 이름을 추측하지 말고 확인하지 못한 범위로 보고합니다.
   요청은 HTTP POST이며 헤더는 `Content-Type: application/json`과 `Accept: application/json, text/event-stream`입니다.
   본문 예시는 `{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "muse", "version": "1.0"}}}`입니다.
   응답 헤더에 세션 식별자(`Mcp-Session-Id`)가 있으면 이후 요청 헤더에 그대로 붙입니다.
   이어서 본문 `{"jsonrpc": "2.0", "method": "notifications/initialized"}`를 같은 주소로 보냅니다.
5. `initialize`가 성공하면 같은 주소로 도구 목록을 조회해 실제로 응답하는지 확인합니다.
   도구 목록 본문 예시는 `{"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}`입니다.
   세션이 만료되거나 실패하면 기존 세션을 재사용하지 말고 4번부터 다시 연결합니다.
6. 연결이 안 되면 상태 파일이 있는지, 중계가 켜져 있는지, Rider가 어느 계정으로 실행 중인지 순서대로 확인해 보고합니다.
   플러그인 설치와 Rider 재시작은 사용자 몫이므로 에이전트가 임의로 하지 않습니다.

두 Rider 인스턴스는 인스턴스별 상태 파일 `rider-mcp-bridge-<instance>.txt`로 구분합니다.
상태 파일은 MCP Bridge tool window에서 지정한 Signal folder에 생깁니다.
2026-12-16 확인에서는 두 인스턴스의 상태 파일이 모두 `C:\Users\Muse\Desktop\Muse Work`에 있었습니다.
Signal folder 설정이 바뀌면 위치도 바뀌므로, 파일이 없으면 그 설정과 작업 폴더에서 파일명 패턴으로 찾습니다.
상태 파일의 `account=` 줄로 주 계정과 제한 계정을 구분합니다.
`pid=` 줄의 프로세스가 실제로 살아 있는지 확인합니다.
`project=` 줄은 그 인스턴스가 연 프로젝트 목록입니다.
`port=` 줄은 중계 포트이며, `port=stopped`이면 중계가 꺼져 있습니다.
중계 포트는 실행마다 달라질 수 있으므로 상태 파일에서 실제 값을 가져오고 하드코딩하지 않습니다.
내부 MCP 엔드포인트도 하드코딩하지 않고 플러그인이 Rider에서 가져옵니다.

### 날짜 있는 라이브 확인 기록

아래 기록은 확인 당시 상태이며 현재 절차가 아닙니다.

2026-12-16 확인에서는 VM에서 Tailscale 상태로 확인한 tailnet 호스트 이름과 상태 파일의 중계 포트로 MCP `initialize`를 보내 연결을 확인했습니다.
2026-12-17 라이브 확인에서는 Windows-MCP 새 도구 설명이 `tools/list`에 반영됐고 `Batch`가 동작했습니다.
화면 조작권은 바깥 호출이 끝나는 즉시 해제됐습니다.
rider-mcp-bridge 1.0.1도 라이브에서 도구 133개가 조회됐고 `batch_call`이 동작했습니다.
Windows-MCP `Terminal` visible 창도 같은 날 라이브로 확인했습니다.
`window_mode`의 `mirror`는 한 방향 표시 창이고, `interactive`는 실제 cmd.exe 창이라 사람이 직접 칠 수 있으며 에이전트 명령·출력·에러가 창과 세션 버퍼 양쪽에 떴습니다.
세션의 `whoami` 결과로 제한 계정 `muse` 실행을 확인했습니다.
시작 폴더가 `C:\Windows\System32`인 경우도 권한을 체크했습니다.
그 계정은 읽기·실행만 가능해 파일 생성이 거부됐고, 기존 시스템 파일 수정·삭제 권한이 없었습니다.

### 현재 절차로 읽을 것

호스트 이름은 이 PC의 tailnet 이름이므로, 다른 PC에서는 Tailscale 상태로 실제 이름을 확인합니다.
연결 뒤에는 도구 목록 조회로 실제로 응답하는지 확인합니다.
세션이 만료되면 기존 세션을 재사용하지 말고 처음부터 다시 연결합니다.
플러그인 도구 사용법, 호출 예시, 인자 설명의 원본은 MCP `tools/list`의 도구 설명과 인자 스키마입니다.
플러그인을 왜 만들었는지와 경계, 복구 절차는 [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) 저장소 문서가 원본입니다.
위 날짜 있는 라이브 확인은 연결이 동작했다는 기록이며, 기능 목록의 원본은 각 저장소 문서입니다.
