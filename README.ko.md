<!-- h:a62423 -->
# Muse 로컬 셋업 로그

[English](README.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 사용자용 문서입니다.

[Muse](https://muse.ai)(Meta의 개인 AI 에이전트)와 협업한 기록과 문서입니다.
로컬 Windows PC와 개발 도구에 어떻게 연결했는지를 다룹니다.

<!-- h:9ef647 -->
## 한눈에 보기

Muse가 사용자의 Windows PC와 Rider를 안전하게 다루기 위한 연결과 규칙을 정리한 저장소입니다.
새 에이전트는 [에이전트 규칙](AGENTS.ko.md) 하나만 읽고 시작할 수 있게 만들었습니다.

```mermaid
flowchart LR
    User["사용자"] --> Muse["Muse 에이전트"]
    Muse -->|"Tailscale"| Win["Windows-MCP<br/>(제한 계정)"]
    Win --> PC["Windows PC"]
    Muse -->|"인스턴스별 중계"| Rider["Rider + 플러그인"]
    Rider --> Proj["프로젝트"]
    Muse --> Rules["공통 규칙<br/>(이 저장소)"]
```

- 왜 제한 계정인가: 에이전트가 닿을 수 있는 폴더를 ACL로 제한하기 위해서입니다.
- 왜 규칙이 한 곳인가: 저장소마다 복사하면 규칙이 서로 어긋나기 때문입니다.
- 왜 push를 사용자가 하는가: 원격 반영은 사용자가 확인한 뒤 직접 하기 위해서입니다.

<!-- h:17f5f2 -->
## 문서

- 에이전트용: [Muse를 로컬 PC에 연결하기](GenDocs/Agent/local-connection-log.ko.md)
  Tailscale, 제한 계정으로 실행하는 Windows MCP, 그 계정으로 실행하는 Rider MCP를 다룹니다.
- 사용자용: [Muse 도구 로그](GenDocs/User/muse-tools-log.ko.md)
  2026-12-15에 확인한 스냅샷으로, 대화에서 호출할 수 있는 도구 함수를 네임스페이스별로 정리했습니다.
- 사용자용: [Muse 앱 커넥터 카탈로그](GenDocs/User/muse-connectors-log.ko.md)
  2026-12-15에 확인한 스냅샷으로, 등록된 앱 커넥터와 각 커넥터의 역할, 무료·유료 분류를 정리했습니다.
- 에이전트용: [Rider 문제 해결](GenDocs/Agent/troubleshooting/rider-troubleshooting.ko.md)
  확인된 Rider 문제의 원인과 우회 방법을 기록했습니다.
- 에이전트용: [작업 규칙](GenDocs/Agent/work-rules.ko.md)
  에이전트용 최상위 작업 규칙입니다.
- 에이전트용: [SOUL.md에 무엇을 넣는가](GenDocs/Agent/soul.ko.md)
  성격·말투 파일에 넣을 것과 넣지 않을 것의 구분입니다.
- 에이전트용: [MEMORY.md에 무엇을 넣는가](GenDocs/Agent/memory.ko.md)
  매 대화에 실리는 메모리에 남길 한 줄 규칙 템플릿과 작성 규칙입니다.
- 사용자용: [SOUL과 MEMORY는 무엇인가](GenDocs/User/soul-and-memory.ko.md)
  성격과 규칙을 왜 나누는지, 템플릿과 복사본이 어떻게 동작하는지 설명합니다.
- 에이전트용: [해시 ID 도구](GenDocs/Agent/hash-id.ko.md)
  에이전트용 문서 절을 해시로 가리켜 필요한 절만 읽고 한국어판과 영어판 동기화를 검사하는 도구입니다.
- 에이전트용: [검증 체크리스트](GenDocs/Agent/verification-checklist.ko.md)
  커밋하기 전에 확인할 항목을 기록했습니다.
- 에이전트용: [에이전트 규칙](AGENTS.ko.md)
  공통 문서 규칙과 에이전트용 진입점입니다.
