<!-- h:ab833e -->
# muse-local-setup-log/GenDocs/User/soul-and-memory.ko.md — SOUL과 MEMORY는 무엇인가

[English](soul-and-memory.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 사용자용 문서입니다.

기억이 초기화된 에이전트가 자신을 정의하고 작업을 시작할 수 있게, 성격과 규칙을 어디에 두는지를 설명하는 문서입니다.
에이전트용 템플릿과 작성 규칙은 [muse-local-setup-log/GenDocs/Agent/soul.ko.md](../Agent/soul.ko.md)와 [muse-local-setup-log/GenDocs/Agent/memory.ko.md](../Agent/memory.ko.md)에 있습니다.

<!-- h:6a5b6d -->
## 한눈에 보기

문서는 세 종류로 나뉩니다.

- Muse 홈 폴더의 `~/SOUL.md`는 성격과 말투입니다.
  매 대화에 실립니다.
- Muse 홈 폴더의 `~/MEMORY.md`는 잊으면 안 되는 한 줄 규칙과 작업 시작 관문입니다.
  매 대화에서 가장 먼저 실립니다.
- muse-local-setup-log 로컬 폴더의 문서는 절차와 설명의 원본입니다.
  에이전트가 작업 전에 읽습니다.

에이전트 이름이 아직 정해지지 않았으면 Muse 홈 폴더의 `~/SOUL.md` 이름 줄에 그 상태가 그대로 적혀 있습니다.
이름이 정해지면 그 줄만 정해진 이름으로 바뀝니다.
성격과 규칙을 나눈 이유는, 말투를 바꾸는 일과 작업 규칙을 바꾸는 일이 서로 다른 일이기 때문입니다.
한 파일에 섞으면 말투를 고칠 때 규칙이 함께 흔들리고, 규칙을 고칠 때 말투가 함께 흔들립니다.

<!-- h:3b8da4 -->
## 템플릿과 복사본

muse-local-setup-log/GenDocs/Agent/soul.ko.md와 muse-local-setup-log/GenDocs/Agent/memory.ko.md는 템플릿 문서입니다.
각 문서의 코드 블록 안만 Muse 홈 폴더의 `~/SOUL.md`와 `~/MEMORY.md`에 복사합니다.
문서 전체를 복사하지 않습니다.

코드 블록 밖의 설명은 복사되지 않으므로, 초기화 때 한 번만 읽히고 이후 대화에서는 읽히지 않습니다.
그래서 매 대화에 필요한 내용은 반드시 코드 블록 안에 있어야 합니다.
코드 블록 밖에 설명을 적어 두는 것은 설계 실수입니다.
설명은 muse-local-setup-log/GenDocs/User/soul-and-memory.ko.md처럼 사용자용 문서에 따로 둡니다.

Muse 홈 폴더의 `~/SOUL.md`와 `~/MEMORY.md`가 평소 쓰는 파일입니다.
muse-local-setup-log/GenDocs/Agent/soul.ko.md와 muse-local-setup-log/GenDocs/Agent/memory.ko.md는 초기화 때 복사하는 템플릿이자 백업입니다.
규칙이나 말투가 바뀌면 Muse 홈 폴더의 파일을 고치고, 같은 변경을 템플릿 코드 블록에도 반영합니다.
그래야 다음 초기화 때도 같은 성격과 규칙으로 시작합니다.

<!-- h:fa3df2 -->
## MEMORY가 관문인 이유

Muse 홈 폴더의 `~/MEMORY.md`는 매 대화에서 에이전트에게 가장 먼저 실립니다.
그래서 작업 시작 관문을 Muse 홈 폴더의 `~/MEMORY.md` 맨 앞에 둡니다.
관문은 muse-local-setup-log/AGENTS.ko.md, muse-local-setup-log/GenDocs/Agent/work-rules.ko.md, 작업할 로컬 폴더 루트의 `AGENTS.ko.md`를 읽고 `checkpoint.md` 존재를 확인하기 전에는 다른 도구 호출을 하지 못하게 합니다.

문서를 읽으라는 규칙이 문서 안에만 있으면, 문서를 읽지 않은 에이전트에게는 그 규칙이 닿지 않습니다.
가장 먼저 실리는 Muse 홈 폴더의 `~/MEMORY.md`가 읽기를 강제해야 문서 분리가 실제로 동작합니다.

<!-- h:81d925 -->
## MEMORY에 무엇을 넣는가

Muse 홈 폴더의 `~/MEMORY.md`는 매 대화에 실리므로 항목마다 토큰 비용이 반복됩니다.
그래서 다음 중 하나에 해당하는 항목만 넣습니다.

- 로컬 폴더 문서를 읽기 전에도 지켜야 하는 규칙
- 어기면 되돌리기 어려운 피해가 생기는 규칙
- 숫자나 주소처럼 링크를 열기 전에는 알 수 없고 매 작업에 쓰이는 값
- 어느 문서에도 없는 사용자 선호

예를 들어 배치와 폴링 간격 숫자는 매 작업에 쓰이고, 긴 내용을 명령줄에 싣지 않는 규칙은 문서를 읽는 첫 호출부터 지켜야 해서 Muse 홈 폴더의 `~/MEMORY.md`에 남습니다.
반대로 한국어 원본과 영어 동기화, 문서 커밋의 명시적 add, 화면 캡처 판단처럼 특정 작업 전에 읽는 문서에 이미 있는 규칙은 Muse 홈 폴더의 `~/MEMORY.md`에 복사하지 않습니다.
링크 표도 복사하지 않습니다.
muse-local-setup-log/AGENTS.ko.md의 목적과 읽는 순서 절 하나로 할 일별 원본 문서에 도달하기 때문입니다.

<!-- h:146158 -->
## 맥락 압축

대화가 길어지면 맥락이 요약으로 바뀌고, 요약은 규칙의 숫자와 조건을 줄이거나 바꿀 수 있습니다.
그래서 요약만으로 규칙을 판단하지 않습니다.
맥락 압축 요약과 Muse 홈 폴더의 `~/MEMORY.md`가 다르면 Muse 홈 폴더의 `~/MEMORY.md`가 우선합니다.
Muse 홈 폴더의 `~/MEMORY.md` 자체가 훼손됐으면 백업 템플릿 코드 블록과 대조해 복구하고 차이를 보고합니다.
이 규칙 자체도 매 대화에 필요하므로 Muse 홈 폴더의 `~/MEMORY.md` 코드 블록 안에 한 줄로 들어 있습니다.

각 규칙을 한 문장으로 적는 것도 같은 이유입니다.
조건을 다음 줄로 나누면 압축에서 조건만 떨어질 수 있습니다.
짧게 유지하는 것 자체가 방지책입니다.

<!-- h:71c21a -->
## 작업 연속성

지금 작업의 상태는 Muse 홈 폴더의 `~/MEMORY.md`에 넣지 않습니다.
진행 중인 작업의 현재 상태와 다음 할 일은 작업할 로컬 폴더 루트의 `checkpoint.md`가 맡습니다.
`checkpoint.md`의 위치 표는 Muse 홈 폴더의 `~/MEMORY.md` 코드 블록 안에 있습니다.
문서를 읽기 전에도 `checkpoint.md`를 찾을 수 있어야 하기 때문입니다.
`checkpoint.md`의 형식, 갱신 시점, 삭제 시점 원본은 [muse-local-setup-log/GenDocs/Agent/work-rules.ko.md의 작업 연속성 체크포인트 절](../Agent/work-rules.ko.md#작업-연속성-체크포인트)입니다.
작업이 끝나면 `checkpoint.md`를 지웁니다.
끝난 기록을 남기면 다음 에이전트가 낡은 상태를 현재 상태로 읽기 때문입니다.

<!-- h:c58cb2 -->
## 초기화 뒤 순서

기억이 초기화된 에이전트는 muse-local-setup-log/AGENTS.ko.md 하나로 시작합니다.
muse-local-setup-log/GenDocs/Agent/soul.ko.md의 코드 블록을 Muse 홈 폴더의 `~/SOUL.md`에 복사하고, muse-local-setup-log/GenDocs/Agent/memory.ko.md의 코드 블록을 Muse 홈 폴더의 `~/MEMORY.md`에 복사합니다.
그다음 muse-local-setup-log/GenDocs/Agent/work-rules.ko.md와 작업할 로컬 폴더 루트의 `AGENTS.ko.md`를 읽고, `checkpoint.md`를 확인합니다.
자세한 순서는 muse-local-setup-log/AGENTS.ko.md의 기억 초기화 뒤 부트스트랩 절에 있습니다.
