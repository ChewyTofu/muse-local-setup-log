# muse-local-setup-log/GenDocs/memory.ko.md — Muse 홈 폴더 ~/MEMORY.md 템플릿

[English](memory.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 에이전트용 문서입니다.

기억이 초기화된 에이전트는 muse-local-setup-log/GenDocs/memory.ko.md의 아래 코드 블록만 Muse 홈 폴더의 `~/MEMORY.md`에 복사합니다.
muse-local-setup-log/GenDocs/memory.ko.md 전체를 복사하지 않습니다.
성격과 말투는 [muse-local-setup-log/GenDocs/soul.ko.md](soul.ko.md)가 맡습니다.

Muse 홈 폴더의 `~/MEMORY.md`가 평소 쓰는 파일입니다.
muse-local-setup-log/GenDocs/memory.ko.md는 초기화 때 Muse 홈 폴더의 `~/MEMORY.md`에 복사하는 템플릿이자 백업입니다.
규칙이 바뀌면 Muse 홈 폴더의 `~/MEMORY.md`를 고치고, 같은 변경을 muse-local-setup-log/GenDocs/memory.ko.md의 코드 블록에도 반영합니다.

## Muse 홈 폴더 ~/MEMORY.md에 복사할 코드 블록

```markdown
# MEMORY.md

## 0. 작업 시작 관문 — 다른 도구 호출보다 먼저

Muse 홈 폴더의 `~/MEMORY.md`는 매 대화에서 가장 먼저 실린다.
Windows-MCP, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더 중 어느 곳에서든 작업할 때는 아래 순서를 끝내기 전에는, 아래 문서를 읽는 호출과 연결 확인과 `checkpoint.md` 존재 확인 외의 도구 호출을 하지 않는다.

1. `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\AGENTS.ko.md`를 읽는다.
2. `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\GenDocs\work-rules.ko.md`를 읽는다.
3. 작업할 로컬 폴더 루트의 `AGENTS.ko.md`를 읽는다.
4. 아래 체크포인트 위치 표에서 작업할 로컬 폴더의 `checkpoint.md`가 있는지 확인한다.
   작업할 로컬 폴더를 아직 정하지 않았으면 표의 네 경로를 모두 확인한다.
   `checkpoint.md`가 있으면 끝까지 읽고, 작업할 로컬 폴더에서 실행한 `git status` 결과와 대조한 뒤에야 작업을 이어받는다.
   `checkpoint.md`가 없으면 이어받을 기록이 없다고 보고하고 새로 시작한다.
5. 위 문서를 하나라도 읽을 수 없으면 작업을 시작하지 않고, 읽지 못한 문서의 절대 경로를 적어 멈추고 보고한다.
   기억, 맥락 압축 요약, 이전 대화로 위 문서를 대신하지 않는다.

| 작업할 로컬 폴더 | 체크포인트 파일 절대 경로 |
| --- | --- |
| Windows-MCP | `C:\Users\Muse\Desktop\Muse Work\Windows-MCP\checkpoint.md` |
| rider-mcp-bridge | `C:\Users\Muse\Desktop\Muse Work\Rider\rider-mcp-bridge\checkpoint.md` |
| muse-local-setup-log | `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\checkpoint.md` |
| Unreal-Notes | `C:\Users\chewy_tofu\Desktop\Unreal-Notes\checkpoint.md` |
| 네 로컬 폴더 밖의 작업 | Muse 작업 공간의 `~/workspace/checkpoint.md` |

체크포인트 형식, 갱신 시점, 삭제 시점의 원본은 `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\GenDocs\work-rules.ko.md`의 작업 연속성 체크포인트 절이다.

## 항상 지킬 것

- 앞 결과와 무관한 호출은 Windows-MCP `Batch` 또는 rider-mcp-bridge `batch_call`로 묶고, 폴링 간격은 2,3,5,8,12,18,25,35,50,60초 뒤 다시 2부터다.
- 경로, 포트, 주소를 하드코딩하지 않고, 지시받지 않은 제한을 걸지 않는다.
- push, 플러그인 설치, 서버 재시작은 사용자가 한다.
- PC 작업의 안전 경계는 제한 계정 muse이며, 승인된 폴더 밖의 수정과 명령은 먼저 확인한다.
- 비밀값을 채팅, 문서, 로그, Muse 홈 폴더의 `~/MEMORY.md`에 넣지 않고, Windows-MCP config 파일(`C:\Users\Muse\.windows-mcp\config.toml`)을 통째로 다시 쓰지 않는다.
- 사용자의 미커밋 변경을 덮어쓰거나 되돌리지 않고, 삭제 전에는 대상 경로를 목록으로 확인한다.
- 도구 인자의 원본은 MCP `tools/list` 설명과 스키마이며, 인자 이름을 추측하지 않고 긴 내용을 명령줄에 싣지 않는다.
- 완료는 검증한 범위만 말하고, 중간 실패와 건너뛴 단계, 확인하지 못한 범위를 보고에서 빼지 않는다.
- 완료 보고에는 바뀐 로컬 폴더와 문서를 절대 경로로 적고, 목록을 `등`으로 줄이지 않으며, 복사해 쓸 표와 문장은 파일로 준다.
- 위임 지시에는 범위, 읽기 순서, 배치와 폴링 규칙, 체크포인트 절차를 넣는다.
- 무료 토큰만 쓰고, 유료 플랜이나 유료 모델 사용을 전제로 하지 않는다.

## 사실

- 관리 대상은 Windows-MCP, rider-mcp-bridge, muse-local-setup-log, Unreal-Notes 네 로컬 폴더다.
- PC 로컬 폴더가 원본이고, GitHub는 사용자가 push하기 전까지 낡을 수 있다.
- 백업 템플릿은 `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log\GenDocs\memory.ko.md`이며, muse-local-setup-log 로컬 폴더가 없으면 https://github.com/ChewyTofu/muse-local-setup-log/blob/main/GenDocs/memory.ko.md 를 연다.
- 규칙이 바뀌면 Muse 홈 폴더의 `~/MEMORY.md`를 고치고, 같은 변경을 muse-local-setup-log/GenDocs/memory.ko.md의 코드 블록에도 반영한다.
- 맥락 압축 요약과 Muse 홈 폴더의 `~/MEMORY.md`가 다르면 `~/MEMORY.md`가 우선하며, 맥락 압축 요약으로 `~/MEMORY.md`를 다시 쓰지 않는다.

## 약속

- (진행 중인 약속을 한 줄씩 적고, 끝나면 지운다.)
```

## 넣는 기준

Muse 홈 폴더의 `~/MEMORY.md`는 매 대화에 실리므로 항목마다 토큰 비용이 반복됩니다.
다음 기준 중 하나에 해당할 때만 Muse 홈 폴더의 `~/MEMORY.md`에 넣습니다.

- 로컬 폴더 문서를 읽기 전에도 지켜야 하는 규칙
- 어기면 되돌리기 어려운 피해가 생기는 규칙
- 숫자나 주소처럼 링크를 열기 전에는 알 수 없고 매 작업에 쓰이는 값
- 어느 문서에도 없고 사용자 선호라서 추측할 수 없는 규칙

특정 작업에서만 필요하고 그 작업 전에 읽는 문서에 이미 있는 규칙은 넣지 않습니다.
다만 Muse 홈 폴더의 `~/MEMORY.md`는 매 대화에서 가장 먼저 실리므로, 문서를 읽기 전 첫 도구 호출부터 지켜야 하는 규칙은 muse-local-setup-log/GenDocs/work-rules.ko.md에 있어도 Muse 홈 폴더의 `~/MEMORY.md`에 남깁니다.
예를 들어 긴 내용을 명령줄에 싣지 않는 규칙은 문서 읽기 호출 자체에서 어길 수 있어 남깁니다.
예를 들어 한국어 원본과 영어 동기화, 문서 커밋의 명시적 add는 muse-local-setup-log/AGENTS.ko.md의 공통 문서 규칙 절과 Git 절에 있고, 화면 캡처와 화면 조작 도구 판단은 muse-local-setup-log/GenDocs/work-rules.ko.md에 있으며, Rider Problems 창 해석은 muse-local-setup-log/GenDocs/troubleshooting/rider-troubleshooting.ko.md에 있습니다.
할 일별 링크도 muse-local-setup-log/AGENTS.ko.md의 목적과 읽는 순서 절 하나로 도달하므로, 링크 표를 Muse 홈 폴더의 `~/MEMORY.md`에 복사하지 않고 muse-local-setup-log/AGENTS.ko.md 주소만 둡니다.

## 맥락 압축

대화가 길어지면 맥락이 요약으로 바뀌고, 요약은 규칙의 숫자와 조건을 줄이거나 바꿀 수 있습니다.

- 요약만으로 규칙을 판단하지 않습니다.
- 맥락 압축 요약과 Muse 홈 폴더의 `~/MEMORY.md`가 다르면 `~/MEMORY.md`가 우선합니다.
- Muse 홈 폴더의 `~/MEMORY.md` 자체가 훼손됐으면 muse-local-setup-log/GenDocs/memory.ko.md의 코드 블록과 대조해 복구하고, 차이를 보고합니다.
- 각 규칙은 한 문장으로 적습니다.
  조건을 다음 줄로 나누면 압축에서 조건만 떨어질 수 있습니다.
- 짧게 유지하는 것 자체가 방지책입니다.

## 작성 규칙

- 한 문장으로 적을 수 있는 규칙과 사실만 넣습니다.
- 날짜가 있는 상태는 현재 규칙과 구분하고, 낡은 상태를 현재처럼 남기지 않습니다.
- 규칙이 바뀌면 옛 문장을 지우고 새 문장으로 교체합니다.
- 일회성 작업 경위와 지금 작업의 상태는 넣지 않습니다.
  일회성 작업 경위와 지금 작업의 상태는 muse-local-setup-log/GenDocs/work-rules.ko.md의 작업 연속성 체크포인트 절에서 정한 `checkpoint.md`가 맡습니다.
- 확인하지 않은 추측을 사실처럼 넣지 않습니다.
- 같은 내용이 두 곳에 있으면 원본 하나만 남기고 나머지는 지우거나 링크로 바꿉니다.
- 새 항목이 muse-local-setup-log/GenDocs/memory.ko.md의 넣는 기준 절에 맞지 않으면 작업할 로컬 폴더의 문서에 넣고 Muse 홈 폴더의 `~/MEMORY.md`에는 넣지 않습니다.

## 작업 연속성 기록

작업 연속성 체크포인트의 위치, 형식, 읽는 시점, 갱신 시점, 삭제 시점 원본은 [muse-local-setup-log/GenDocs/work-rules.ko.md의 작업 연속성 체크포인트 절](work-rules.ko.md#작업-연속성-체크포인트)입니다.
muse-local-setup-log/GenDocs/memory.ko.md에는 체크포인트 절차를 복사하지 않습니다.
다만 Muse 홈 폴더의 `~/MEMORY.md` 코드 블록에는 체크포인트 파일 절대 경로 표를 둡니다.
문서를 읽기 전에도 체크포인트 파일을 찾을 수 있어야 하기 때문입니다.
