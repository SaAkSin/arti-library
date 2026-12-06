# Laravel 실행 검증

Laravel 자료(버전별 변경, 권장 관례, 필요한 PHP 버전)의 검증 상태는 검증 스크립트의 실행 결과로만 정합니다. 사람이나 에이전트가 손으로 `verified`를 적지 않습니다. 이 문서는 Laravel 검증을 실행하는 방법과 검증 사례를 적는 방법을 설명합니다. 언어별 실행 범위와 Rust edition 비교는 [실행 검증](verification.md#검증-사례-적기), `tsconfig.json`과 보조 입력이 필요한 사례는 [TypeScript 프로젝트 사례](verification.md#typescript-프로젝트-사례)를 따릅니다.

## 한 번에 실행하기

저장소 루트에서 다음 명령을 실행합니다. 다루는 Laravel 버전을 PHP 버전별로 실제로 설치하고, 모든 사례를 Laravel 버전별로 실행해 자료마다 통과·실패·미실행과 이유를 보고합니다.

```sh
python3 tools/verify_laravel.py
```

| 옵션 | 하는 일 |
| --- | --- |
| (없음) | 실행하고 보고만 합니다. 자료 파일은 바꾸지 않습니다 |
| `--write` | 실행 결과를 자료의 `verification`과 `verification/laravel/results.json`에 기록합니다 |
| `--check` | 실행하지 않고, 자료가 `verification/laravel/results.json`의 마지막 결과와 같은지와 그 뒤에 예제·사례가 바뀌지 않았는지 확인합니다. PHP·Composer가 없어도 됩니다 |
| `--offline` | 내려받지 않습니다. docker 이미지를 받지 않고 Composer는 캐시만 씁니다 |
| `--jobs <수>` | 동시에 돌릴 실행 수. 기본값은 CPU 수입니다. 설치는 Composer 캐시를 지키려고 한 번에 하나씩 합니다 |
| `--json` | 보고를 JSON으로 출력합니다 |

종료 코드는 언어 검증과 같습니다.

- `0`: 기대와 다른 결과가 없습니다. PHP·Composer·네트워크가 없어 미실행인 항목이 있어도 0입니다(미검증과 이유는 보고에 남습니다).
- `1`: 기대와 다른 결과가 있거나, 자료의 예제가 검증 파일에 없거나, `--check`에서 불일치를 찾았습니다.
- `2`: 사례 정의가 잘못돼 실행을 시작하지 못했습니다.

Laravel 자료를 바꾼 뒤에는 형식 검사, Laravel 검증(`--write`), 테스트 순서로 실행합니다.

```sh
python3 tools/check_format.py
python3 tools/verify_laravel.py --write
python3 -m unittest discover -s tests
```

처음 실행하면 Laravel과 의존 패키지를 내려받으므로 몇 분이 걸릴 수 있습니다. 설치는 실행할 때마다 임시 폴더에 새로 하고 끝나면 지웁니다. 내려받은 패키지는 Composer 캐시에 남아 다음 실행이 빨라집니다.

## 무엇을 확인하나

### 필요한 PHP 버전

`runtime-requirements.json`의 항목마다 검증 사례를 따로 적지 않습니다. 스크립트가 자료의 `minimum`을 읽어 두 번 설치합니다.

| 설치 | 기대 |
| --- | --- |
| 그 Laravel 버전을 `minimum` PHP에서 설치 | 설치되고, 설치한 Laravel을 그 PHP로 불러와 실행할 수 있습니다(`verification/laravel/install-probe.php`). 설치된 Laravel의 주 버전도 맞아야 합니다 |
| 그 Laravel 버전을 바로 앞 PHP 부 버전에서 설치 | Composer가 PHP 버전 조건 때문에 설치를 거부합니다. 이 거부를 "실패(기대대로)"로 기록합니다 |

두 기대가 모두 맞아야 `verified`입니다. 바로 앞 PHP에서도 설치되면 자료의 최소 버전이 틀린 것이므로 실패로 보고합니다. 바로 앞 버전은 `8.3`이면 `8.2`처럼 부 버전에서 1을 뺀 값입니다. 부 버전이 0이면(예: `8.0`) 사례 파일의 `requirement_previous`에 적습니다.

PHP 버전 조건이 아닌 이유로 설치가 거부되면(예: 확장 모듈 없음) 기대한 실패가 아니므로 실패로 보고합니다. 네트워크 오류처럼 Composer가 의존성 해결을 끝내지 못하면 미실행으로 두고 이유를 남깁니다. Composer는 의존성을 풀지 못했을 때 종료 코드 2로 끝나므로, 2는 설치 거부로, 그 밖의 실패는 환경 문제로 나눕니다.

설치는 세 단계로 합니다.

1. 의존성 해결: 확인할 PHP 버전으로 Composer를 실행합니다(`composer update --no-install`). PHP 버전이 맞지 않으면 여기서 거부됩니다.
2. 파일 받기: 만든 잠금 파일대로 이 PC의 Composer가 파일을 받습니다(`composer install`). 공식 PHP docker 이미지에는 압축 해제 도구가 없어서 이 단계만 이 PC의 Composer로 합니다. PHP 버전 판정은 1단계에서 이미 끝났으므로 플랫폼 조건은 다시 보지 않습니다.
3. 실행: 확인할 PHP 버전으로 설치한 Laravel을 불러옵니다.

검증용 임시 설치는 Composer의 보안 공지 차단(`audit.block-insecure`)을 끕니다. 보안 지원이 끝난 과거 버전(예: 12의 직전인 11)과 과거 릴리스까지 포함해 판정하기 위해서입니다. 실제 애플리케이션 설정과는 관계가 없습니다.

### 버전별 변경과 권장 관례

언어 사례의 `from`과 `mode: unverified`는 [언어 실행 검증](verification.md#검증-사례-적기)에서 사용합니다. Laravel에는 아래의 사례 필드와 버전별 판정을 적용합니다.

사례는 `verification/laravel/cases.json`의 `cases`에 적습니다. 사례 파일의 `php`에 적은 PHP 버전 하나로, 다루는 Laravel 버전마다 설치한 Laravel을 불러와 검증 파일을 실행합니다.

| 사례 | 실행하는 버전과 기대 |
| --- | --- |
| `since` 없음 | 다루는 모든 Laravel 버전에서 `expect` |
| `since` 있음 | 다루는 버전 중 `since`보다 앞선 버전과 **직전 버전**에서는 `before`, 나머지에서는 `expect`. 직전 버전이 다루는 범위 밖이면(예: 12의 직전 11) 그 버전도 따로 설치해 실행합니다 |
| `mode: application` | 프레임워크에 더해 해당 버전의 공식 `laravel/laravel` 앱 스켈레톤을 설치합니다. 앱의 기본 설정을 읽어 Laravel에서 실행하고, `since`가 있으면 직전 앱 버전도 비교합니다 |
| `releases` 있음 | `run` 사례에서 지정한 주 버전만 정확한 릴리스로 고정합니다. 나머지 주 버전은 평소처럼 최신 패치를 설치합니다 |
| `mode: style` | Laravel Pint(`laravel/pint` 1.x)를 기본 프리셋으로 한 번 실행합니다(`pint --test`). 지킨 예제는 통과, 어긴 예제는 그 규칙 이름과 함께 실패해야 합니다 |

새 작성법은 도입 버전에서 통과하고 직전 버전에서 실패하는지, 동작 변경은 두 버전의 실행 결과가 기대대로 다른지 확인합니다. 바뀐 이름처럼 옛 작성법이 새 버전에서 경고를 내면 `warn`으로 그 경고 문구를 확인합니다.

자료의 예제는 그 자료를 대상으로 하는 검증 파일 중 하나에 그대로 들어 있어야 합니다. 권장 관례는 `example`, 버전별 변경은 이전 작성법의 `previous.example`(있을 때)을 봅니다. 줄마다 앞뒤 공백은 무시합니다.

## 검증 사례 적기

```json
{
  "php": "8.3",
  "facts": [
    {
      "id": "laravel-13-php-minimum",
      "statement": "Laravel 13의 PHP 최소 버전은 8.3이다",
      "targets": ["runtime_requirements/13"],
      "origin": "issue"
    }
  ],
  "cases": [
    {
      "id": "container-call-nullable-default",
      "file": "change-13-container-call-nullable.php",
      "targets": ["changes/laravel-13-container-call-nullable-default"],
      "expect": { "result": "pass", "stdout": "nullable 기본값: null\n기본값 없음: ReportClock" },
      "since": "13",
      "before": { "result": "pass", "stdout": "nullable 기본값: ReportClock\n기본값 없음: ReportClock" }
    }
  ]
}
```

| 필드 | 필수 | 내용 |
| --- | --- | --- |
| `php` | 예 | 버전별 변경·권장 관례 사례를 실행할 PHP 부 버전. 다루는 Laravel 버전과 직전 버전이 모두 지원하는 버전을 고릅니다 |
| `requirement_previous` | 아니요 | 필요한 PHP 버전의 바로 앞 버전을 직접 지정합니다. 예: `{"12": "7.4"}` |
| `facts` | 아니요 | [미확인] 사실. `targets`의 자료가 모두 검증됨이면 검증됨입니다 |
| `cases[].id` | 예 | 사례 식별자. `install-`로 시작하는 이름은 스크립트가 만드는 설치 사례가 씁니다 |
| `cases[].file` | 예 | 검증 파일 이름. 같은 폴더에 둡니다 |
| `cases[].targets` | 예 | 검증하는 자료. `changes/<식별자>`, `practices/<식별자>`. 필요한 PHP 버전은 적지 않습니다 |
| `cases[].mode` | 아니요 | `run`(기본: Laravel 버전별 실행), `application`(공식 앱 스켈레톤 설치 및 실행), `style`(Pint 검사) |
| `cases[].expect` | 예 | 기대 결과. 모양은 [언어 검증의 `expect`](verification.md#검증-사례-적기)와 같습니다 |
| `cases[].since` | 아니요 | 도입·변경 버전. 적으면 `before`가 필요합니다 |
| `cases[].before` | `since`가 있을 때 | `since` 전 버전의 기대 결과 |
| `cases[].previous` | 아니요 | 직전 Laravel 버전을 직접 지정합니다. `since`가 다루는 첫 버전이면 꼭 적습니다(예: `"11"`) |
| `cases[].releases` | 아니요 | `run` 사례에서 역사적 변경을 재현할 때만 씁니다. 설치할 주 버전과 정식 릴리스를 연결합니다. 예: `{"12": "12.0.1"}` |

검증 파일은 `<?php`로 시작하는 보통 PHP 파일입니다. 스크립트가 설치한 프로젝트의 `vendor/autoload.php`를 먼저 불러오므로(`auto_prepend_file`) 파일 안에서 `require`하지 않습니다. 애플리케이션 전체를 띄우지 않고 필요한 구성 요소만 직접 만들어 씁니다. `application` 사례에서는 설치한 스켈레톤의 경로를 `Composer\\InstalledVersions::getInstallPath('laravel/laravel')`로 찾습니다.

## 실행기 찾기

| 도구 | 찾는 순서 |
| --- | --- |
| PHP | 언어 검증과 같습니다. 환경 변수 `LIBRARY_RUNTIME_PHP_8_3` → PATH의 `php8.3`·`php83` → `brew --prefix php@8.3` → PATH의 `php`(버전이 맞을 때) → docker 이미지 `php:8.3-cli` |
| Composer | 환경 변수 `LIBRARY_COMPOSER` → PATH의 `composer` |

Composer는 PHP 스크립트(`composer.phar`)여야 합니다. 확인할 PHP 버전으로 같은 Composer를 실행하기 때문입니다. 셸 스크립트로 감싼 `composer`라면 `LIBRARY_COMPOSER`에 phar 파일 경로를 넣습니다. docker 이미지로 실행할 때는 phar를 임시 폴더에 복사해 컨테이너에 연결하고, 이 PC의 Composer 캐시 폴더도 연결해 함께 씁니다. 컨테이너는 실행이 끝나면 지워집니다(`--rm`).

PHP는 `php.ini`를 읽지 않고(`-n`) 모든 경고를 표준 오류로 내보내게 실행합니다. PC마다 다른 확장 설정이 경고를 내 결과를 흔들지 않게 하려는 것입니다.

## 결과 파일

`verification/laravel/results.json`은 `--write`가 만든 마지막 실행 결과입니다. 손으로 고치지 않습니다.

- `summary`: 검증됨·미검증·실패 수
- `items[]`: 자료마다 상태, `verified_with` 또는 미검증 이유(`reasons`), 사례별로 기대대로 나온 실행(`matched`)과 기대와 다른 실행(`mismatched`)·실행하지 못한 실행(`missing`). 설치 사례는 `Laravel 13 · PHP 8.2:fail`처럼 Laravel·PHP 버전과 결과를 적습니다
- `facts[]`: [미확인] 사실마다 상태와 대상, 미검증 이유

`verified_with`에는 실제로 실행한 PHP(패치 버전까지), 설치된 Laravel(`laravel`), 앱 스켈레톤(`laravel-skeleton`), Pint(`pint`)의 버전을 적습니다. 필요한 PHP 버전은 설치가 거부된 바로 앞 PHP 버전도 함께 적습니다.

`python3 tools/verify_laravel.py --check`와 테스트(`tests/test_verify_laravel.py`)가 자료와 이 파일이 맞는지 확인합니다.

`--check`가 보는 것과 잡지 못하는 것은 [언어 검증의 실행하지 않고 확인하기](verification.md#실행하지-않고-확인하기)와 같습니다. Laravel에서는 여기에 더해 다음 변경도 잡습니다.

- 필요한 PHP 버전의 `minimum`이나 `requirement_previous`를 바꿈(설치 사례가 달라집니다)
- 사례 파일의 `php`, 실행에 사용할 앱 스켈레톤 여부 또는 `releases`의 릴리스를 바꿈
- 버전별 변경의 이전 작성법 예제(`previous.example`)를 바꿈
