#!/usr/bin/env python3
"""Library 원본 형식 검사.

저장소 루트의 진입 파일(library.json)에서 시작해 모든 자료 파일을 읽고,
docs/format.md에 정의한 형식을 지키는지 확인한다. 네트워크를 쓰지 않는다.

사용법:
    python3 tools/check_format.py [--root 저장소-루트]

위반이 있으면 `파일#/JSON-포인터: 내용` 형식으로 한 줄씩 출력하고 종료 코드 1로 끝난다.
형식이 올바르면 Git 인덱스의 Flow 동기화 한도도 검사하고 사용량을 출력한다.
Git 작업 사본 밖에서는 기존 형식 검사만 실행한다.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Dict, List, Optional, Tuple
from urllib.parse import urlsplit

ENTRY_FILE = "library.json"

# 이 검사기가 아는 형식 버전. 주 버전이 다르거나 부 버전이 더 높으면 검사하지 않는다.
FORMAT_MAJOR = 1
FORMAT_MINOR = 0

# Flow의 LibraryArchive가 Git 트리에 적용하는 한도.
FLOW_ENTRY_LIMIT = 3_000
FLOW_FILE_LIMIT = 4 * 1024 * 1024
FLOW_TOTAL_LIMIT = 16 * 1024 * 1024
FLOW_WARNING_PERCENT = 80

CATEGORY_IDS = ("language", "framework", "database")

# 분류별로 항목이 반드시 가져야 하는 자료 파일 종류
CATEGORY_FILE_KINDS: Dict[str, Tuple[str, ...]] = {
    "language": ("cells", "changes", "styles", "references"),
    "framework": ("changes", "practices", "references", "runtime_requirements"),
    "database": (),
}

AREA_COUNT = 22

CORRESPONDENCE_LEVELS = ("same", "similar", "none")
CHANGE_KINDS = ("added", "changed", "deprecated", "removed")
VERIFICATION_STATUSES = ("verified", "unverified")
REFERENCE_KINDS = ("documentation", "changes")

ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ID_MAX_LENGTH = 64
# 자료의 버전: 주 버전 또는 주.부 버전(예: 13, 8.4, 1.100)
DATA_VERSION_PATTERN = re.compile(r"^(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*))?$")
# 검증에 쓴 실행기 버전: 패치 버전까지 허용(예: 8.4.1)
RUNTIME_VERSION_PATTERN = re.compile(r"^(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){0,2}$")
FORMAT_VERSION_PATTERN = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
DATE_PATTERN = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")

MISSING = object()


def version_key(value: str) -> Tuple[int, ...]:
    """버전 문자열을 숫자 튜플로 바꾼다. 1.100은 1.99보다 크다."""
    return tuple(int(part) for part in value.split("."))


def pointer_join(pointer: str, token: Any) -> str:
    text = str(token).replace("~", "~0").replace("/", "~1")
    return f"{pointer}/{text}"


class Violation:
    def __init__(self, file: str, pointer: str, message: str) -> None:
        self.file = file
        self.pointer = pointer
        self.message = message

    def __str__(self) -> str:
        return f"{self.file}#{self.pointer or '/'}: {self.message}"


class _DuplicateKeyCollector:
    """json.loads의 object_pairs_hook. 한 객체 안의 같은 키를 모은다."""

    def __init__(self) -> None:
        self.duplicates: List[str] = []

    def __call__(self, pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        result: Dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                self.duplicates.append(key)
            result[key] = value
        return result


Validator = Callable[[str, str, Any], bool]


class Checker:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.violations: List[Violation] = []
        self.files_checked = 0
        self.area_numbers: set = set()
        self.concept_ids: set = set()
        self.items: Dict[str, Dict[str, Any]] = {}  # 항목 식별자 → {"category", "versions", "runtime"}
        # 기준 파일을 읽지 못하면 그 파일을 가리키는 참조 검사를 건너뛴다(같은 원인의 위반을 반복하지 않음).
        self.areas_loaded = False
        self.categories_loaded = False
        self.concepts_loaded = False

    # ------------------------------------------------------------------
    # 보고와 공통 검사

    def report(self, file: str, pointer: str, message: str) -> None:
        self.violations.append(Violation(file, pointer, message))

    def check_object(
        self,
        file: str,
        pointer: str,
        value: Any,
        required: Dict[str, Validator],
        optional: Optional[Dict[str, Validator]] = None,
        forbidden: Optional[Dict[str, str]] = None,
    ) -> bool:
        """객체의 필수·선택 필드를 검사한다. 객체가 아니면 False."""
        optional = optional or {}
        forbidden = forbidden or {}
        if not isinstance(value, dict):
            self.report(file, pointer, "객체여야 합니다")
            return False
        for key in required:
            if key not in value:
                self.report(file, pointer, f"필수 필드가 없습니다: {key}")
        for key, field_value in value.items():
            field_pointer = pointer_join(pointer, key)
            if key in forbidden:
                self.report(file, field_pointer, forbidden[key])
            elif key in required:
                required[key](file, field_pointer, field_value)
            elif key in optional:
                optional[key](file, field_pointer, field_value)
            else:
                self.report(file, field_pointer, f"형식에 없는 필드입니다: {key}")
        return True

    def text(self, file: str, pointer: str, value: Any) -> bool:
        if not isinstance(value, str) or not value.strip():
            self.report(file, pointer, "비어 있지 않은 문자열이어야 합니다")
            return False
        return True

    def text_list(self, file: str, pointer: str, value: Any) -> bool:
        if not isinstance(value, list):
            self.report(file, pointer, "문자열 배열이어야 합니다")
            return False
        ok = True
        for index, entry in enumerate(value):
            ok = self.text(file, pointer_join(pointer, index), entry) and ok
        return ok

    def non_empty_text_list(self, file: str, pointer: str, value: Any) -> bool:
        if not self.text_list(file, pointer, value):
            return False
        if not value:
            self.report(file, pointer, "항목이 하나 이상 있어야 합니다")
            return False
        return True

    def identifier(self, file: str, pointer: str, value: Any) -> bool:
        if (
            not isinstance(value, str)
            or len(value) > ID_MAX_LENGTH
            or not ID_PATTERN.match(value)
        ):
            self.report(
                file,
                pointer,
                f"식별자는 소문자·숫자와 하이픈(-)으로 된 {ID_MAX_LENGTH}자 이하 문자열이어야 합니다: {value!r}",
            )
            return False
        return True

    def data_version(self, file: str, pointer: str, value: Any) -> bool:
        if not isinstance(value, str) or not DATA_VERSION_PATTERN.match(value):
            self.report(file, pointer, f"버전은 '13'이나 '8.4' 같은 주 또는 주.부 버전 문자열이어야 합니다: {value!r}")
            return False
        return True

    def nullable_data_version(self, file: str, pointer: str, value: Any) -> bool:
        return value is None or self.data_version(file, pointer, value)

    def runtime_version(self, file: str, pointer: str, value: Any) -> bool:
        if not isinstance(value, str) or not RUNTIME_VERSION_PATTERN.match(value):
            self.report(file, pointer, f"실행기 버전은 '8.4.1' 같은 숫자 버전 문자열이어야 합니다: {value!r}")
            return False
        return True

    def url(self, file: str, pointer: str, value: Any) -> bool:
        if isinstance(value, str):
            parts = urlsplit(value)
            if parts.scheme == "https" and parts.netloc and " " not in value:
                return True
        self.report(file, pointer, f"https 주소여야 합니다: {value!r}")
        return False

    def date(self, file: str, pointer: str, value: Any) -> bool:
        if isinstance(value, str) and DATE_PATTERN.match(value):
            try:
                datetime.date.fromisoformat(value)
                return True
            except ValueError:
                pass
        self.report(file, pointer, f"날짜는 YYYY-MM-DD 형식이어야 합니다: {value!r}")
        return False

    def enum(self, allowed: Tuple[str, ...], label: str) -> Validator:
        def validate(file: str, pointer: str, value: Any) -> bool:
            if value not in allowed:
                self.report(
                    file,
                    pointer,
                    f"허용되지 않은 {label}입니다: {value!r} (허용 값: {', '.join(allowed)})",
                )
                return False
            return True

        return validate

    def array(self, file: str, pointer: str, value: Any) -> bool:
        if not isinstance(value, list):
            self.report(file, pointer, "배열이어야 합니다")
            return False
        return True

    # ------------------------------------------------------------------
    # 자료 묶음

    def sources(self, required_non_empty: bool) -> Validator:
        def validate(file: str, pointer: str, value: Any) -> bool:
            if not self.array(file, pointer, value):
                return False
            if required_non_empty and not value:
                self.report(file, pointer, "근거 링크가 하나 이상 있어야 합니다")
                return False
            for index, entry in enumerate(value):
                self.check_object(
                    file,
                    pointer_join(pointer, index),
                    entry,
                    required={"title": self.text, "url": self.url},
                )
            return True

        return validate

    def verification(self, file: str, pointer: str, value: Any) -> bool:
        if not self.check_object(
            file,
            pointer,
            value,
            required={"status": self.enum(VERIFICATION_STATUSES, "검증 상태")},
            optional={"verified_with": self.verified_with, "checked_on": self.date},
        ):
            return False
        if value.get("status") == "verified":
            # 검증됨은 검증 스크립트의 실행 결과로만 단다. 어떤 실행기로 확인했는지가 있어야 한다.
            if "verified_with" not in value:
                self.report(file, pointer, "검증 상태가 verified이면 검증한 실행기(verified_with)가 하나 이상 있어야 합니다")
        else:
            for key in ("verified_with", "checked_on"):
                if key in value:
                    self.report(file, pointer_join(pointer, key), f"{key}는 검증 상태가 verified일 때만 적습니다")
        return True

    def verified_with(self, file: str, pointer: str, value: Any) -> bool:
        if not self.array(file, pointer, value):
            return False
        if not value:
            self.report(file, pointer, "검증한 실행기가 하나 이상 있어야 합니다")
            return False
        for index, entry in enumerate(value):
            self.check_object(
                file,
                pointer_join(pointer, index),
                entry,
                required={"runtime": self.identifier, "version": self.runtime_version},
            )
        return True

    def code_sample(self, file: str, pointer: str, value: Any) -> bool:
        """설명과 예제를 함께 담는 객체(이전 작성법, 대안 작성법)."""
        return self.check_object(
            file,
            pointer,
            value,
            required={"description": self.text},
            optional={"example": self.text},
        )

    def nullable_code_sample(self, file: str, pointer: str, value: Any) -> bool:
        return value is None or self.code_sample(file, pointer, value)

    def alternative(self, file: str, pointer: str, value: Any) -> bool:
        return self.check_object(
            file,
            pointer,
            value,
            required={"description": self.text, "example": self.text},
        )

    def version_in_item(self, item_id: str) -> Validator:
        """항목의 다루는 버전 목록 안의 버전인지 검사한다."""
        versions = self.items[item_id]["versions"]

        def validate(file: str, pointer: str, value: Any) -> bool:
            if not self.data_version(file, pointer, value):
                return False
            if versions is not None and value not in versions:
                self.report(
                    file,
                    pointer,
                    f"항목 {item_id}의 다루는 버전 목록에 없는 버전입니다: {value} (목록: {', '.join(versions)})",
                )
                return False
            return True

        return validate

    def versions_in_item(self, item_id: str) -> Validator:
        single = self.version_in_item(item_id)

        def validate(file: str, pointer: str, value: Any) -> bool:
            if not self.array(file, pointer, value):
                return False
            if not value:
                self.report(file, pointer, "버전이 하나 이상 있어야 합니다")
                return False
            seen = set()
            for index, entry in enumerate(value):
                entry_pointer = pointer_join(pointer, index)
                if single(file, entry_pointer, entry):
                    if entry in seen:
                        self.report(file, entry_pointer, f"같은 버전이 두 번 있습니다: {entry}")
                    seen.add(entry)
            return True

        return validate

    def concept_ref(self, file: str, pointer: str, value: Any) -> bool:
        if not self.identifier(file, pointer, value):
            return False
        if self.concepts_loaded and value not in self.concept_ids:
            self.report(file, pointer, f"없는 개념을 가리킵니다: {value}")
            return False
        return True

    def nullable_concept_ref(self, file: str, pointer: str, value: Any) -> bool:
        return value is None or self.concept_ref(file, pointer, value)

    def area_ref(self, file: str, pointer: str, value: Any) -> bool:
        if not isinstance(value, int) or isinstance(value, bool):
            self.report(file, pointer, "영역 번호는 정수여야 합니다")
            return False
        if self.areas_loaded and value not in self.area_numbers:
            self.report(file, pointer, f"없는 영역을 가리킵니다: {value}")
            return False
        return True

    # ------------------------------------------------------------------
    # 파일 읽기

    def load(self, rel: str) -> Any:
        path = self.root / rel
        if not path.is_file():
            self.report(rel, "", "파일이 없습니다")
            return MISSING
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            self.report(rel, "", f"UTF-8로 읽을 수 없습니다: {error}")
            return MISSING
        collector = _DuplicateKeyCollector()
        try:
            data = json.loads(text, object_pairs_hook=collector)
        except json.JSONDecodeError as error:
            self.report(rel, "", f"JSON 문법 오류(줄 {error.lineno}, 칸 {error.colno}): {error.msg}")
            return MISSING
        for key in collector.duplicates:
            self.report(rel, "", f"한 객체 안에 같은 키가 두 번 있습니다: {key}")
        self.files_checked += 1
        return data

    def load_list(self, rel: str, key: str) -> Optional[List[Any]]:
        """`{"<key>": [...]}` 형식의 자료 파일을 읽어 배열을 돌려준다."""
        data = self.load(rel)
        if data is MISSING:
            return None
        if not isinstance(data, dict):
            self.report(rel, "", f"최상위는 {key} 배열 하나를 가진 객체여야 합니다")
            return None
        if key not in data:
            self.report(rel, "", f"필수 필드가 없습니다: {key}")
            return None
        for extra in data:
            if extra != key:
                self.report(rel, pointer_join("", extra), f"형식에 없는 필드입니다: {extra}")
        entries = data[key]
        if not isinstance(entries, list):
            self.report(rel, pointer_join("", key), "배열이어야 합니다")
            return None
        return entries

    def path_value(self, file: str, pointer: str, value: Any) -> bool:
        if not isinstance(value, str) or not value:
            self.report(file, pointer, "파일 경로 문자열이어야 합니다")
            return False
        posix = PurePosixPath(value)
        if (
            posix.is_absolute()
            or "\\" in value
            or any(part in ("..", ".") for part in posix.parts)
            or posix.suffix != ".json"
            or str(posix) != value
        ):
            self.report(
                file,
                pointer,
                f"저장소 루트 기준의 상대 경로(.json, '..'·'.' 없음, / 구분)여야 합니다: {value!r}",
            )
            return False
        return True

    # ------------------------------------------------------------------
    # 진입 파일

    def check(self) -> List[Violation]:
        entry = self.load(ENTRY_FILE)
        if entry is MISSING:
            return self.violations
        if not isinstance(entry, dict):
            self.report(ENTRY_FILE, "", "최상위는 객체여야 합니다")
            return self.violations

        if not self.format_version(entry):
            return self.violations

        paths: Dict[str, str] = {}

        def path_field(file: str, pointer: str, value: Any) -> bool:
            if not self.path_value(file, pointer, value):
                return False
            if value in paths:
                self.report(file, pointer, f"같은 파일을 두 곳에서 가리킵니다: {value} (먼저 {paths[value]})")
                return False
            paths[value] = pointer
            return True

        self.check_object(
            ENTRY_FILE,
            "",
            entry,
            required={
                "format_version": lambda *_: True,
                "areas": path_field,
                "categories": path_field,
                "concepts": path_field,
                "items": lambda *_: True,
            },
        )

        if path_field_ok(entry, "areas", paths):
            self.check_areas(entry["areas"])
        if path_field_ok(entry, "categories", paths):
            self.check_categories(entry["categories"])
        if path_field_ok(entry, "concepts", paths):
            self.check_concepts(entry["concepts"])

        item_files = self.check_item_index(entry.get("items", MISSING), path_field)
        for item_id, kinds in item_files.items():
            item = self.items[item_id]
            for kind, rel in kinds.items():
                self.check_item_file(item_id, item["category"], kind, rel)
        return self.violations

    def format_version(self, entry: Dict[str, Any]) -> bool:
        pointer = "/format_version"
        value = entry.get("format_version", MISSING)
        if value is MISSING:
            self.report(ENTRY_FILE, "", "필수 필드가 없습니다: format_version")
            return False
        match = FORMAT_VERSION_PATTERN.match(value) if isinstance(value, str) else None
        if not match:
            self.report(ENTRY_FILE, pointer, f"형식 버전은 '1.0' 같은 주.부 문자열이어야 합니다: {value!r}")
            return False
        major, minor = int(match.group(1)), int(match.group(2))
        if major != FORMAT_MAJOR or minor > FORMAT_MINOR:
            self.report(
                ENTRY_FILE,
                pointer,
                f"이 검사기가 지원하지 않는 형식 버전입니다: {value} (지원: {FORMAT_MAJOR}.0~{FORMAT_MAJOR}.{FORMAT_MINOR})",
            )
            return False
        return True

    def check_item_index(self, value: Any, path_field: Validator) -> Dict[str, Dict[str, str]]:
        """진입 파일의 items: 항목 식별자 → 자료 종류 → 파일 경로."""
        pointer = "/items"
        result: Dict[str, Dict[str, str]] = {}
        if value is MISSING:
            return result
        if not isinstance(value, dict):
            self.report(ENTRY_FILE, pointer, "객체여야 합니다")
            return result
        if not self.categories_loaded:
            return result
        for item_id, kinds in value.items():
            item_pointer = pointer_join(pointer, item_id)
            item = self.items.get(item_id)
            if item is None:
                self.report(ENTRY_FILE, item_pointer, f"분류·항목 목록에 없는 항목을 가리킵니다: {item_id}")
                continue
            expected = CATEGORY_FILE_KINDS[item["category"]]
            if not isinstance(kinds, dict):
                self.report(ENTRY_FILE, item_pointer, "객체여야 합니다")
                continue
            files: Dict[str, str] = {}
            for kind in expected:
                if kind not in kinds:
                    self.report(ENTRY_FILE, item_pointer, f"필수 필드가 없습니다: {kind}")
            for kind, rel in kinds.items():
                kind_pointer = pointer_join(item_pointer, kind)
                if kind not in expected:
                    self.report(
                        ENTRY_FILE,
                        kind_pointer,
                        f"{item['category']} 분류 항목에 없는 자료 종류입니다: {kind} (허용: {', '.join(expected)})",
                    )
                    continue
                if path_field(ENTRY_FILE, kind_pointer, rel):
                    files[kind] = rel
            result[item_id] = files
        for item_id, item in self.items.items():
            if item_id not in value and CATEGORY_FILE_KINDS[item["category"]]:
                self.report(ENTRY_FILE, pointer, f"항목의 자료 파일 위치가 없습니다: {item_id}")
        return result

    # ------------------------------------------------------------------
    # 영역·분류·개념

    def check_areas(self, rel: str) -> None:
        entries = self.load_list(rel, "areas")
        if entries is None:
            return
        self.areas_loaded = True
        for index, entry in enumerate(entries):
            pointer = pointer_join("/areas", index)
            if not self.check_object(
                rel,
                pointer,
                entry,
                required={
                    "number": lambda *_: True,
                    "name": self.text,
                    "intent": self.text,
                    "topics": self.non_empty_text_list,
                },
            ):
                continue
            number = entry.get("number", MISSING)
            if number is MISSING:
                continue
            number_pointer = pointer_join(pointer, "number")
            if not isinstance(number, int) or isinstance(number, bool):
                self.report(rel, number_pointer, "영역 번호는 정수여야 합니다")
                continue
            if number in self.area_numbers:
                self.report(rel, number_pointer, f"영역 번호가 중복됩니다: {number}")
                continue
            if number != index + 1:
                self.report(rel, number_pointer, f"영역은 1부터 교재 순서대로 적어야 합니다: {index + 1}번째 자리에 {number}")
            self.area_numbers.add(number)
        if len(entries) != AREA_COUNT:
            self.report(rel, "/areas", f"영역은 {AREA_COUNT}개여야 합니다: {len(entries)}개")

    def check_categories(self, rel: str) -> None:
        entries = self.load_list(rel, "categories")
        if entries is None:
            return
        self.categories_loaded = True
        pending_runtime: List[Tuple[str, str, str]] = []
        seen_categories: List[str] = []
        for index, entry in enumerate(entries):
            pointer = pointer_join("/categories", index)
            if not self.check_object(
                rel,
                pointer,
                entry,
                required={
                    "id": self.enum(CATEGORY_IDS, "분류"),
                    "name": self.text,
                    "items": self.array,
                },
            ):
                continue
            category = entry.get("id")
            if category in seen_categories:
                self.report(rel, pointer_join(pointer, "id"), f"식별자가 중복됩니다: {category}")
                continue
            if category not in CATEGORY_IDS:
                continue
            seen_categories.append(category)
            items = entry.get("items")
            if not isinstance(items, list):
                continue
            if category == "database" and items:
                self.report(
                    rel,
                    pointer_join(pointer, "items"),
                    f"형식 버전 {FORMAT_MAJOR}.{FORMAT_MINOR}은 데이터베이스 항목의 자료 형식을 정하지 않았습니다. 항목을 비워 둡니다",
                )
                continue
            for item_index, item in enumerate(items):
                self.check_item(rel, pointer_join(pointer_join(pointer, "items"), item_index), category, item, pending_runtime)
        if seen_categories != list(CATEGORY_IDS):
            self.report(
                rel,
                "/categories",
                f"분류는 {', '.join(CATEGORY_IDS)} 세 개를 이 순서로 적어야 합니다: {', '.join(seen_categories) or '없음'}",
            )
        for item_pointer, item_id, runtime in pending_runtime:
            target = self.items.get(runtime)
            if target is None or target["category"] != "language":
                self.report(rel, pointer_join(item_pointer, "runtime"), f"없는 언어 항목을 가리킵니다: {runtime}")
            else:
                self.items[item_id]["runtime"] = runtime

    def check_item(
        self,
        rel: str,
        pointer: str,
        category: str,
        item: Any,
        pending_runtime: List[Tuple[str, str, str]],
    ) -> None:
        required: Dict[str, Validator] = {
            "id": self.identifier,
            "name": self.text,
            "versions": lambda *_: True,
        }
        if category == "framework":
            required["runtime"] = self.identifier
        if not self.check_object(rel, pointer, item, required=required):
            return
        item_id = item.get("id")
        if not isinstance(item_id, str) or not ID_PATTERN.match(item_id):
            return
        if item_id in self.items:
            self.report(rel, pointer_join(pointer, "id"), f"식별자가 중복됩니다: {item_id}")
            return
        versions = self.item_versions(rel, pointer_join(pointer, "versions"), item.get("versions", MISSING))
        self.items[item_id] = {"category": category, "versions": versions, "runtime": None}
        if category == "framework" and isinstance(item.get("runtime"), str):
            pending_runtime.append((pointer, item_id, item["runtime"]))

    def item_versions(self, rel: str, pointer: str, value: Any) -> Optional[List[str]]:
        """항목의 다루는 버전 목록. 형식이 틀리면 None(버전 참조 검사를 건너뜀)."""
        if value is MISSING:
            return None
        if not self.array(rel, pointer, value):
            return None
        if not value:
            self.report(rel, pointer, "다루는 버전이 하나 이상 있어야 합니다")
            return None
        ok = True
        for index, version in enumerate(value):
            ok = self.data_version(rel, pointer_join(pointer, index), version) and ok
        if not ok:
            return None
        for index in range(1, len(value)):
            if version_key(value[index]) <= version_key(value[index - 1]):
                self.report(
                    rel,
                    pointer_join(pointer, index),
                    f"버전은 중복 없이 오름차순으로 적어야 합니다: {value[index - 1]} 다음에 {value[index]}",
                )
                return None
        return list(value)

    def check_concepts(self, rel: str) -> None:
        entries = self.load_list(rel, "concepts")
        if entries is None:
            return
        self.concepts_loaded = True
        for index, entry in enumerate(entries):
            pointer = pointer_join("/concepts", index)
            if not self.check_object(
                rel,
                pointer,
                entry,
                required={
                    "id": self.identifier,
                    "name": self.text,
                    "area": self.area_ref,
                    "intent": self.text,
                },
            ):
                continue
            concept_id = entry.get("id")
            if isinstance(concept_id, str) and ID_PATTERN.match(concept_id):
                if concept_id in self.concept_ids:
                    self.report(rel, pointer_join(pointer, "id"), f"식별자가 중복됩니다: {concept_id}")
                self.concept_ids.add(concept_id)

    # ------------------------------------------------------------------
    # 항목별 자료 파일

    def check_item_file(self, item_id: str, category: str, kind: str, rel: str) -> None:
        entries = self.load_list(rel, kind)
        if entries is None:
            return
        checker = {
            ("language", "cells"): self.check_cell,
            ("language", "changes"): self.check_language_change,
            ("language", "styles"): self.check_style,
            ("language", "references"): self.check_reference,
            ("framework", "changes"): self.check_framework_change,
            ("framework", "practices"): self.check_style,
            ("framework", "references"): self.check_reference,
            ("framework", "runtime_requirements"): self.check_runtime_requirement,
        }[(category, kind)]
        # 파일 안에서 유일해야 하는 키: 언어 칸은 개념, 필요한 언어 버전은 항목 버전, 나머지는 id
        unique_key = {"cells": "concept", "runtime_requirements": "version"}.get(kind, "id")
        seen: Dict[Any, int] = {}
        for index, entry in enumerate(entries):
            pointer = pointer_join(pointer_join("", kind), index)
            if not checker(rel, pointer, item_id, entry):
                continue
            key = entry.get(unique_key)
            if isinstance(key, str):
                if key in seen:
                    self.report(
                        rel,
                        pointer_join(pointer, unique_key),
                        f"식별자가 중복됩니다: {key} (먼저 /{kind}/{seen[key]})",
                    )
                else:
                    seen[key] = index

    def check_cell(self, rel: str, pointer: str, item_id: str, entry: Any) -> bool:
        if not isinstance(entry, dict):
            self.report(rel, pointer, "객체여야 합니다")
            return False
        level = entry.get("correspondence")
        common_required: Dict[str, Validator] = {
            "concept": self.concept_ref,
            "correspondence": self.enum(CORRESPONDENCE_LEVELS, "대응 수준"),
            "introduced": self.nullable_data_version,
            "previous": self.nullable_code_sample,
            "differences": self.text_list,
            "verification": self.verification,
            "sources": self.sources(required_non_empty=True),
        }
        optional: Dict[str, Validator] = {"notes": self.non_empty_text_list}
        forbidden: Dict[str, str] = {}
        if level == "none":
            common_required["alternative"] = self.alternative
            forbidden["syntax"] = "대응 수준이 none이면 전용 문법이 없으므로 syntax를 적지 않습니다. 대안은 alternative에 적습니다"
            forbidden["example"] = "대응 수준이 none이면 예제는 alternative.example에 적습니다"
        else:
            common_required["syntax"] = self.text
            common_required["example"] = self.text
            forbidden["alternative"] = "alternative는 대응 수준이 none일 때만 적습니다"
        if level == "none" and "alternative" not in entry:
            self.report(rel, pointer, "대응 수준이 none이면 대안 작성법(alternative)이 있어야 합니다")
            common_required.pop("alternative")
        self.check_object(rel, pointer, entry, required=common_required, optional=optional, forbidden=forbidden)
        differences = entry.get("differences")
        if isinstance(differences, list):
            if level == "same" and differences:
                self.report(rel, pointer_join(pointer, "differences"), "대응 수준이 same이면 의미 차이를 적지 않습니다. 함정이 있으면 similar로 매깁니다")
            if level == "similar" and not differences:
                self.report(rel, pointer_join(pointer, "differences"), "대응 수준이 similar이면 의미 차이가 하나 이상 있어야 합니다")
        return True

    def change_fields(self, item_id: str) -> Dict[str, Validator]:
        return {
            "id": self.identifier,
            "name": self.text,
            "version": self.version_in_item(item_id),
            "kind": self.enum(CHANGE_KINDS, "변경 종류"),
            "verification": self.verification,
        }

    def check_language_change(self, rel: str, pointer: str, item_id: str, entry: Any) -> bool:
        required = self.change_fields(item_id)
        required["concept"] = self.nullable_concept_ref
        return self.check_object(
            rel,
            pointer,
            entry,
            required=required,
            optional={"previous": self.nullable_code_sample, "sources": self.sources(required_non_empty=False)},
        )

    def check_framework_change(self, rel: str, pointer: str, item_id: str, entry: Any) -> bool:
        required = self.change_fields(item_id)
        required["previous"] = self.code_sample
        return self.check_object(
            rel,
            pointer,
            entry,
            required=required,
            optional={"sources": self.sources(required_non_empty=False)},
            forbidden={"concept": "프레임워크 변경은 개념에 연결하지 않습니다"},
        )

    def check_style(self, rel: str, pointer: str, item_id: str, entry: Any) -> bool:
        return self.check_object(
            rel,
            pointer,
            entry,
            required={
                "id": self.identifier,
                "rule": self.text,
                "example": self.text,
                "verification": self.verification,
                "sources": self.sources(required_non_empty=True),
            },
            optional={"versions": self.versions_in_item(item_id)},
        )

    def check_reference(self, rel: str, pointer: str, item_id: str, entry: Any) -> bool:
        return self.check_object(
            rel,
            pointer,
            entry,
            required={
                "id": self.identifier,
                "version": self.version_in_item(item_id),
                "kind": self.enum(REFERENCE_KINDS, "참고자료 종류"),
                "title": self.text,
                "url": self.url,
            },
            forbidden={"verification": "참고자료에는 검증 상태를 달지 않습니다"},
        )

    def check_runtime_requirement(self, rel: str, pointer: str, item_id: str, entry: Any) -> bool:
        return self.check_object(
            rel,
            pointer,
            entry,
            required={
                "version": self.version_in_item(item_id),
                "minimum": self.data_version,
                "verification": self.verification,
            },
            optional={"sources": self.sources(required_non_empty=False)},
        )


def path_field_ok(entry: Dict[str, Any], key: str, paths: Dict[str, str]) -> bool:
    value = entry.get(key)
    return isinstance(value, str) and paths.get(value) == pointer_join("", key)


def check_repository(root: Path) -> Tuple[List[Violation], int]:
    """저장소를 검사해 (위반 목록, 읽은 파일 수)를 돌려준다."""
    checker = Checker(root)
    violations = checker.check()
    return violations, checker.files_checked


class FlowArchiveError(Exception):
    """Flow와 비교할 Git 트리의 사용량을 확인할 수 없다."""


@dataclass(frozen=True)
class FlowArchiveUsage:
    entries: int
    file_bytes: int
    total_bytes: int
    largest_file: Optional[str] = None


def _git_output(root: Path, *args: str, input_bytes: bytes = b"") -> bytes:
    try:
        result = subprocess.run(
            ["git", "--no-pager", "--no-replace-objects", *args],
            cwd=root,
            env={
                **os.environ,
                "GIT_OPTIONAL_LOCKS": "0",
                "GIT_NO_LAZY_FETCH": "1",
                "GIT_ALLOW_PROTOCOL": "",
            },
            input=input_bytes,
            capture_output=True,
            check=True,
        )
    except FileNotFoundError as error:
        raise FlowArchiveError("Git 명령을 찾을 수 없습니다.") from error
    except subprocess.CalledProcessError as error:
        detail = os.fsdecode(error.stderr).strip()
        raise FlowArchiveError(f"git {args[0]} 실패: {detail}") from error
    return result.stdout


def flow_archive_usage(root: Path) -> Optional[FlowArchiveUsage]:
    """다음 커밋의 일반 파일과 디렉터리를 Git 인덱스 기준으로 센다."""
    if not (root / ".git").exists():
        return None

    # 빈 트리와 비교하면 다음 커밋에 실제 포함할 파일만 남는다.
    # git add -N으로 추가 의도만 기록한 파일은 제외하고, 희소 인덱스의 트리는 펼친다.
    empty_tree = _git_output(root, "hash-object", "-t", "tree", "--stdin").strip().decode("ascii")
    raw = _git_output(
        root, "diff-index", "--cached", "--raw", "-r", "-z", "--no-abbrev", "--no-renames",
        "--ita-invisible-in-index", "--ignore-submodules=none", empty_tree, "--",
    )
    if not raw:
        return FlowArchiveUsage(0, 0, 0)

    fields = raw.split(b"\0")
    files: Dict[bytes, bytes] = {}
    directories: set[bytes] = set()
    for header, path in zip(fields[0:-1:2], fields[1:-1:2]):
        _, mode, _, object_id, status = header.split()
        if status != b"A":
            raise FlowArchiveError(f"커밋할 상태를 확정하지 못한 Git 항목입니다: {os.fsdecode(path)!r}")
        if mode not in (b"100644", b"100755"):
            raise FlowArchiveError(f"Flow에 보낼 수 있는 일반 파일이 아닙니다: {os.fsdecode(path)!r}")
        files[path] = object_id
        parent = path.rpartition(b"/")[0]
        while parent and parent not in directories:
            directories.add(parent)
            parent = parent.rpartition(b"/")[0]

    # 내용이 같은 두 파일은 객체 크기를 한 번 조회하되 경로별로 합산한다.
    objects = b"\n".join(dict.fromkeys(files.values())) + b"\n"
    metadata = _git_output(root, "cat-file", "--batch-check", input_bytes=objects)
    sizes: Dict[bytes, int] = {}
    for line in metadata.splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[1] == b"blob":
            sizes[parts[0]] = int(parts[2])
    for path, object_id in files.items():
        if object_id not in sizes:
            raise FlowArchiveError(f"로컬 Git에서 파일의 blob 크기를 읽지 못했습니다: {os.fsdecode(path)!r}")

    largest = max(files, key=lambda path: sizes[files[path]])
    return FlowArchiveUsage(
        len(files) + len(directories),
        sizes[files[largest]],
        sum(sizes[object_id] for object_id in files.values()),
        os.fsdecode(largest),
    )


def _flow_measurements(usage: FlowArchiveUsage) -> Tuple[Tuple[str, int, int, str], ...]:
    file_label = "가장 큰 파일" if usage.largest_file is None else f"가장 큰 파일 {usage.largest_file!r}"
    return (
        ("Git 트리 항목", usage.entries, FLOW_ENTRY_LIMIT, "개"),
        (file_label, usage.file_bytes, FLOW_FILE_LIMIT, "바이트"),
        ("전체 파일 크기", usage.total_bytes, FLOW_TOTAL_LIMIT, "바이트"),
    )


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Library 원본 형식을 검사합니다.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="검사할 저장소 루트(기본: 이 스크립트가 있는 저장소)",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        print(f"저장소 루트를 찾을 수 없습니다: {args.root}", file=sys.stderr)
        return 2
    violations, files_checked = check_repository(root)
    for violation in violations:
        print(violation)
    if violations:
        print(f"형식 위반 {len(violations)}건 (파일 {files_checked}개 확인)", file=sys.stderr)
        return 1

    try:
        usage = flow_archive_usage(root)
    except FlowArchiveError as error:
        print(f"Flow 동기화 한도 확인 실패: {error}", file=sys.stderr)
        return 1
    measurements = _flow_measurements(usage) if usage is not None else ()
    exceeded = [(label, used, limit, unit) for label, used, limit, unit in measurements if used > limit]
    if exceeded:
        for label, used, limit, unit in exceeded:
            print(
                f"Flow 동기화 한도 초과: {label} {used:,}/{limit:,}{unit} ({used - limit:,}{unit} 초과)",
                file=sys.stderr,
            )
        return 1

    print(f"형식 검사 통과: 파일 {files_checked}개, 형식 버전 {FORMAT_MAJOR}.{FORMAT_MINOR}")
    for label, used, limit, unit in measurements:
        print(f"Flow 동기화 사용량: {label} {used:,}/{limit:,}{unit}")
        if used * 100 >= limit * FLOW_WARNING_PERCENT:
            print(f"Flow 동기화 경고: {label}의 사용량이 한도의 {FLOW_WARNING_PERCENT}% 이상입니다.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
