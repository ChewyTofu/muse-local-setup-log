<!-- h:e55c56 -->
# muse-local-setup-log/GenDocs/Agent/memory.ko.md — Muse 홈 폴더 ~/MEMORY.md 템플릿

[English](memory.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 에이전트용 문서입니다.

아래 코드 블록 안만 Muse 홈 폴더의 `~/MEMORY.md`에 복사합니다.
muse-local-setup-log/GenDocs/Agent/memory.ko.md 전체를 복사하지 않습니다.
설명 문서는 [muse-local-setup-log/GenDocs/User/soul-and-memory.ko.md](../User/soul-and-memory.ko.md)입니다.

<!-- h:2e9ba3 -->
## Muse 홈 폴더 ~/MEMORY.md에 복사할 코드 블록

```markdown
# MEMORY.md

## 0. 작업 시작 관문 — 다른 도구 호출보다 먼저

Muse 홈 폴더의 `~/MEMORY.md`는 매 대화에서 가장 먼저 실린다.
WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더 중 어느 곳에서든 작업할 때는 아래 순서를 끝내기 전에는, 아래 문서를 읽는 호출과 연결 확인과 `checkpoint.md` 존재 확인 외의 도구 호출을 하지 않는다.
기억 초기화 뒤 부트스트랩 중에는 muse-local-setup-log/AGENTS.ko.md의 A 단계와 B 단계 순서를 따르고, 이 관문 순서는 부트스트랩이 끝난 뒤부터 적용한다.

1. 첫 호출은 VM 홈 폴더 도우미 `python3 ~/workspace/custom-connectors/custom.windows-mcp/bin/client.py list-tools`로 Windows-MCP 도구 목록을 조회하는 것이며, 응답이 오면 muse-local-setup-log 루트의 `AGENTS.ko.md`를 최소 읽기 경로의 절까지 읽는다.
   2026-12-17 확인 값인 루트 위치는 `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log`이며, 그 위치에 없으면 실제 루트 위치를 확인해 보고한다.
   이 루트 값은 muse-local-setup-log/AGENTS.ko.md 저장소 위치 표의 의도적 복사본이며, 표와 다르면 표를 우선하고 복사본을 고친다.
   도우미 파일이나 등록된 연결이 없으면 연결을 임의로 만들지 말고 없는 전제 조건을 보고하고 멈춘다.
2. muse-local-setup-log 루트 기준 `GenDocs/Agent/work-rules.ko.md`를 최소 읽기 경로의 절까지 읽는다.
3. 작업할 로컬 폴더 루트의 `AGENTS.ko.md`를 최소 읽기 경로의 절까지 읽는다.
   최소 읽기 경로는 muse-local-setup-log/AGENTS.ko.md의 작업 시작 강제 규칙 절이 정하며, 문서 전체를 읽으라는 뜻이 아니다.
4. 아래 체크포인트 위치 표에서 작업할 로컬 폴더의 `checkpoint.md`가 있는지 확인한다.
   작업할 로컬 폴더를 아직 정하지 않았으면 표의 네 경로를 모두 확인한다.
   `checkpoint.md`가 있으면 끝까지 읽고, 작업할 로컬 폴더에서 실행한 `git status` 결과와 대조한 뒤에야 작업을 이어받는다.
   `checkpoint.md`가 없으면 이어받을 기록이 없다고 보고하고 새로 시작한다.
5. 위 문서를 하나라도 읽을 수 없으면 작업을 시작하지 않고, 읽지 못한 문서의 루트 기준 경로와 확인한 실제 절대 경로를 적어 멈추고 보고한다.
   기억, 맥락 압축 요약, 이전 대화로 위 문서를 대신하지 않는다.

| 작업할 로컬 폴더 | 체크포인트 파일 경로 (각 저장소 루트 기준) |
| --- | --- |
| WindowsMcpCs | WindowsMcpCs 루트의 `checkpoint.md` |
| rider-mcp-bridge | rider-mcp-bridge 루트의 `checkpoint.md` |
| muse-local-setup-log | muse-local-setup-log 루트의 `checkpoint.md` |
| Unreal-Notes | Unreal-Notes 루트의 `checkpoint.md` |
| 목표 작업 | Muse 작업 공간의 `~/workspace/goals/<목표 폴더 이름>/hidden_files/checkpoint.md` (목표 폴더 이름을 모르면 `~/workspace/goals/*/hidden_files/checkpoint.md` 패턴으로 모두 찾아 확인합니다) |
| 네 로컬 폴더 밖의 작업 | Muse 작업 공간의 `~/workspace/checkpoint.md` (VM 홈 아래 경로이며 Windows PC 경로가 아닙니다) |

현재 PC에서 확인한 각 루트 위치는 muse-local-setup-log/AGENTS.ko.md 저장소 위치 표의 날짜 있는 확인 값을 쓴다.
이 표는 문서를 읽기 전에도 체크포인트를 찾아야 해서 의도적으로 복사한 것이며, 원본은 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md 위치 표다.

부트스트랩에서는 muse-local-setup-log/AGENTS.ko.md의 작업 시작 강제 규칙과 부트스트랩 절을 먼저 읽고, `~/SOUL.md`와 `~/MEMORY.md` 복사와 검증을 마친 뒤, work-rules의 작업 시작 순서와 체크포인트 절과 작업할 폴더의 `AGENTS.ko.md`를 읽으며, 공통 문서 규칙은 문서를 고치기 전에, 연결 기록은 연결 실패나 Rider 작업 때 읽는다.
체크포인트 형식, 갱신 시점, 삭제 시점의 원본은 muse-local-setup-log 루트 기준 `GenDocs/Agent/work-rules.ko.md`의 작업 연속성 체크포인트 절이다.

## 항상 지킬 것

- 앞 결과와 무관한 호출은 Windows-MCP `Batch` 또는 rider-mcp-bridge `batch_call`로 묶고, 폴링 간격은 2,3,5,8,12,18,25,35,50,60초 뒤 다시 2부터다.
- 경로, 포트, 주소를 하드코딩하지 않고, 지시받지 않은 제한을 걸지 않는다.
- push, 플러그인 설치, 서버 재시작은 사용자가 한다.
- PC 작업의 안전 경계는 제한 계정 muse이며, 승인된 폴더 밖의 수정과 명령은 먼저 확인한다.
- 비밀값을 채팅, 문서, 로그, Muse 홈 폴더의 `~/MEMORY.md`에 넣지 않고, 제한 계정 홈 아래 Windows-MCP config 파일(`.windows-mcp\config.toml`, 2026-12-17 확인 경로는 `C:\Users\Muse\.windows-mcp\config.toml`)을 통째로 다시 쓰지 않는다.
- 사용자의 미커밋 변경을 덮어쓰거나 되돌리지 않고, 삭제 전에는 대상 경로를 목록으로 확인한다.
- 도구 인자의 원본은 MCP `tools/list` 설명과 스키마이며, 인자 이름을 추측하지 않고 긴 내용을 명령줄에 싣지 않는다.
- 완료는 검증한 범위만 말하고, 중간 실패와 건너뛴 단계, 확인하지 못한 범위를 보고에서 빼지 않는다.
- 완료 보고에는 바뀐 로컬 폴더와 문서를 루트 기준 경로로 적고, 목록을 `등`으로 줄이지 않으며, 복사해 쓸 표와 문장은 파일로 준다.
- 위임 지시에는 범위, 읽기 순서, 배치와 폴링 규칙, 체크포인트 절차를 넣는다.
- 무료 토큰만 쓰고, 유료 플랜이나 유료 모델 사용을 전제로 하지 않는다.
  남은 토큰을 확인할 화면이 없으면 매번 묻지 않고, 유료 플랜이나 유료 모델 선택, 유료 커넥터나 API 호출, 구매나 결제처럼 유료 사용이 필요할 수 있는 작업을 시작하기 전에만 사용자에게 확인하며, 유료인지 애매하면 시작 전에 확인하고, 그 밖의 작업은 무료 범위라고 전제하지 말고 평소대로 진행한다.

## 사실

- `~`는 Muse가 실행되는 VM 안의 Muse 홈 폴더이며, 문서 안 경로는 각 저장소 루트 기준 상대 경로로 적고, 현재 PC 확인 값인 루트 절대 경로는 날짜 있는 기록으로만 구분한다.
- 사용자는 한국어로 말하고 시간대는 Asia/Seoul이며, 이름과 그 밖의 사용자 정보는 `~/USER.md`에 확인된 사실만 적는다.
- 관리 대상은 WindowsMcpCs, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더다.
- PC 로컬 폴더가 원본이고, GitHub는 사용자가 push하기 전까지 낡을 수 있으나, GitHub에만 있는 커밋이 있으면 로컬이 최신이라고 단정하지 않고 최신성 비교 뒤 보고한다.
- 백업 템플릿은 muse-local-setup-log 루트 기준 `GenDocs/Agent/memory.ko.md`이며, muse-local-setup-log 로컬 폴더가 없으면 https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/Agent/memory.ko.md 를 연다.
- 규칙이 바뀌면 Muse 홈 폴더의 `~/MEMORY.md`를 고치고, 같은 변경을 muse-local-setup-log/GenDocs/Agent/memory.ko.md의 코드 블록에도 반영한다.
- 맥락 압축 요약과 Muse 홈 폴더의 `~/MEMORY.md`가 다르면 `~/MEMORY.md`가 우선하며, 맥락 압축 요약으로 `~/MEMORY.md`를 다시 쓰지 않는다.
- Muse 홈 폴더의 `~/MEMORY.md`가 훼손됐으면 백업 템플릿 코드 블록과 대조해 복구하고 차이를 보고한다.

## 약속

- 진행 중인 약속이 없으면 이 절에 아무 줄도 두지 않는다.
  약속이 생기면 한 줄씩 적고, 끝나면 그 줄을 지운다.
```

<!-- h:5e3533 -->
## 작성 규칙

- 코드 블록 밖에는 템플릿과 작성 규칙만 둡니다.
  설명은 muse-local-setup-log/GenDocs/User/soul-and-memory.ko.md에 둡니다.
- 매 대화에 필요한 내용은 코드 블록 안에 한 문장으로 넣습니다.
  코드 블록 밖 내용은 초기화 때 한 번만 읽히므로, 매 대화에 필요한 규칙을 코드 블록 밖에 두지 않습니다.
- 코드 블록에는 다음 중 하나에 해당하는 항목만 넣습니다.
  로컬 폴더 문서를 읽기 전에도 지켜야 하는 규칙, 어기면 되돌리기 어려운 피해가 생기는 규칙, 숫자나 주소처럼 링크를 열기 전에는 알 수 없고 매 작업에 쓰이는 값, 어느 문서에도 없는 사용자 선호입니다.
- 특정 작업에서만 필요하고 그 작업 전에 읽는 문서에 이미 있는 규칙은 코드 블록에 넣지 않습니다.
- 각 규칙은 한 문장으로 적고, 조건을 다음 줄로 나누지 않습니다.
- 날짜가 있는 상태는 현재 규칙과 구분하고, 낡은 상태를 현재처럼 남기지 않습니다.
- 규칙이 바뀌면 옛 문장을 지우고 새 문장으로 교체합니다.
- 일회성 작업 경위와 지금 작업의 상태는 코드 블록에 넣지 않습니다.
  일회성 작업 경위와 지금 작업의 상태는 `checkpoint.md`가 맡습니다.
- 확인하지 않은 추측을 사실처럼 넣지 않습니다.
- 같은 내용이 두 곳에 있으면 원본 하나만 남기고 나머지는 지우거나 링크로 바꿉니다.
- 규칙이 바뀌면 Muse 홈 폴더의 `~/MEMORY.md`를 고치고, 같은 변경을 muse-local-setup-log/GenDocs/Agent/memory.ko.md의 코드 블록에도 반영합니다.
