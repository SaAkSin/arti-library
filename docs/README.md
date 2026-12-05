# 프로젝트 안내 문서

이 목록은 arti-library 저장소의 자료 형식과 작업 방법을 연결합니다.

## 자료 형식과 검사

- [Library 원본 형식 1.0](format.md) — 진입 파일, 영역·분류·개념·언어별 칸·버전별 변화·코딩 스타일·권장 관례·참고자료·필요한 언어 버전의 필드와 허용 값, 형식 버전 규칙입니다.
- [형식 검사 실행하기](format.md#형식-검사) — `python3 tools/check_format.py`의 출력과 검사하는 위반 목록입니다.

## 실행 검증

- [실행 검증](verification.md) — `python3 tools/verify_examples.py`로 언어 예제를 버전별 실행기로 돌려 검증 상태를 정하는 방법, 검증 사례 형식, 실행기 찾는 순서와 결과 파일입니다.
- [Laravel 실행 검증](laravel-verification.md) — `python3 tools/verify_laravel.py`로 Laravel을 PHP 버전별로 실제 설치하고 버전별 변경·권장 관례·필요한 PHP 버전을 검증하는 방법, 사례 형식, 실행기 찾는 순서와 결과 파일입니다.
- [Laravel 실행 검증](laravel-verification.md) — `python3 tools/verify_laravel.py`로 Laravel을 PHP 버전별로 실제 설치해 필요한 PHP 버전을 확인하고, 버전별 변경·권장 관례 사례를 Laravel 버전별로 실행하는 방법, 사례 형식과 결과 파일입니다.

## 작업 기록

- [반복 오류를 막는 교훈](engineering/durable-lessons.md) — 같은 문제를 다시 만들지 않기 위한 원인·예방·확인 방법입니다.
