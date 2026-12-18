<!-- h:7f9346 -->
# Muse를 로컬 PC에 연결하기

[English](local-connection-log.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 에이전트용 문서입니다.

[Muse](https://muse.ai)(Meta의 개인 AI 에이전트)가 로컬 Windows PC에서
작업할 때 쓰는 연결과, 그 연결을 호출하는 두 클라이언트의 실행법입니다.
호스트, 포트, 상태 파일 위치는 실행할 때마다 실제 값으로 확인합니다.
이 문서의 자리표시자를 그대로 쓰거나 값을 하드코딩하지 않습니다.

연결은 세 부분입니다.

1. **Tailscale** — Muse VM이 사용자의 tailnet에 가입해 공개 인터넷에
   노출하지 않고 PC의 서비스에 닿습니다.
2. **Windows MCP** — [WindowsMcpCs](https://github.com/ChewyTofu/WindowsMcpCs)
   서버가 제한 Windows 계정 `muse`로 실행되며 데스크톱 도구를 제공합니다.
   Tailscale Serve가 그 포트를 HTTPS로 중계합니다.
3. **Rider MCP** — Rider 내장 MCP Server를
   [rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge)가 확장하고,
   릴레이 프록시가 외부 요청을 Rider의 로컬 엔드포인트로 전달합니다.

호출 경로는 두 가지이며 서로 다릅니다.
VM 쪽 에이전트의 승인된 경로는 등록된 연결 `custom.windows-mcp`와
VM 도우미 `~/workspace/custom-connectors/custom.windows-mcp/bin/client.py`입니다.
그 진입 순서는 [muse-local-setup-log/AGENTS.ko.md](../../AGENTS.ko.md)의 부트스트랩 A-1을 따릅니다.
아래 두 C# 클라이언트는 각 저장소에서 빌드해 실행하는 별도 경로입니다.
`WindowsMcpClient` 자격 증명 기본 경로는 클라이언트 설정 파일의 토큰이며,
그 설정은 사용자 몫입니다. Muse 안에서는 추가 경로로 커넥터 대리 문자열을
받는 모드도 쓸 수 있습니다. 서버 config에서 키를 꺼내 이 클라이언트에 넣지 않습니다.
도구별 인자와 호출 예시의 원본은 VM 도우미와 각 클라이언트의 `list-tools`가 주는
도구 설명과 `inputSchema`이며, 이 문서에 복사하지 않습니다.

<!-- h:77eefd -->
## 전제 조건

아래 상태가 없으면 에이전트가 임의로 만들지 않고, 무엇이 없는지 보고한 뒤
사용자 조치를 기다립니다.

1. Muse VM이 사용자의 tailnet에 가입돼 있습니다.
2. Windows-MCP 서버가 제한 계정 `muse`로 실행 중이고, Tailscale Serve가
   그 포트를 HTTPS로 중계하고 있습니다.
   서버 시작·재시작과 Serve 설정은 사용자 몫입니다.
3. 에이전트 쪽에 Serve 주소와 auth key가 보안 입력으로 등록돼 있습니다.
   키 값은 문서, 채팅, 파일에 적지 않습니다.
4. Rider 작업이 필요하면 Rider가 제한 계정 `muse`로 실행 중이고
   rider-mcp-bridge 플러그인이 설치돼 있으며, 프로젝트가 열려 있습니다.
   플러그인 설치와 Rider 재시작은 사용자 몫입니다.

Windows MCP는 임의의 명령을 실행할 수 있으므로 주 사용자 계정으로
실행하지 않습니다.
`muse` 계정의 접근 범위는 폴더 ACL이 바깥 경계입니다.
config는 제한 계정 홈 아래 `.windows-mcp\config.toml`이며, 2026-12-18 확인 경로는 `C:\Users\Muse\.windows-mcp\config.toml`입니다.
다른 PC나 다른 계정에서는 실제 홈 폴더를 먼저 확인합니다.
서버와 `windows-mcp-cs auth`는 제한 계정 터미널에서 실행해야 이 config를
읽고 씁니다.
주 계정에서 실행하면 주 계정 폴더의 다른 config를 보게 됩니다.

<!-- h:19f02e -->
## 클라이언트 빌드

두 클라이언트 모두 `net10.0`이라 플랫폼에 묶이지 않습니다.
빌드에는 `net10.0`을 대상으로 할 수 있는 .NET SDK(10 이상)가 필요하고, 실행에는 .NET 10 런타임이 필요합니다.
각 저장소 루트에서 빌드합니다.

```cmd
dotnet build client\WindowsMcpClient.csproj -c Release
dotnet build client\RiderMcpClient.csproj -c Release
```

실행 파일은 각 저장소의 `client\bin\Release\net10.0\` 아래에 생깁니다.
아래 실행 예시는 각 저장소 루트에서 그 실행 파일 경로로 부르는 형태입니다.
실행 파일 폴더가 PATH에 있다고 전제하지 않으므로, 이름만으로 부르지 않습니다.
Windows가 아닌 곳에서는 같은 폴더의 `.dll`을 `dotnet`으로 실행합니다.
제한 시간은 두 클라이언트 모두 요청마다 기본 300초이며,
`--timeout-seconds <초>`로 바꿉니다.

<!-- h:01793c -->
## Windows MCP 클라이언트 실행

엔드포인트는 `--endpoint`, 환경 변수 `WINDOWS_MCP_ENDPOINT`, 또는
`--config <파일>`의 JSON(`endpoint`, `token`, `tokenEnv`, `timeoutSeconds`,
`credentialSource`, `museConnectorName`, `museAuthdSocket`, `proxy`)으로 줍니다.
`--config`를 생략하면 `~/.windows-mcp/client.json`이 있을 때 그 파일을 읽습니다.
원격에서는 Tailscale Serve의 HTTPS 주소에 `/mcp`를 붙인 형태이고,
같은 PC에서는 `http://127.0.0.1:<config의 포트>/mcp` 형태입니다.
실제 주소와 포트는 config와 `tailscale serve status`로 확인합니다.

자격 증명 기본 경로는 서버가 config 파일에서 `auth_key`를 읽는 것과 같게
클라이언트 설정 파일의 `token` 항목입니다.
우선순위는 설정 파일 토큰, 그다음 환경 변수 토큰
(기본 `WINDOWS_MCP_TOKEN`, `--token-env <이름>`으로 변경)입니다.
`--credential-source env`를 명시하면 환경 변수에서만 읽습니다.
토큰이 든 설정 파일은 저장소에 커밋하지 않습니다.
토큰이 없거나 어긋나면 서버가 HTTP 401을 반환합니다.
401만으로 서버가 꺼졌다고 판단하지 않습니다.
추가 경로 `--credential-source muse-connector`는 Muse 안에서만 동작합니다.
커넥터 인증 소켓에서 대리 문자열을 실행할 때마다 새로 받아 Bearer 헤더로 보내고,
실제 키는 클라이언트가 보지 못하며 대리 문자열을 캐시하거나 기록하지 않습니다.
2026-12-18에 Muse VM에서 SDK 11.0.101로 클라이언트(`net10.0`)를 빌드해
이 모드로 실행 중인 서버의 `list-tools` 22개, `batch`, 파일 전송 sha256 일치를 확인했습니다.
프록시가 필요한 VM 환경에서는 `--proxy <url>`로 Tailscale 프록시 주소를 줍니다.
인증 포함 전 명령의 검증 기록과 확인 범위는
[WindowsMcpCs README 클라이언트 절](https://github.com/ChewyTofu/WindowsMcpCs/blob/main/README.ko.md#클라이언트)에 있습니다.

```cmd
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<호스트>/mcp list-tools
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<호스트>/mcp call-tool --name <도구> --arguments-file <인자.json>
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<호스트>/mcp batch --calls-file <호출.json>
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<호스트>/mcp upload --local-path <파일> --remote-path <경로> [--overwrite]
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<호스트>/mcp download --remote-path <경로> --local-path <파일>
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<호스트>/mcp upload-many --manifest-file <목록.json> [--overwrite]
client\bin\Release\net10.0\WindowsMcpClient.exe --endpoint https://<호스트>/mcp download-many --manifest-file <목록.json>
```

`batch`는 서버의 `Batch` 도구를 호출하며, 호출 파일은 호출 배열이거나
`Batch` 인자 객체입니다.
앞 결과와 무관한 호출은 `batch`로 묶습니다.
묶음 전송 목록 파일은 `[{"local_path": "...", "remote_path": "..."}]` 형태입니다.
연결 확인은 `list-tools` 뒤에 읽기 전용 호출 하나로 합니다.

<!-- h:a09628 -->
## Rider 클라이언트 실행

먼저 상태 파일 `rider-mcp-bridge-<instance>.txt`를 찾습니다.
MCP Bridge tool window에서 지정한 Signal folder에 생기며, 없으면 작업 폴더
아래를 같은 파일명 패턴으로 찾고 찾은 절대 경로를 보고합니다.
상태 파일에서 `account=`, `pid=`, `port=`, `project=` 줄과 `token=` 줄의
존재를 읽어 작업할 계정과 프로젝트가 맞는 인스턴스를 고릅니다.
`token=` 값은 출력하지 않습니다.
`pid=`의 프로세스가 죽어 있으면 낡은 파일로 보고 쓰지 않습니다.
`port=stopped`이면 중계가 꺼진 상태이므로 연결을 시도하지 않습니다.
상태 파일 자체가 없으면 Rider가 꺼져 있거나 플러그인이 설치·활성화되지 않았거나 프로젝트가 열려 있지 않은 상태입니다.
플러그인 설치와 Rider 시작, 프로젝트 열기는 사용자 몫이므로 포트를 추측하지 말고 무엇이 없는지 보고합니다.
상태 파일은 있는데 `port=stopped`이면 Rider는 떠 있으나 중계만 꺼진 것입니다.
상태 파일의 `startSignal=` 줄 이름으로 신호 파일을 상태 파일과 같은 폴더에 만들거나, **MCP Bridge** tool window에서 Start를 누릅니다.
약 2초 뒤 같은 상태 파일을 다시 읽어 `port=`가 숫자가 됐는지 확인합니다.
신호 파일 절차의 원본은 [rider-mcp-bridge README 사용법 절](https://github.com/ChewyTofu/rider-mcp-bridge/blob/main/README.ko.md#사용법)입니다.
`--project`가 `project=` 줄에 없으면 그 프로젝트가 그 인스턴스에 열려 있지 않은 것입니다.
다른 인스턴스의 상태 파일을 확인하거나, 열린 프로젝트 중 하나로 바꾸거나, 사용자에게 프로젝트 열기를 요청합니다.

호스트는 `--host`나 환경 변수 `RIDER_MCP_HOST`로 줍니다.
같은 PC에서는 `127.0.0.1`, 다른 기기에서는 Rider가 있는 기기의 실제
호스트 이름입니다.
호스트 이름을 추측하지 말고 Tailscale 상태나 등록된 연결 정보로 확인합니다.

```cmd
client\bin\Release\net10.0\RiderMcpClient.exe --state-file <상태 파일> --host <호스트> --project <프로젝트 경로> list-tools
client\bin\Release\net10.0\RiderMcpClient.exe --state-file <상태 파일> --host <호스트> --project <프로젝트 경로> call-tool --name <도구> --arguments-file <인자.json>
client\bin\Release\net10.0\RiderMcpClient.exe --state-file <상태 파일> --host <호스트> --project <프로젝트 경로> batch-call --calls-file <호출.json>
```

클라이언트는 상태 파일에서 릴레이 포트와 열린 프로젝트, 인증 토큰을 읽습니다.
`--project`가 `project=` 줄에 없으면 호출 전에 오류로 멈춥니다.
상태 파일 대신 `--port <n>`이나 `--endpoint <url>`로 릴레이를 직접
지정할 수도 있습니다.
`batch-call`은 `batch_call` 도구를 호출하며, 호출 파일은 호출 배열이거나
`batch_call` 인자 객체입니다.
앞 결과와 무관한 호출은 `batch-call`로 묶습니다.
`--project` 값은 인자에 `targetProjectPath`가 없을 때 그 값으로 채워집니다.
프로젝트가 여러 개 열려 있으면 내장 도구는 인자의 `rootFolder`도 함께
요구할 수 있습니다.

릴레이는 토큰 인증을 요구합니다.
프록시는 시작할 때마다 새 토큰을 만들어 상태 파일 `token=` 줄에 적고,
클라이언트는 그 토큰을 상태 파일에서 읽어 `Authorization: Bearer` 헤더로
자동 전송합니다.
토큰이 없거나 틀리면 프록시는 `401`로 거부합니다.
토큰 값은 출력하거나 문서와 로그에 적지 않습니다.
그래도 포트와 상태 파일에 닿을 수 있는 범위는 신뢰할 수 있는 네트워크
안으로 제한하고 방화벽으로 닿는 범위를 제한합니다.

<!-- h:c62ba6 -->
## 연결이 끊겼을 때 확인 순서

1. 클라이언트로 `list-tools`를 조회하고 결과를 분류합니다.
   응답이 오면 읽기 전용 호출 하나로 확인합니다.
   인증 오류면 키가 어긋난 쪽을, 응답이 없으면 서버나 중계가 꺼진 쪽을
   먼저 봅니다.
   한 번의 조회만으로 원인을 단정하지 않습니다.
2. PC에서 Windows-MCP 서버가 제한 계정 `muse`로 떠 있는지 확인합니다.
   없으면 재시작이 필요한 상태이며, 재시작은 사용자 몫입니다.
3. 주 계정 터미널에서 `tailscale serve status`로 Serve가 켜져 있고
   프록시 대상 포트가 config의 포트와 같은지 확인합니다.
   제한 계정에서 실행한 401 오류는 Serve가 꺼졌다는 증거가 아닙니다.
4. 제한 계정 홈 아래 config(`.windows-mcp\config.toml`)에서 transport, host,
   port, 제외 도구, 활성 모드와 auth key 존재 여부만 확인합니다.
   키 값은 출력하지 않고, config를 통째로 다시 쓰지 않습니다.
5. Rider 쪽이면 상태 파일이 있는지, `port=`가 `stopped`가 아닌지,
   `pid=`가 살아 있는지, Rider가 어느 계정으로 실행 중인지 순서대로
   확인합니다.
6. 인증 오류가 계속될 때만 제한 계정 터미널에서 키를 재발급하고,
   보안 입력으로 에이전트 쪽 등록을 갱신합니다.
   복구 뒤에는 `list-tools`와 읽기 전용 호출 하나로 확인하고,
   확인한 범위와 실패한 단계를 함께 보고합니다.
