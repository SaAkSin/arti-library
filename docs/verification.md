# 실행 검증

언어 자료(언어별 칸, 버전별 변화, 코딩 스타일)의 검증 상태는 검증 스크립트의 실행 결과로만 정합니다. 사람이나 에이전트가 손으로 `verified`를 적지 않습니다. 이 문서는 검증 스크립트를 실행하는 방법과 검증 사례를 적는 방법을 설명합니다. Laravel 자료의 검증은 [Laravel 실행 검증](laravel-verification.md)에 있습니다. 공식 앱 스켈레톤과 특정 Laravel 프레임워크 릴리스를 사용하는 사례도 그 문서에 설명합니다.

## 한 번에 실행하기

저장소 루트에서 다음 명령을 실행합니다. 네 언어(PHP·TypeScript·Rust·Python)의 모든 사례를 버전별 실행기로 돌리고, 자료마다 통과·실패·미실행과 이유를 보고합니다.

```sh
python3 tools/verify_examples.py
```

| 옵션 | 하는 일 |
| --- | --- |
| (없음) | 실행하고 보고만 합니다. 자료 파일은 바꾸지 않습니다 |
| `--write` | 실행 결과를 자료의 `verification`과 `verification/results.json`에 기록합니다 |
| `--check` | 실행하지 않고, 자료가 `verification/results.json`의 마지막 결과와 같은지와 그 뒤에 예제·사례가 바뀌지 않았는지 확인합니다([실행하지 않고 확인하기](#실행하지-않고-확인하기)). 실행기가 없어도 됩니다 |
| `--language <언어>` | 그 언어만 실행합니다. 여러 번 쓸 수 있습니다. `--write`와 함께 쓰면 그 언어의 결과만 바꿉니다 |
| `--offline` | 실행기를 내려받지 않습니다(`npx`·`uv python install`·`docker pull`을 하지 않음) |
| `--jobs <수>` | 동시에 돌릴 실행 수. 기본값은 CPU 수입니다 |
| `--json` | 보고를 JSON으로 출력합니다 |

종료 코드는 다음과 같습니다.

- `0`: 기대와 다른 결과가 없습니다. 실행기가 없어 미실행인 칸이 있어도 0입니다(미검증과 이유는 보고에 남습니다).
- `1`: 기대와 다른 결과가 있거나, 자료의 예제가 검증 파일에 없거나, `--check`에서 불일치를 찾았습니다.
- `2`: 사례 정의가 잘못돼 실행을 시작하지 못했습니다.

자료를 바꾼 뒤에는 형식 검사, 실행 검증(`--write`), 테스트 순서로 실행합니다.

```sh
python3 tools/check_format.py
python3 tools/verify_examples.py --write
python3 -m unittest discover -s tests
```

## 판정 규칙

검증 상태를 다는 자료 하나는 `verified`가 되려면 다음을 모두 만족해야 합니다.

1. 그 자료를 대상으로 하는 검증 사례가 하나 이상 있습니다.
2. 모든 사례가 필요한 모든 버전에서 실행됐고, 결과가 기대와 같습니다.
3. 언어별 칸과 코딩 스타일은 자료의 예제(`example`, 대응 수준 `none`이면 `alternative.example`)가 그 자료의 검증 파일 중 하나에 그대로 들어 있습니다. 줄마다 앞뒤 공백은 무시하므로 들여쓰기 깊이는 달라도 됩니다.

조건을 하나라도 못 지키면 `unverified`입니다. 이유는 `verification/results.json`에 남습니다. 기록할 때 `verified_with`에는 실제로 실행한 실행기와 버전(패치 버전까지)을, `checked_on`에는 실행한 날짜를 적습니다.

### 버전별로 무엇을 확인하나

| 사례 | 실행하는 버전과 기대 |
| --- | --- |
| `since` 없음 | 다루는 모든 버전에서 `expect`. 다루는 범위보다 오래된 문법(예: PHP 8.0의 `match`)은 이렇게 범위 안의 모든 버전에서 통과하는지만 봅니다 |
| `since` 있음(새 문법·동작 변경) | 다루는 버전 중 `since`보다 앞선 버전과 **직전 버전**에서는 `before`, 나머지에서는 `expect`. 도입 버전이나 직전 버전이 다루는 범위 밖이면(예: Rust 1.56의 직전 1.55, PHP `match`의 도입 8.0과 직전 7.4) 그 버전도 따로 실행합니다. 직전 버전에서도 통과하는 잘못된 예제는 실패로 잡힙니다 |
| `since`와 `from` 있음 | 기반 문법이 없거나 기대 동작이 다른 더 오래된 버전을 빼고, `from`부터 실행합니다. 도입 버전과 직전 버전은 반드시 실행합니다 |
| `since`와 `through` 있음 | 경고가 뒤 버전에서 오류로 바뀌는 등 판정이 다시 달라질 때 `through`까지 실행합니다. 이 값은 도입 버전보다 앞설 수 없습니다 |
| `mode: style` | 버전과 무관한 스타일 도구를 한 번 실행합니다 |
| TypeScript 스타일만 대상으로 하는 사례 | 대상 규칙의 `versions`에 포함된 컴파일러에서만 실행합니다. `versions`가 없는 규칙은 모든 대상 버전을 사용합니다 |
| `mode: unverified` | 소프트 폐기처럼 실행 결과로 확인할 수 없는 사례입니다. 예제는 유지하고 `note`의 이유를 결과 파일에 기록합니다 |

직전 버전은 `since`가 다루는 버전 목록 안이면 그 앞 항목, 아니면 부 버전에서 1을 뺀 값입니다. 부 버전이 0이면(예: `7.0`) 사례에 `previous`를 적습니다.

## 검증 사례 적기

사례는 언어마다 `verification/<언어>/cases.json`에 적고, 검증 파일은 같은 폴더에 둡니다.

```json
{
  "id": "change-8-5-fcc-in-const-expr",
  "file": "change-8-5-fcc-in-const-expr.php",
  "targets": ["changes/php-8-5-fcc-in-const-expr"],
  "expect": { "result": "pass", "stdout": "4" },
  "since": "8.5",
  "before": { "result": "fail", "output": "Constant expression contains invalid operations" }
}
```

| 필드 | 필수 | 내용 |
| --- | --- | --- |
| `id` | 예 | 사례 식별자. 언어 안에서 유일합니다 |
| `file` | 예 | 검증 파일 이름 |
| `targets` | `facts`가 없을 때 | 검증하는 자료. `cells/<개념>`, `changes/<식별자>`, `styles/<식별자>` |
| `facts` | 아니요 | 확인하는 [미확인] 사실의 식별자(`verification/facts.json`) |
| `mode` | 아니요 | `run`(기본: 실행하고 출력 비교), `compile`(컴파일만), `style`(스타일 도구), `unverified`(미검증 이유 기록) |
| `options` | 아니요 | 언어별 옵션. TypeScript `flags`·`files`·`project`·`emit`, Rust `edition`(기본 `2021`)·`before_edition`·`deny_warnings`, PHP 스타일 `standard`(기본 `PSR12`)·`sniffs`(실행할 규칙 이름 목록) |
| `expect` | `unverified`가 아닐 때 | 기대 결과. `result`는 `pass`(경고 없이 통과)·`fail`(실패)·`warn`(경고와 함께 통과). `stdout`은 기대 출력, `output`은 진단에서 찾을 정규식(`warn`이면 필수) |
| `since` | 아니요 | 도입·변경 버전. 적으면 `before`가 필요합니다 |
| `before` | `since`가 있을 때 | `since` 전 버전의 기대 결과. 모양은 `expect`와 같습니다 |
| `previous` | 아니요 | 직전 버전을 직접 지정합니다 |
| `from` | 아니요 | `since`가 있는 사례의 실행 시작 버전입니다. 부 버전으로 적으며 변경 직전보다 뒤일 수 없습니다 |
| `through` | 아니요 | `since`가 있는 사례의 실행 마지막 버전입니다. 부 버전으로 적으며 도입 버전보다 앞일 수 없습니다 |
| `note` | `unverified`일 때 | 실행으로 확인할 수 없는 구체적인 이유입니다. 이 사례에는 실행 조건이나 `facts`를 쓰지 않습니다 |

[미확인] 사실은 `verification/facts.json`에 적고, 그 사실을 확인하는 사례의 `facts`에 식별자를 넣습니다. 사실은 연결된 사례가 모두 기대대로 나오면 검증됨이 됩니다.

Rust의 edition 전환을 검증할 때는 `options.edition`에 도입 이후의 edition을 지정하고 `before_edition`에 직전까지 실행할 edition을 적습니다. 예를 들어 Rust 1.85의 2024판 변화는 1.84에서 `--edition 2021`, 1.85에서 `--edition 2024`를 사용해 같은 코드의 동작이나 진단을 비교합니다.

Rust의 `compile` 사례에 `typecheck_only`를 켜면 실행 파일을 링크하지 않고 메타데이터까지 컴파일합니다. 도입 전후 중 한쪽에 `warn`을 지정하면 다른 쪽의 `pass`는 그 경고가 나오지 않아야 통과합니다. 산출물의 2024판 서식을 확인할 때는 rustfmt 사례의 `style_edition`도 지정합니다.

외부 크레이트의 공개 타입이 필요한 Rust 사례에는 `options.library`에 보조 Rust 파일의 상대 경로를 적습니다. 주 파일과 같은 사례 디렉터리에서 보조 파일을 먼저 `fixture_aux`라는 일반 라이브러리로 컴파일하고, 주 파일을 컴파일할 때 연결합니다.

### TypeScript 프로젝트 사례

- 단일 파일은 기본으로 `--strict --target es2020`을 적용합니다. `flags`로 `--strict` 대신 사용할 인수를 지정할 수 있습니다.
- `files`에 주 검증 파일과 같은 디렉터리를 기준으로 보조 파일의 상대 경로를 적습니다. 파일 이름과 하위 디렉터리는 실행 작업 폴더에서도 유지됩니다.
- `project`에 지정한 구성 파일은 `files`에 적고 `--project`로 실행합니다. 이 실행에는 기본 `--strict`와 `--target es2020`을 주입하지 않으므로 컴파일러의 실제 기본값을 비교할 수 있습니다.
- `emit`을 지정한 `run` 사례는 node에서 실행하는 대신 출력 디렉터리 안의 지정한 파일 내용을 `stdout`으로 비교합니다. 선언 파일의 타입을 검사할 때 사용할 수 있습니다.

## 실행기 찾기

검증 스크립트는 실행기 위치를 코드에 적지 않고 다음 순서로 찾습니다. 앞에서 찾으면 뒤는 보지 않습니다. 어디서도 찾지 못한 버전의 칸은 미검증으로 남기고 이유를 보고합니다.

| 언어 | 실행기 | 찾는 순서 |
| --- | --- | --- |
| PHP | `php` | 환경 변수 `LIBRARY_RUNTIME_PHP_8_4` → PATH의 `php8.4`·`php84` → `brew --prefix php@8.4` → PATH의 `php`(버전이 맞을 때) → docker 이미지 `php:8.4-cli` |
| PHP 스타일 | PHP_CodeSniffer | `LIBRARY_PHPCS` → PATH의 `phpcs`. `PSR12` 표준으로 검사합니다 |
| Python | `python` | `LIBRARY_RUNTIME_PYTHON_3_12` → `uv python find 3.12`(없으면 `uv python install 3.12`) → PATH의 `python3.12` |
| Python 스타일 | pycodestyle | `LIBRARY_PYCODESTYLE` → PATH의 `pycodestyle` → `uvx pycodestyle` |
| Rust | `rustc` | `LIBRARY_RUNTIME_RUST_1_64` → rustup에 설치된 `1.64` 도구 모음 |
| Rust 스타일 | rustfmt | `LIBRARY_RUSTFMT` → rustup 도구 모음 중 가장 새 버전의 `rustfmt` |
| TypeScript | `tsc` + `node` | `LIBRARY_RUNTIME_TYPESCRIPT_5_4`(tsc 경로) → `npx --package typescript@5.4`. node는 `LIBRARY_NODE` → PATH의 `node` |

PHP는 `php.ini`를 읽지 않고(`-n`) 모든 경고를 표준 오류로 내보내게 실행합니다. TypeScript는 선택한 버전의 `tsc`로 컴파일하고 일반 실행 사례는 node로 실행합니다. TypeScript 7의 npm `tsc`는 node용 시작 프로그램을 통해 네이티브 컴파일러를 실행합니다.

Rust는 버전마다 도구 모음이 필요하고 자동으로 설치하지 않습니다. 하나에 수백 MB가 들므로, 공간이 넉넉한 곳에 `RUSTUP_HOME`을 따로 두고 설치할 수 있습니다.

```sh
rustup toolchain install 1.64 --profile minimal
rustup component add rustfmt --toolchain 1.100
```

PHP_CodeSniffer는 Composer로 설치하고 `LIBRARY_PHPCS`에 실행 파일 경로를 넣거나 PATH에 둡니다.

```sh
composer global require squizlabs/php_codesniffer
```

## 결과 파일

`verification/results.json`은 `--write`가 만든 마지막 실행 결과입니다. 손으로 고치지 않습니다.

자료 하나의 결과와 사실 하나의 결과를 각각 한 줄에 씁니다. 배열을 구분하는 쉼표는 별도 줄에 두기 때문에 자료의 추가 위치에 관계없이 기존 자료의 줄이 그대로 남습니다. 언어별 집계와 검사 날짜도 자료가 담긴 줄과 떨어져 있어 바뀐 자료를 따로 확인할 수 있습니다.

- `languages.<언어>.summary`: 검증됨·미검증·실패 수
- `languages.<언어>.checked_on`: 마지막 실행 날짜
- `languages.<언어>.items[]`: 자료마다 상태, 판정 결과(`outcome`), `verified_with` 또는 미검증 이유(`reasons`), 사례별로 기대대로 나온 버전(`matched`)과 기대와 다른 버전(`mismatched`)·실행하지 못한 버전(`missing`)
- `languages.<언어>.items[].cases[].input_sha256`: TypeScript의 보조 파일·출력 검사 또는 Rust의 보조 라이브러리·edition 비교 사례에서 주 파일·보조 파일·실행 옵션·기대 결과를 나타내는 지문
- `facts[]`: [미확인] 사실마다 상태와 확인한 사례, 미검증 이유

JSON의 필드와 값은 이전 배치와 같습니다. `--language`로 일부 언어만 다시 실행하면 선택한 언어의 결과와 그 언어에 속한 사실을 갱신하고, 이미 기록된 다른 언어의 결과와 사실을 보존합니다.

`python3 tools/verify_examples.py --check`와 테스트(`tests/test_verify_examples.py`)가 자료와 이 파일이 맞는지 확인합니다.

## 실행하지 않고 확인하기

`--check`는 예제를 실행하지 않고 다음을 봅니다. 하나라도 어긋나면 그 자료와 이유를 한 줄씩 출력하고 종료 코드 1로 끝납니다.

| 확인 | 잡는 일 |
| --- | --- |
| 자료의 `verification`이 결과 파일에서 만든 값과 같음 | 손으로 `verified`를 적거나 지움, 실행 결과에 없는 자료를 더함 |
| 검증됨인 자료의 예제가 그 자료의 검증 파일 중 하나에 그대로 들어 있음 | 검증 뒤에 자료의 예제만 바꿈 |
| 검증됨인 자료의 사례와 사례별 실행 목록(버전과 기대 결과)이 결과 파일의 기록과 같음 | 검증 뒤에 사례를 더하거나 뺌, `since`·`previous`나 기대 결과(`result`)를 바꿈, 다루는 버전을 더하거나 뺌 |
| TypeScript 프로젝트·출력 검사 사례와 Rust 보조 라이브러리·edition 비교 사례의 지문이 결과 파일과 같음 | 실행 뒤에 `tsconfig.json`, 보조 파일, 주 파일, 옵션 또는 기대 결과를 바꿈 |

예제나 사례를 바꿨다면 `--write`로 다시 실행해 기록해야 `--check`가 통과합니다. 의미 차이·알아 둘 점·근거 링크처럼 실행으로 확인하지 않는 필드는 바꿔도 다시 실행하지 않아도 됩니다.

위 지문을 사용하지 않는 사례에서 자료의 예제 밖 검증 코드, 기대 출력(`stdout`·`output`), `mode`·`options`만 바꾸면 `--check`가 잡지 못할 수 있습니다. 검증 파일이나 사례를 바꿨다면 `--check`가 통과해도 `--write`로 다시 실행합니다.
