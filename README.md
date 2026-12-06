# arti-library

> Arti Flow의 Library가 읽는 개발 참고 자료의 원본 저장소입니다.

같은 개념을 PHP, TypeScript, Rust, Python에서 어떻게 표현하는지 비교할 수 있습니다. 언어별 예제와 버전별 변화, 코딩 스타일을 담고 있으며, Laravel은 버전별 변경, 권장 방식, 필요한 PHP 버전을 다룹니다. 데이터베이스는 자료 분류에 포함되지만 현재 등록된 자료는 없습니다.

사람은 Arti Flow의 **Library** 화면에서 자료를 보고, 코딩 에이전트는 PC의 **Library MCP**를 통해 같은 자료를 읽습니다. 이 저장소에는 원본 자료와 검사 도구가 들어 있습니다. Flow 앱이나 MCP 서버를 설치하는 저장소는 아닙니다.

## 시작하기

자료만 보려면 GitHub에서 [library.json](library.json)을 여세요. Library가 가장 먼저 읽는 파일로, 자료 형식 버전과 항목별 파일 위치가 들어 있습니다.

내 PC에서 예제를 실행하거나 자료를 검사하려면 Git과 Python 3가 필요합니다. 추가 Python 패키지는 설치하지 않아도 됩니다.

```sh
git clone https://github.com/SaAkSin/arti-library.git
cd arti-library
```

## 첫 예제 실행하기

[개념 목록](data/concepts.json)에서 `anonymous-function`을 찾으면 ‘이름 없는 함수 만들기’를 볼 수 있습니다. 같은 식별자로 [Python 자료](data/languages/python/cells.json)와 [TypeScript 자료](data/languages/typescript/cells.json)에서 각 언어의 설명과 예제를 찾아보세요.

저장소 루트에서 [Python 예제](verification/python/anonymous_function_example.py)를 실행합니다.

```sh
python3 verification/python/anonymous_function_example.py
```

문자열이 짧은 것부터 정렬되어 `['a', 'bb', 'ccc']`가 출력됩니다.

## 자료 검사하기

저장소 루트에서 아래 명령으로 자료의 형식과 파일 사이의 참조가 맞는지 확인할 수 있습니다. 이 검사는 네트워크를 쓰지 않습니다.

```sh
python3 tools/check_format.py
```

문제가 없으면 `형식 검사 통과`와 함께 검사한 파일 수와 형식 버전이 표시됩니다. 문제가 있으면 오류가 난 파일과 JSON 안의 위치를 알려 줍니다. [형식 검사 상세 안내](docs/format.md#형식-검사)

형식 검사는 예제를 실행하지 않습니다. 예제를 다시 실행하려면 대상 버전의 실행기가 필요합니다. [언어 실행 검증](docs/verification.md)과 [Laravel 설치·실행 검증](docs/laravel-verification.md)에서 실행기 준비와 결과 기록 방법을 확인하세요. 두 검증 도구의 `--check`는 예제를 실행하지 않고, 자료가 마지막 결과 파일과 일치하는지와 그 뒤에 예제나 검증 사례가 바뀌지 않았는지 확인합니다.

## 변경 내역과 프로젝트 문서

- [변경 내역](https://github.com/SaAkSin/arti-library/commits/main/)에서 어떤 자료와 검증이 추가됐는지 볼 수 있습니다.
- [프로젝트 안내 문서](docs/README.md)에서 [Library 원본 형식](docs/format.md)과 운영·검증 방법을 찾아볼 수 있습니다.

## 기여하기

자료가 비어 있거나 설명이 틀렸다면 [GitHub 이슈](https://github.com/SaAkSin/arti-library/issues)에 항목 이름, 대상 버전, 확인할 수 있는 근거를 남겨 주세요.

직접 고치려면 [저장소 작업 안내](AGENTS.md)를 먼저 읽어 주세요. 설명과 예제는 직접 쓰고 공식 원문은 링크로 남깁니다. `verified`는 손으로 적지 않고 검증 스크립트의 실행 결과로만 기록합니다.
