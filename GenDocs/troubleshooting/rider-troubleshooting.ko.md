# Rider 문제 해결

[English](rider-troubleshooting.md)

> 이 프로젝트는 100% AI가 만들었습니다.

> 대상: 에이전트용 문서입니다.

확인된 문제의 원인과 우회 방법만 적습니다.
업데이트 기준은 [에이전트 규칙의 Rider와 MCP](../../AGENTS.ko.md#rider와-mcp)를 따릅니다.

## Markdown 문서 검사

문서만 있는 폴더를 Rider에서 검사하려면 빈 `.slnx` 솔루션을 만들고 Markdown 파일을 명시적으로 등록합니다.
등록 폴더 규칙은 [에이전트 규칙의 공통 문서 규칙](../../AGENTS.ko.md#공통-문서-규칙)을 따릅니다.
`**/*.md` 와일드카드는 시험했지만 Rider가 파일을 솔루션에 포함하지 않았습니다.

Rider의 번들 Markdown 플러그인은 링크, 제목 앵커, 표, 목록 번호 등을 검사합니다.
파일이 솔루션에 포함되지 않으면 `lint_files`가 `File is not included in any project of the current solution`을 반환합니다.

## MCP 검사 결과

2026-12-16 시험에서는 깨진 링크, 제목 앵커, 링크 라벨, 표, 목록 번호를 넣은 파일이 Rider Problems 창에 문제로 표시됐습니다.
그러나 `lint_files`, `get_file_problems`, `get_project_problems`는 빈 결과를 반환했습니다.
즉 편집기 검사는 동작하지만 이 MCP 도구들은 Markdown 검사 결과를 가져오지 못했습니다.

대신 파일을 편집기에서 열고 `rider_tool_window`로 `Problems View`를 읽으면 Problems 창의 항목을 가져올 수 있습니다.
창 ID는 `Problems`가 아니라 `Problems View`입니다.
파일이 열려 있고 Problems 창의 File 탭이 그 파일을 가리켜야 합니다.

## 서식 적용과 Problems 창 읽기

2026-12-16에 `muse` 계정 Rider에서 확인한 내용입니다.

- `reformat_file`의 필수 인자는 `filePath`가 아니라 문자열 배열인 `files`입니다.
  `filePath`로 호출하면 `files`가 없다는 오류로 실패합니다.
- 올바른 `files`와 `rootFolder`로 호출해도, 문서 파일이 현재 솔루션에 속하지 않으면 `Requested files are not part of the current solution or cannot be reformatted` 오류로 실패합니다.
  `muse-local-setup-log` 폴더를 연 상태에서도 같은 오류가 났습니다.
  즉 이 오류가 나면 서식이 적용됐다고 보고하지 않습니다.
  편집기에서 직접 서식을 적용하는 방법은 동작했지만, MCP `reformat_file` 성공은 아직 확인하지 못했습니다.
- `rootFolder`는 지금 열려 있는 프로젝트와 맞아야 합니다.
  열린 프로젝트가 바뀌면 이전 `rootFolder` 호출은 프로젝트를 찾지 못해 실패합니다.
  호출 전에 상태 파일의 `project=` 줄로 지금 열린 프로젝트를 확인합니다.
- 파일을 연 직후 Problems 창을 읽으면 `loading…`만 보일 수 있습니다.
  검사가 끝날 때까지 기다린 뒤 다시 읽습니다.
  2026-12-16 확인에서는 파일을 열고 약 2.5초 기다리면 항목이 보였습니다.
- `open_file_in_editor`로 파일만 여는 것으로는 Problems 창 검사가 시작되지 않을 수 있습니다.
  2026-12-16 확인에서는 `.slnx`에 등록된 Windows-MCP와 muse-local-setup-log 체크리스트에 깨진 링크와 어긋난 표를 넣어도, `open_file_in_editor` 뒤에는 Problems 창의 File 탭이 비어 있었습니다.
  같은 파일을 `open_at_line`으로 열고 기다린 뒤 읽으면 `Cannot resolve file`과 `Table is not correctly formatted`가 표시됐습니다.
  `open_at_line`은 이 플러그인의 도구이므로 프로젝트가 여러 개 열려 있으면 `rootFolder`만이 아니라 `projectPath`로 대상 프로젝트를 지정합니다.
  `projectPath` 없이 호출하면 프로젝트를 특정하라는 오류 문자열이 정상 응답으로 돌아올 수 있습니다.
  빈 결과만으로 문제 없음이라고 판단하기 전에, 깨진 링크를 넣은 대조 파일이 실제로 잡히는지 먼저 확인합니다.
- 실패 보고 규칙은 [작업 규칙의 검증과 보고](../work-rules.ko.md#검증과-보고)를 따릅니다.

## 창 캡처

같은 제목의 Rider 창이 여러 개이면 제목만으로 캡처 대상을 정하지 않습니다.
`Screenshot`의 `window_hwnd`와 `pid`를 함께 지정합니다.
큰 창 핸들에서 나던 `OverflowError: int too long to convert`는 Win32 포인터 크기 타입을 선언하지 않은 것이 원인이었습니다.
타입을 선언해 고쳤고, 작은 핸들 창 캡처는 실제 서버에서 확인했습니다.
2^31을 넘는 핸들은 단위 테스트로만 확인했습니다.
