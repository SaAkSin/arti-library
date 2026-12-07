# Flow 동기화 한도

Flow는 Library 적용 후보로 확인한 `main` 커밋의 재귀 Git 트리 전체를 검사합니다. 세 한도 중 하나라도 초과하면 새 적용 시도를 실패로 기록하고, 화면과 Library MCP는 이전에 적용된 자료를 계속 사용합니다. [Flow의 Git 트리 조회](https://github.com/SaAkSin/arti-flow/blob/1f26fabe16b8a581eaeb86d2ce75cc00d491c245/app/Domain/Library/LibraryGithub.php#L36-L50), [적용 실패 처리](https://github.com/SaAkSin/arti-flow/blob/1f26fabe16b8a581eaeb86d2ce75cc00d491c245/app/Domain/Library/LibrarySync.php#L27-L59)

| 항목 | 한도 | 세는 대상 |
| --- | ---: | --- |
| Git 트리 항목 | 3,000개 | 파일과 하위 디렉터리를 경로마다 한 번씩 셉니다. 저장소 루트는 제외합니다. |
| 파일 하나의 크기 | 4,194,304바이트 | 가장 큰 일반 파일의 Git blob 크기입니다. |
| 전체 파일 크기 | 16,777,216바이트 | 일반 파일의 Git blob 크기를 경로별로 합산합니다. 동일한 blob을 가리키는 파일도 경로마다 합산합니다. |

세 값 모두 한도와 같으면 통과합니다. `verification/`의 검증 사례와 결과 파일도 Git이 추적하면 포함합니다. 디렉터리는 항목 수에만 반영합니다. [Flow의 한도 정의와 Git 트리 검사](https://github.com/SaAkSin/arti-flow/blob/1f26fabe16b8a581eaeb86d2ce75cc00d491c245/app/Domain/Library/LibraryArchive.php#L99-L129)

## 로컬에서 검사하기

커밋에 넣을 변경을 스테이징한 뒤 저장소 루트에서 다음 명령을 실행합니다.

```sh
python3 tools/check_format.py
```

JSON 형식 검사는 기존대로 작업 파일을 읽습니다. 형식이 올바르면 로컬 Git으로 다음 커밋의 인덱스에 담긴 파일과 크기를 읽어 세 한도를 검사합니다. 스테이징 뒤에 수정한 작업 파일은 다시 스테이징할 때 한도에 반영됩니다. 줄바꿈이나 Git 필터가 내용을 바꾼 경우에는 저장된 원래 blob의 바이트를 셉니다. 희소 체크아웃으로 디스크에 없는 추적 파일도 포함합니다. [Git의 인덱스 비교](https://git-scm.com/docs/git-diff), [Git 객체의 크기 조회](https://git-scm.com/docs/git-cat-file)

추적하지 않는 파일과 `git add -N`으로 추가 의도만 기록한 파일, 추적 파일이 없는 빈 폴더, 제거를 스테이징한 경로는 제외합니다. 이미 추적하거나 강제로 추가한 파일은 무시 규칙에 걸려도 인덱스에 들어 있으므로 포함합니다. 인덱스의 병합 충돌이나 Flow에서 허용하는 일반 파일이 아닌 Git 항목, 로컬에서 읽을 수 없는 blob은 확인 실패로 알립니다. Git 인덱스가 없는 독립 복사본의 `--root` 검사에서는 기존 JSON 형식 검사만 실행합니다.

한도 이내이면 세 사용량을 출력하고 종료 코드 0으로 끝납니다. 한도의 80% 이상이면 항목별 경고를 출력합니다. 하나라도 초과하면 해당 한도와 사용량, 초과분을 출력하고 종료 코드 1로 끝납니다. 이 계산은 로컬에서 이루어집니다. Flow는 실제 적용 시 원격 커밋과 압축본을 별도로 대조합니다. [Flow의 압축본 검증](https://github.com/SaAkSin/arti-flow/blob/1f26fabe16b8a581eaeb86d2ce75cc00d491c245/app/Domain/Library/LibraryArchive.php#L25-L94)
