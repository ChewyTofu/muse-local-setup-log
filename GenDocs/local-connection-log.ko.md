# Muse를 로컬 PC에 연결하기

[English](local-connection-log.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 에이전트용 문서입니다.

[Muse](https://muse.ai)(Meta의 개인 AI 에이전트)를 개발 협업을 위해 로컬 Windows PC에 연결한 기록입니다.
아래 명령의 포트와 실행 파일 이름은 이 PC에서 확인한 현재 값입니다.
다른 PC나 이후 버전에서는 실제 config와 설치 경로를 먼저 확인합니다.

## 개요

Muse는 자체 VM에서 실행됩니다.
로컬 PC에서 작업할 수 있게 세 가지 연결을 구성했습니다.

1. **Tailscale** — Muse 내장 Tailscale 커넥터가 VM을 사용자의 tailnet에 연결합니다.
   그래서 공개 인터넷에 아무것도 노출하지 않고 PC의 서비스에 접근할 수 있습니다.
2. **Windows MCP** — [Windows-MCP](https://github.com/ChewyTofu/Windows-MCP)가 PC에서 실행되며 Muse에 데스크톱 도구를 제공합니다.
   Tailscale Serve를 통해 HTTPS로 노출됩니다.
3. **Rider MCP** — JetBrains Rider 내장 MCP Server를 [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)로 확장했습니다.
   빌드 진단과 외부 중계를 제공합니다.

## 제한 권한으로 실행하는 Windows MCP

Windows MCP는 임의의 명령을 실행할 수 있으므로 주 사용자 계정으로 실행하지 않습니다.

관리자 권한이 없는 Windows 계정 `Muse`를 만들었습니다.
**Settings → Accounts → Other users**에서 Microsoft 계정 없이 사용자를 추가하면 됩니다.

`Muse` 계정의 접근 범위는 폴더 ACL로 제어합니다.

### 유용한 명령

계정과 그룹 확인:

```cmd
net user
net user Muse
net localgroup Administrators
whoami
```

`Muse` 계정으로 터미널 열기:

```cmd
runas /user:Muse cmd
```

Windows MCP 시작:

```cmd
windows-mcp.exe serve
```

주의할 점은 화면을 직접 조작하는 GUI 도구가 주 사용자로 실행 중인 앱도 조작할 수 있다는 것입니다.
그래서 예상 권한을 넘어서는 동작이 가능합니다.

Tailscale로 Windows MCP의 기본 포트를 중계합니다.
아래 8000은 현재 기본값이며, 실제 포트는 서버 config와 `tailscale serve status`로 확인합니다.

```cmd
tailscale serve --bg http://127.0.0.1:8000
tailscale serve status
```

auth key를 발급하여 보안 입력으로 에이전트 쪽 연결에 맞춥니다.
에이전트 쪽 연결은 Tailscale Serve의 HTTPS 주소를 호스트로 등록하고, auth key를 bearer 헤더로 보내는 방식입니다.
Serve 주소는 `tailscale serve status`로 확인하며, 키 값은 문서와 채팅에 적지 않습니다.
등록한 뒤에는 도구 목록 조회로 연결을 확인합니다.
기본 위치인 사용자 폴더의 `.windows-mcp\config.toml`에 저장됩니다.
재발급은 `--force`를 붙이며, 키를 바꾸면 에이전트 쪽 연결 키도 보안 입력으로 다시 맞춰야 합니다.
채팅에 키를 적지 마세요.

```cmd
windows-mcp auth
windows-mcp auth --force
```

서버 기본값은 `streamable-http`, host `0.0.0.0`, 포트 8000입니다.
host에 따옴표를 넣으면 시작에 실패하고, `localhost`로 두면 Tailscale 경유 접속이 Host 검사에 막힐 수 있습니다.

2026-12-16 확인 기준 권한은 `도구.모드` leaf 규칙만 씁니다.
활성 모드 `Development`의 기본값에서는 명령 실행도 `allow`이므로, 실제 config의 활성 모드와 규칙을 작업 전에 확인합니다.
도구 목록, 인가 모델, 파일 전송과 터미널 사용법의 원본은 [Windows-MCP](https://github.com/ChewyTofu/Windows-MCP) 저장소 문서입니다.
이 문서에는 그 기능 목록을 복사하지 않습니다.
창 캡처에서 확인된 문제는 Windows-MCP 저장소의 [문제 해결](https://github.com/ChewyTofu/Windows-MCP/blob/main/.github/GenDocs/troubleshooting/windows-mcp.ko.md)을 따릅니다.

## Rider 연결

[rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) 플러그인을 사용합니다.

Rider는 `Muse` 계정으로 실행합니다.

```cmd
runas /user:Muse "rider64.exe"
```

`rider64.exe`의 실제 경로는 Rider 설치 위치에 따라 다르므로 실행 전에 확인합니다.
Rider 프로필은 계정별로 분리되므로 플러그인 설치와 관련 설정은 해당 계정에서 다시 해야 합니다.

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

2026-12-16 확인에서는 VM에서 tailnet 호스트 이름 `pc`와 상태 파일의 중계 포트로 `http://pc:<중계 포트>/stream`에 MCP `initialize`를 보내 연결을 확인했습니다.
호스트 이름은 이 PC의 tailnet 이름이므로, 다른 PC에서는 Tailscale 상태로 실제 이름을 확인합니다.
`initialize` 뒤에는 `notifications/initialized`를 보내고, 응답의 세션 ID를 이후 요청 헤더에 붙입니다.
연결 뒤에는 `tools/list`로 도구 목록이 오는지 확인합니다.
세션이 만료되어 404가 오면 다시 `initialize`부터 합니다.
플러그인 도구 목록과 사용법의 원본은 [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) 저장소 문서입니다.
이 문서에는 그 기능 목록과 버전을 복사하지 않습니다.
