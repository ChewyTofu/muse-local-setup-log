# Rider 문제 해결

[English](rider-troubleshooting.md)

> 이 프로젝트는 100% AI가 만들었습니다.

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
