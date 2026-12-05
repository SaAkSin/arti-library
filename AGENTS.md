# 저장소 작업 안내

이 저장소는 Arti Flow의 **Library**가 읽는 언어·프레임워크·데이터베이스 참고 자료의 원본입니다. 사람은 Flow 화면에서, 코딩 에이전트는 PC의 Library MCP로 같은 자료를 읽습니다.

## 작성 규칙

- 문서, 자료의 설명 문장, 코드 주석, 로그와 사용자 메시지는 한국어로 씁니다. 코드와 문법 키워드, 고유 이름은 원래 표기를 씁니다.
- Git 커밋 메시지와 PR 본문도 한국어로 씁니다.
- 예제는 직접 씁니다. 공식 문서의 문장이나 예제를 옮기지 않고, 근거는 링크로 남깁니다.
- 공개 저장소입니다. 로컬 절대 경로, 홈 폴더, 계정별 정보, 비밀값을 커밋·이슈·PR에 넣지 않습니다.
- 자료 형식은 [Library 원본 형식](docs/format.md)을 따릅니다. 필드의 뜻을 바꾸려면 형식 버전을 올리고, 이 형식을 읽는 arti-flow·skills 작업에 알립니다.

## 형식 검사

자료를 바꾼 뒤에는 저장소 루트에서 형식 검사를 실행합니다. 네트워크 없이 Python 표준 라이브러리만 씁니다.

```sh
python3 tools/check_format.py
```

위반이 있으면 `파일#/JSON-포인터: 내용`을 출력하고 0이 아닌 종료 코드로 끝납니다. 검사기를 바꿨다면 테스트도 실행합니다.

```sh
python3 -m unittest discover -s tests
```

## 실행 검증

언어 자료의 검증 상태는 검증 스크립트의 실행 결과로만 정합니다. 손으로 `verified`를 적지 않습니다. 언어 자료나 `verification/`의 검증 사례를 바꿨다면 버전별 실행기로 다시 실행해 결과를 기록합니다.

```sh
python3 tools/verify_examples.py --write
```

실행기를 찾는 방법, 사례를 적는 형식과 판정 규칙은 [실행 검증](docs/verification.md)에 있습니다. 실행기 없이 자료가 마지막 실행 결과와 같은지만 볼 때는 `python3 tools/verify_examples.py --check`를 씁니다.

Laravel 자료나 `verification/laravel/`의 사례를 바꿨다면 `python3 tools/verify_laravel.py --write`로 다시 설치·실행해 기록합니다. 방법은 [Laravel 실행 검증](docs/laravel-verification.md)에 있습니다.

Laravel 자료나 `verification/laravel/`의 사례를 바꿨다면 Laravel을 PHP 버전별로 실제 설치해 다시 실행합니다. 실행 방법은 [Laravel 실행 검증](docs/laravel-verification.md)에 있고, 마지막 결과와 같은지만 볼 때는 `--check`를 씁니다.

```sh
python3 tools/verify_laravel.py --write
```

## 프로젝트 문서 찾기

- [프로젝트 안내 문서](docs/README.md): 형식과 운영 방법을 찾는 첫 목록
- [반복 오류를 막는 교훈](docs/engineering/durable-lessons.md): 같은 문제를 다시 만들지 않기 위한 원인·예방·확인 방법

아래 블록은 자동화가 문서 위치를 찾는 데 사용하므로 키, 명령과 읽기 순서를 바꾸지 않습니다.

<!-- arti-project-index/v1
wiki-index: docs/README.md
durable-lessons: docs/engineering/durable-lessons.md
query-command: python3 "$ARTI_DOCS/scripts/project_knowledge.py" query --repo . --terms <terms>
lint-command: python3 "$ARTI_DOCS/scripts/lint_docs.py" --repo . --require-project-index
read-order: AGENTS.md -> wiki-index -> matched-pages
-->
