# Muse를 로컬 PC에 연결하기

[English](local-connection-log.md)

> 이 프로젝트는 100% AI가 만들었습니다.

[Muse](https://muse.ai)(Meta의 개인 AI 에이전트)를 개발 협업을 위해 로컬 Windows PC에 연결한 기록입니다.
아래 명령의 포트와 실행 파일 이름은 이 PC에서 확인한 현재 값입니다.
다른 PC나 이후 버전에서는 실제 config와 설치 경로를 먼저 확인합니다.

## 개요

Muse는 자체 VM에서 실행됩니다. 로컬 PC에서 작업할 수 있게 세 가지 연결을 구성했습니다.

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

auth key를 발급하여 에이전트에게 제공합니다. 기본 위치인 사용자 폴더의 `.windows-mcp\config.toml`에 저장됩니다.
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
`Screenshot`은 창을 지정하면 가려진 창도 그 창만 캡처합니다.
최소화된 창은 서버 콘솔에 로그를 남기며 오류를 반환합니다.

이후 사용법은 [Windows-MCP](https://github.com/ChewyTofu/Windows-MCP)를 참고하세요.

## Rider 연결

[rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) 플러그인을 사용합니다.

Rider는 `Muse` 계정으로 실행합니다.

```cmd
runas /user:Muse "rider64.exe"
```

`rider64.exe`의 실제 경로는 Rider 설치 위치에 따라 다르므로 실행 전에 확인합니다.
Rider 프로필은 계정별로 분리되므로 플러그인 설치와 관련 설정은 해당 계정에서 다시 해야 합니다.
