# Rider 문제 해결

[English](rider-troubleshooting.md)

> 이 프로젝트는 100% AI가 만들었습니다.

## 언제 업데이트하는가

다음 중 하나를 실제로 확인했을 때 이 문서를 업데이트합니다.

- Rider나 MCP 도구의 동작이 이 문서의 설명과 다르게 확인됐을 때.
  Rider 버전이 바뀌거나 플러그인이 업데이트된 뒤 다시 확인한 경우도 포함합니다.
- Rider 문제의 원인과 우회 방법을 새로 확인했을 때.
- 기존 우회 방법이 더 이상 필요 없거나 방법이 바뀌었을 때.
- Markdown 검사 도구의 결과가 달라졌을 때.
  예를 들어 `lint_files`가 빈 결과를 반환하던 동작이 바뀌면 기록합니다.
- 창 캡처, 계정, 인스턴스 구분에서 새로 주의할 점을 확인했을 때.

일회성 오류나 확인하지 않은 추측은 적지 않습니다.
재현하거나 직접 확인한 내용만 적고, 확인한 날짜와 범위를 함께 남깁니다.
한국어 문서를 먼저 고치고 영어 문서를 같은 내용으로 맞춥니다.

## Markdown 문서 검사

문서만 있는 폴더를 Rider에서 검사하려면 빈 `.slnx` 솔루션을 만들고 Markdown 파일을 명시적으로 등록합니다.
등록 폴더는 실제 경로와 같게 둡니다.
예를 들어 `GenDocs/` 문서는 `/GenDocs/`에, 저장소 루트 문서는 `/Solution Items/`에 둡니다.
모든 문서를 `/Solution Items/`에 몰아넣으면 Rider가 실제 폴더를 숨기고 파일명만 평면으로 표시합니다.
새 Markdown 파일을 추가하면 `.slnx`에도 경로를 추가해야 합니다.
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
- 올바른 `files`와 `rootFolder`로 호출해도, 문서 파일이 현재 솔루션에 속하지 않으면
  `Requested files are not part of the current solution or cannot be reformatted` 오류로 실패합니다.
  `muse-local-setup-log` 폴더를 연 상태에서도 같은 오류가 났습니다.
  즉 이 오류가 나면 서식이 적용됐다고 보고하지 않습니다.
  편집기에서 직접 서식을 적용하는 방법은 동작했지만, MCP `reformat_file` 성공은 아직 확인하지 못했습니다.
- `rootFolder`는 지금 열려 있는 프로젝트와 맞아야 합니다.
  열린 프로젝트가 바뀌면 이전 `rootFolder` 호출은 프로젝트를 찾지 못해 실패합니다.
  호출 전에 상태 파일의 `project=` 줄로 지금 열린 프로젝트를 확인합니다.
- 파일을 연 직후 Problems 창을 읽으면 `loading…`만 보일 수 있습니다.
  검사가 끝날 때까지 기다린 뒤 다시 읽습니다.
  2026-12-16 확인에서는 파일을 열고 약 2.5초 기다리면 항목이 보였습니다.
- 호출이 실패하면 로그에만 남기지 말고 완료 보고에 실패한 도구와 오류를 적습니다.
  실패한 단계를 건너뛰고 계속했으면 그 사실도 적습니다.

## 제목과 절 읽기

제목 줄은 `search_regex`에 `^#{1,6} ` 패턴을 사용해 찾을 수 있습니다.
필요한 절은 제목 위치와 다음 제목 위치를 확인한 뒤 그 줄 범위만 읽으면 됩니다.
별도의 절 추출 도구는 필요하지 않습니다.

## 변환 범위

Rider Markdown 검사만으로 PDF 변환까지 해결되지는 않습니다.
Microsoft MarkItDown은 PDF와 Office 문서를 Markdown으로 바꾸는 역변환 도구입니다.
Markdown을 PDF로 바꾸는 기능은 별도로 필요합니다.

## 창 캡처

같은 제목의 Rider 창이 여러 개이면 제목만으로 캡처 대상을 정하지 않습니다.
`Screenshot`의 `window_hwnd`와 `pid`를 함께 지정합니다.
큰 창 핸들에서 나던 `OverflowError: int too long to convert`는 Win32 포인터 크기 타입을 선언하지 않은 것이 원인이었습니다.
타입을 선언해 고쳤고, 작은 핸들 창 캡처는 실제 서버에서 확인했습니다.
2^31을 넘는 핸들은 단위 테스트로만 확인했습니다.
