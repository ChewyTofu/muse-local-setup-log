# AGENTS.md

[English](AGENTS.md)

> 이 프로젝트는 100% AI가 만들었습니다.

## 공통 문서 규칙

- 이 문서가 여러 프로젝트의 공통 문서 규칙 원본입니다.
- 작업 규칙의 최상위는 이 저장소의 `GenDocs/work-rules.ko.md`이고, 공통 git 규칙은 이 문서의 Git 절입니다.
- 모든 저장소는 그 최상위 규칙을 따릅니다.
- 각 저장소의 `AGENTS.ko.md`와 `AGENTS.md`는 최상위 규칙을 링크하고, 그 저장소 고유 규칙만 따로 추가로 적을 수 있습니다.
- 고유 규칙이 최상위 규칙과 충돌하면 최상위 규칙을 우선합니다.
- 공통 규칙을 다른 프로젝트에 복사해 중복시키지 않습니다.
- 이 PC에서 작업할 때는 GitHub 주소가 아니라 로컬 파일을 먼저 참조합니다.
  로컬 경로는 아래 저장소 위치 표를 따릅니다.
- 아직 push하지 않았거나 로컬이 원격보다 앞서 있으면, GitHub의 문서는 낡았을 수 있습니다.
  그때 판단 기준은 로컬 파일이며, GitHub 주소는 push 뒤나 다른 PC에서 여는 링크로만 씁니다.
- 다른 프로젝트에서 링크할 주소는 한국어판이 `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.ko.md`입니다.
- 영어판 주소는 `https://github.com/ChewyTofu/muse-local-setup-log/blob/main/AGENTS.md`입니다.
- 저장소나 기본 브랜치가 바뀌면 이 주소가 실제 원격과 맞는지 먼저 확인합니다.

문서 역할은 다음과 같이 나눕니다.
같은 내용을 두 문서에 적지 않고, 원본 문서 하나에만 적고 나머지는 링크합니다.

| 문서 | 역할 |
| --- | --- |
| `README` | 사용자용 소개와 문서 목록 |
| `AGENTS` | 에이전트용 규칙, 구조, 작업 경계 |
| `GenDocs/` 주제 문서 | 주제별 설명, 기록, 절차 |
| `verification` | 검증 절차와 문제 해결 |
| `verification-checklist` | 커밋 전 확인 항목만 |
| `troubleshooting/` | 문제 원인과 우회 방법 |
| `upstream-log` | upstream 반영 여부와 이유 기록 |
| `work-rules` | 프로젝트 공통 작업 규칙 |

- 관련 Markdown 문서에는 `> 이 프로젝트는 100% AI가 만들었습니다.` 문구를 넣습니다.
- 한국어 문서가 원본입니다.
- `AGENTS.ko.md`가 원본이고 `AGENTS.md`는 영어판입니다.
- `AGENTS.ko.md`와 `AGENTS.md`는 항상 저장소 루트에 둡니다.
- 포크 README가 `.github/`에 있어도 AGENTS는 `.github/`가 아니라 루트입니다.
- 한국어 문서와 영어 문서는 맨 위에 서로 링크합니다.
- 제목, 언어 링크, AI 문구 사이에는 빈 줄을 둡니다.
- 한국어 문서를 다듬은 뒤 영어 문서를 같은 내용으로 맞춥니다.
- 영어판을 나중에 만들겠다고 미루지 않습니다.
- 사용자가 한국어 문서를 직접 수정 중이면 파일에 쓰지 말고 제안 문장을 채팅에 적습니다.
- 줄바꿈은 문장이 끝난 뒤 합니다.
- 긴 문장은 문장 중간에서 끊지 말고 별도 문장으로 나눕니다.
- 경로, 포트, 주소 같은 값은 하드코딩하지 않습니다.
- 실제 값을 가져오거나 사용자가 바꿀 수 있는 기본값으로 둡니다.
- 이 PC의 실제 위치나 현재 기본값을 기록할 때는 그 범위와 확인 방법을 함께 적습니다.
- 복사해서 쓸 표와 문장은 채팅 표가 아니라 파일로 전달합니다.
- 목록을 모두 출력하라고 하면 `등`으로 줄이지 않습니다.
- 생성·주제 문서는 모든 프로젝트에서 `GenDocs/`에 둡니다.
- upstream README가 있는 포크에서는 `.github/GenDocs/`에 둡니다.
- 문제 해결 문서는 해당 `GenDocs/troubleshooting/` 아래에 둡니다.
- 각 프로젝트의 `AGENTS`에는 그 프로젝트의 실제 `GenDocs` 위치를 적습니다.
- `.slnx`에서는 문서를 실제 경로와 같은 폴더 아래에 등록합니다.
- 예를 들어 `GenDocs/` 문서는 `/GenDocs/`에, `.github/GenDocs/` 문서는 `/.github/GenDocs/`에 둡니다.
- 모든 문서를 `/Solution Items/` 아래에 몰아넣지 않습니다.
- 그러면 Rider가 실제 폴더를 숨기고 파일명만 평면으로 표시합니다.
- 저장소 루트 문서는 `/Solution Items/` 아래에 둘 수 있습니다.
- 검증 체크리스트 항목은 `AGENTS` 본문에 나열하지 않습니다.
- 체크리스트는 `GenDocs/` 아래 별도 문서로 분리하고, `AGENTS`에는 그 문서 링크만 둡니다.
- 포크에서는 분리한 체크리스트도 `.github/GenDocs/` 아래에 둡니다.
- 체크리스트 항목을 고칠 때는 분리한 한국어 문서를 먼저 고치고 영어 문서를 맞춥니다.
- 상태 확인 폴링 간격 같은 공통 작업 규칙은 이 저장소의 `GenDocs/work-rules.ko.md`와 `GenDocs/work-rules.md`에 둡니다.
- 다른 프로젝트는 그 규칙을 복사하지 않고 링크합니다.

## 저장소 위치

아래 로컬 경로는 이 PC에서의 위치입니다.
다른 PC에서는 실제 경로를 확인합니다.
`Unreal-Notes`만 주 계정 폴더 아래에 있으므로 제한 계정 `Muse`의 접근 범위가 다를 수 있습니다.

| 저장소 | 로컬 경로 | GitHub |
| --- | --- | --- |
| Windows-MCP | `C:\Users\Muse\Desktop\Muse Work\Windows-MCP` | [ChewyTofu/Windows-MCP](https://github.com/ChewyTofu/Windows-MCP) |
| rider-mcp-bridge | `C:\Users\Muse\Desktop\Muse Work\Rider\rider-mcp-bridge` | [ChewyTofu/rider-mcp-bridge](https://github.com/ChewyTofu/rider-mcp-bridge) |
| muse-local-setup-log | `C:\Users\Muse\Desktop\Muse Work\muse-local-setup-log` | [ChewyTofu/muse-local-setup-log](https://github.com/ChewyTofu/muse-local-setup-log) |
| Unreal-Notes | `C:\Users\chewy_tofu\Desktop\Unreal-Notes` | [ChewyTofu/Unreal-Notes](https://github.com/ChewyTofu/Unreal-Notes) |

## 구조

- `README.ko.md`와 `README.md`는 저장소 루트에 둡니다.
- upstream README가 있는 포크에서는 포크 사용자 문서를 `.github/README.ko.md`와 `.github/README.md`에 둡니다.
- 이 저장소는 포크가 아니므로 README는 루트에 둡니다.
- 이 저장소의 생성 문서 위치는 `GenDocs/`입니다.
- 새 Markdown 문서를 만들면 README 링크와 `muse-local-setup-log.slnx` 등록을 함께 추가합니다.
- 문서를 옮기거나 이름을 바꾸면 README, 상호 링크, `.slnx` 경로를 모두 고칩니다.
- 오래된 파일명과 링크가 남았는지 전체 문서에서 검색합니다.

이 저장소의 현재 구성은 다음과 같습니다.

```text
AGENTS.ko.md / AGENTS.md
  공통 문서 규칙 원본과 이 저장소의 구조·검증 규칙입니다.
README.ko.md / README.md
  저장소 소개와 전체 문서 목록입니다.
GenDocs/local-connection-log.ko.md / .md
  Tailscale, 제한 계정 Windows MCP, Rider MCP 연결 기록입니다.
GenDocs/muse-tools-log.ko.md / .md
  2026-12-15에 확인한 Muse 도구 함수와 네임스페이스 목록입니다.
GenDocs/muse-connectors-log.ko.md / .md
  2026-12-15에 확인한 시스템 앱 커넥터 목록과 가격 분류입니다.
  사용자 지정 커넥터는 이 목록에 넣지 않습니다.
GenDocs/work-rules.ko.md / .md
  상태 확인 폴링 간격 같은 공통 작업 규칙입니다.
GenDocs/verification-checklist.ko.md / .md
  문서를 바꾸거나 커밋하기 전에 확인할 항목입니다.
  항목은 이 문서에만 적고 AGENTS에는 링크만 둡니다.
GenDocs/troubleshooting/rider-troubleshooting.ko.md / .md
  Rider Markdown 검사와 MCP 검사 결과의 차이, 창 캡처 주의점입니다.
muse-local-setup-log.slnx
  Rider에서 Markdown 문서를 검사하기 위한 솔루션 등록입니다.
.gitignore
  `.idea/` 등 Rider와 .NET 부산물을 제외합니다.
```

- `.idea/`는 Rider가 만드는 로컬 설정이며 커밋하지 않습니다.
- 도구 로그와 커넥터 카탈로그는 날짜가 있는 스냅샷입니다.
- 일부만 새 값으로 바꾸지 않습니다.
- 갱신할 때는 확인 날짜, 전체 개수, 그룹별 개수, 가격 분류 기준을 한국어판과 영어판에서 함께 맞춥니다.
- 도구 로그의 출처는 확인 당시 메인 대화 맥락의 도구 목록입니다.
- 커넥터 카탈로그의 출처는 확인 당시 시스템 커넥터 문서 폴더입니다.
- 출처를 다시 확인할 수 없으면 날짜와 개수를 현재 값처럼 바꾸지 않습니다.

## Rider와 MCP

- Markdown 검사는 `lint_files` 등의 빈 결과만으로 판단하지 않습니다.
- 자세한 진단과 절차는 [Rider 문제 해결](GenDocs/troubleshooting/rider-troubleshooting.ko.md)을 따릅니다.
- 업데이트 기준은 그 문서의 "언제 업데이트하는가" 절을 따릅니다.
- 실제 계정, 인스턴스, 프로젝트를 구분해 확인합니다.
- 확인한 범위와 확인하지 않은 범위를 나눠 보고합니다.
- Rider를 실제로 열지 않았으면 Rider 검사를 했다고 말하지 않습니다.

## 작업 규칙

이 절이 가리키는 [작업 규칙](GenDocs/work-rules.ko.md)이 모든 저장소의 최상위 작업 규칙입니다.
상태 확인 폴링 간격과 묶음 호출 같은 항목은 그 문서에만 적고 여기에 중복해 나열하지 않습니다.
각 저장소는 이 규칙을 따르되, 자기 저장소 고유 규칙은 자기 `AGENTS`에 따로 추가로 적을 수 있습니다.
고유 규칙이 최상위 규칙과 충돌하면 최상위 규칙을 우선합니다.

## 검증 체크리스트

자세한 항목은 [검증 체크리스트](GenDocs/verification-checklist.ko.md)를 따릅니다.
항목은 그 문서에만 적고 여기에 중복해 나열하지 않습니다.

## Git

이 절이 모든 저장소의 공통 git 규칙입니다.
각 저장소는 이 규칙을 따르되, 저장소 경로 같은 자기 저장소 고유 git 사항은 자기 `AGENTS`에 따로 추가로 적을 수 있습니다.
고유 사항이 이 절과 충돌하면 이 절을 우선합니다.

- 비밀값을 문서, 채팅, 로그에 넣지 않습니다.
- 커밋 전에 상대 링크와 `.slnx` 경로가 실제로 존재하는지 확인합니다.
- 이 저장소 폴더 소유자와 git을 실행하는 계정이 다르면 `dubious ownership` 오류가 날 수 있습니다.
- 그때는 전역 설정을 바꾸지 말고 명령마다 `git -c safe.directory=<저장소 경로>`를 붙입니다.
- 커밋 전에 작성자 이름과 이메일이 설정되어 있는지 확인합니다.
- 전역 git 설정을 임의로 바꾸지 않습니다.
- 이미 원격에 올라간 커밋을 amend하면 원격과 갈라져 강제 push가 필요해집니다.
- amend는 지시가 있을 때만 하고, 그 결과를 보고합니다.
- push는 사용자가 확인한 뒤 직접 합니다.
