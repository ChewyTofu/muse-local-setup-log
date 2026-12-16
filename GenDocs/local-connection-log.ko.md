# Muse를 로컬 PC에 연결하기

[English](local-connection-log.md)

> 이 프로젝트는 100% AI가 만들었습니다.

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

auth key를 발급하여 에이전트에게 제공합니다.
기본 위치인 사용자 폴더의 `.windows-mcp\config.toml`에 저장됩니다.
재발급은 `--force`를 붙이며, 키를 바꾸면 에이전트 쪽 연결 키도 보안 입력으로 다시 맞춰야 합니다.
채팅에 키를 적지 마세요.

```cmd
windows-mcp auth
windows-mcp auth --force
```

서버 기본값은 `streamable-http`, host `0.0.0.0`, 포트 8000입니다.
host에 따옴표를 넣으면 시작에 실패하고, `localhost`로 두면 Tailscale 경유 접속이 Host 검사에 막힐 수 있습니다.

현재 권한은 `도구.모드` leaf 규칙만 씁니다.
새 config에는 안전 프리셋 `Default`가 들어 있습니다.
이를 상속한 활성 모드 `Development`는 모든 `FileSystem.*` leaf를 `allow`로 둡니다.
명령 실행 권한은 하나로 통합되어 있습니다.
`Terminal.start`와 `Terminal.send`는 `PowerShell` 규칙을 따릅니다.
`Terminal.read`, `Terminal.status`, `Terminal.list`, `Terminal.close`는 별도 leaf 규칙을 따릅니다.
`Development`의 기본값에서는 명령 실행도 `allow`입니다.
실제 config 파일에 옛 `Terminal.start`·`Terminal.send` 규칙이 남아 있을 수 있습니다.
그 규칙은 config GUI에서 저장할 때 합쳐집니다.

2026-12-16 기준으로 다음 기능이 추가되어 있습니다.

- `Batch`는 여러 도구 호출을 순서대로 실행합니다.
  기본값에서는 첫 실패에서 멈추고, `expect`로 결과를 검사할 수 있습니다.
  `timeout_seconds`로 전체 시간을 제한할 수 있습니다.
  하위 호출마다 인가가 따로 적용됩니다.
- `Terminal`은 cmd나 PowerShell 세션을 서버가 잡고 있는 지속 터미널입니다.
  `start`, `send`, `read`, `status`, `list`, `close`로 조작합니다.
  작업 폴더와 환경 변수가 호출 사이에 유지됩니다.
- 같은 서버와 포트의 `/files`로 바이너리 파일을 주고받습니다.
  별도 전송 서버는 필요하지 않습니다.
- 서버 콘솔 도구와 파일 로그가 있어 서버 쪽 기록을 확인할 수 있습니다.
- `Screenshot`은 창을 지정하면 가려진 창도 그 창만 캡처합니다.
  최소화된 창은 서버 콘솔에 로그를 남기며 오류를 반환합니다.
  큰 창 핸들에서 나던 `OverflowError`는 Win32 포인터 크기 타입을 선언해 고쳤습니다.
  작은 핸들 창 캡처는 실제 서버에서 확인했습니다.
  2^31을 넘는 핸들은 단위 테스트로만 확인했습니다.

이후 사용법은 [Windows-MCP](https://github.com/ChewyTofu/Windows-MCP)를 참고하세요.

## Rider 연결

[rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) 플러그인을 사용합니다.

Rider는 `Muse` 계정으로 실행합니다.

```cmd
runas /user:Muse "rider64.exe"
```

`rider64.exe`의 실제 경로는 Rider 설치 위치에 따라 다르므로 실행 전에 확인합니다.
Rider 프로필은 계정별로 분리되므로 플러그인 설치와 관련 설정은 해당 계정에서 다시 해야 합니다.

2026-12-16 기준으로 플러그인은 0.3.7까지 나왔습니다.
프로젝트별 빌드 진단을 조회할 수 있습니다.
솔루션 구성과 타깃 플랫폼 목록을 조회하고 활성 드롭다운을 교체할 수 있습니다.
실행 구성 목록을 조회하고 선택할 수 있습니다.
단독 호출과 `batch_call` 진행은 MCP Bridge tool window의 `MCP Log` 탭에 남습니다.
내장 `build_solution_start`에는 구성 인자가 없으므로 빌드 전에 구성을 교체합니다.
`batch_call`은 내장 도구를 순서대로 부르고, 기본값에서는 첫 실패에서 멈춥니다.
`expect` 검사와 전체 시간 제한도 쓸 수 있습니다.
두 Rider 인스턴스는 인스턴스별 상태 파일로 구분합니다.
내부 MCP 엔드포인트는 하드코딩하지 않고 Rider에서 가져옵니다.
자세한 사용법은 [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)를 참고하세요.
