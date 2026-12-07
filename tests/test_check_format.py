"""형식 검사(tools/check_format.py)의 테스트.

저장소의 실제 원본을 임시 폴더에 복사한 뒤 한 곳씩 깨뜨려, 검사가 파일과 위치를 보고하고
0이 아닌 종료 코드로 끝나는지 확인한다.
"""

from __future__ import annotations

import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any, Callable, List
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import check_format  # noqa: E402

PHP_CELLS = "data/languages/php/cells.json"
TS_CELLS = "data/languages/typescript/cells.json"
PHP_REFERENCES = "data/languages/php/references.json"
PHP_CHANGES = "data/languages/php/changes.json"
PHP_STYLES = "data/languages/php/styles.json"
LARAVEL_CHANGES = "data/frameworks/laravel/changes.json"
LARAVEL_REQUIREMENTS = "data/frameworks/laravel/runtime-requirements.json"
CONCEPTS = "data/concepts.json"
CATEGORIES = "data/categories.json"
AREAS = "data/areas.json"


class SampleRepository:
    """저장소 원본의 임시 복사본."""

    def __init__(self, root: Path) -> None:
        self.root = root
        shutil.copy2(REPO_ROOT / check_format.ENTRY_FILE, root / check_format.ENTRY_FILE)
        shutil.copytree(REPO_ROOT / "data", root / "data")

    def read(self, rel: str) -> Any:
        return json.loads((self.root / rel).read_text(encoding="utf-8"))

    def write(self, rel: str, data: Any) -> None:
        (self.root / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def edit(self, rel: str, change: Callable[[Any], None]) -> None:
        data = self.read(rel)
        change(data)
        self.write(rel, data)

    def violations(self) -> List[str]:
        violations, _ = check_format.check_repository(self.root)
        return [str(violation) for violation in violations]


def reference(version: str = "8.4", **extra: Any) -> dict:
    entry = {
        "id": f"php-{version.replace('.', '-')}-manual",
        "version": version,
        "kind": "documentation",
        "title": "PHP 매뉴얼",
        "url": "https://www.php.net/manual/en/",
    }
    entry.update(extra)
    return entry


def language_change(**extra: Any) -> dict:
    entry = {
        "id": "php-8-4-example-change",
        "name": "예시 변경",
        "version": "8.4",
        "kind": "added",
        "concept": "value-match",
        "verification": {"status": "unverified"},
    }
    entry.update(extra)
    return entry


class CheckFormatTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._temp = tempfile.TemporaryDirectory()
        self.repo = SampleRepository(Path(self._temp.name))

    def tearDown(self) -> None:
        self._temp.cleanup()

    def assertViolation(self, location: str, fragment: str) -> None:
        """`파일#/포인터` 위치에 fragment를 담은 위반이 있는지 확인한다."""
        violations = self.repo.violations()
        matched = [line for line in violations if line.startswith(f"{location}: ") and fragment in line]
        self.assertTrue(
            matched,
            f"위치 {location}에 '{fragment}' 위반이 없습니다.\n실제 위반:\n" + "\n".join(violations),
        )
        exit_code = self.run_main()
        self.assertNotEqual(exit_code, 0)

    def run_main(self) -> int:
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return check_format.main(["--root", str(self.repo.root)])


class SampleTest(CheckFormatTestCase):
    def test_repository_sample_passes(self) -> None:
        self.assertEqual(self.repo.violations(), [])
        self.assertEqual(self.run_main(), 0)

    def test_export_without_git_keeps_format_only_output(self) -> None:
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = check_format.main(["--root", str(self.repo.root)])
        self.assertEqual(code, 0)
        self.assertRegex(stdout.getvalue(), r"^형식 검사 통과: 파일 \d+개, 형식 버전 1\.0\n$")
        self.assertEqual(stderr.getvalue(), "")

    def test_command_line_reports_location_and_fails(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].pop("verification"))
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "tools" / "check_format.py"), "--root", str(self.repo.root)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"{PHP_CELLS}#/cells/0: 필수 필드가 없습니다: verification", result.stdout)

    def test_command_line_passes_repository(self) -> None:
        result = subprocess.run(
            [sys.executable, str(REPO_ROOT / "tools" / "check_format.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("형식 검사 통과", result.stdout)

    def test_language_data_scope(self) -> None:
        """영역별 개념·네 언어 칸과 언어마다 정한 변화·스타일 범위를 확인한다."""
        concepts = self.repo.read(CONCEPTS)["concepts"]
        concept_ids = [concept["id"] for concept in concepts]
        concepts_by_area: dict[int, set[str]] = {}
        for concept in concepts:
            concepts_by_area.setdefault(concept["area"], set()).add(concept["id"])
        self.assertEqual(
            concepts_by_area,
            {
                2: {
                    "bind-initial-value",
                    "reassign-bound-name",
                    "prevent-name-reassignment",
                    "define-named-constant",
                    "limit-binding-scope",
                    "destructure-assignment",
                },
                4: {
                    "arithmetic-expression",
                    "remainder-sign",
                    "compare-value-equality",
                    "compare-order",
                    "short-circuit-expression",
                    "fallback-for-absent-value",
                    "conditional-value",
                    "safe-member-access",
                },
                6: {
                    "value-match",
                    "structural-match",
                    "match-guard",
                    "exhaustive-match",
                    "single-pattern-check",
                },
                7: {
                    "iterate-numeric-range",
                    "iterate-collection",
                    "iterate-index-and-value",
                    "repeat-while-condition",
                    "skip-or-stop-loop",
                    "exit-nested-loop",
                    "define-iterator-protocol",
                },
                9: {
                    "define-named-function",
                    "default-argument",
                    "named-argument",
                    "variadic-arguments",
                    "unpack-call-arguments",
                    "argument-value-or-reference",
                    "declare-function-types",
                },
                10: {
                    "anonymous-function",
                    "capture-by-value",
                    "capture-by-reference",
                    "capture-in-loop",
                    "higher-order-function",
                    "return-closure",
                    "callable-reference",
                },
                11: {
                    "pure-function",
                    "immutable-value-update",
                    "compose-functions",
                    "partially-apply-function",
                    "curry-function",
                    "map-values",
                    "filter-values",
                    "fold-values",
                    "evaluate-on-demand",
                    "recursive-case",
                    "tail-call-recursion",
                    "combine-product-and-sum-types",
                    "chain-optional-steps",
                    "chain-result-steps",
                },
                1: {
                    "program-entry-point",
                    "direct-execution-guard",
                    "statement-boundary",
                    "statement-block",
                    "source-comment",
                },
                3: {
                    "represent-basic-values",
                    "represent-absent-value",
                    "declare-value-type",
                    "inspect-value-kind",
                    "explicit-value-conversion",
                    "narrow-numeric-value",
                },
                17: {
                    "organize-code-into-modules",
                    "import-selected-names",
                    "alias-imported-name",
                    "control-module-exports",
                    "reexport-module-member",
                    "group-modules-in-package",
                },
                15: {
                    "generic-type-parameter",
                    "constrain-type-parameter",
                    "union-and-intersection-types",
                    "map-or-conditionally-select-types",
                    "express-related-output-type",
                    "preserve-literal-type-information",
                },
                19: {
                    "await-async-result",
                    "iterate-async-values",
                    "await-independent-results",
                    "cancel-or-time-limit-async",
                    "run-async-at-entry-point",
                },
                20: {
                    "spawn-concurrent-work",
                    "join-concurrent-work",
                    "send-through-channel",
                    "share-mutable-state",
                    "lock-critical-section",
                    "update-state-atomically",
                },
                21: {
                    "automatic-memory-reclamation",
                    "reference-count-and-cycle",
                    "move-a-value",
                    "borrow-a-value",
                    "bound-reference-lifetime",
                    "release-owned-resource-on-scope-exit",
                },
                22: {
                    "attach-metadata",
                    "decorate-definition",
                    "inspect-program-structure",
                    "expand-source-macro",
                    "generate-from-declaration",
                    "include-code-conditionally",
                },
                16: {
                    "raise-and-catch-error",
                    "catch-selected-error-kind",
                    "cleanup-after-success-or-error",
                    "return-explicit-result",
                    "define-domain-error",
                    "preserve-error-cause",
                },
                8: {
                    "ordered-collection",
                    "keyed-collection",
                    "unique-collection",
                    "fixed-shape-tuple",
                    "collection-comprehension",
                    "spread-elements",
                    "slice-collection",
                },
                5: {
                    "interpolate-string",
                    "multiline-string",
                    "raw-string-literal",
                    "escape-string-characters",
                    "measure-text-units",
                    "format-text-value",
                },
                18: {
                    "yield-and-resume-sequence",
                    "send-value-to-suspended-code",
                    "delegate-yields",
                    "resume-with-stack-state",
                    "finish-or-close-generator",
                },
                14: {
                    "enum-closed-cases",
                    "enum-explicit-value",
                    "enum-variant-payload",
                    "parse-external-enum-value",
                },
                13: {
                    "declare-nominal-conformance",
                    "match-structural-contract",
                    "provide-default-contract-behavior",
                    "mix-implementation-into-types",
                    "consume-by-contract",
                },
                12: {
                    "construct-object",
                    "restrict-member-access",
                    "derive-and-override-behavior",
                    "declare-abstract-behavior",
                    "readonly-object-member",
                    "custom-special-member",
                    "custom-arithmetic-operation",
                },
            },
        )
        categories = self.repo.read(CATEGORIES)["categories"]
        versions = {item["id"]: item["versions"] for category in categories for item in category["items"]}
        levels = set()
        for language in ("php", "typescript", "rust", "python"):
            cells = self.repo.read(f"data/languages/{language}/cells.json")["cells"]
            self.assertEqual(sorted(cell["concept"] for cell in cells), sorted(concept_ids))
            levels.update(cell["correspondence"] for cell in cells)
            changes = self.repo.read(f"data/languages/{language}/changes.json")["changes"]
            self.assertTrue(changes)
            styles = self.repo.read(f"data/languages/{language}/styles.json")["styles"]
            if language in {"php", "python"}:
                self.assertTrue(all(change["concept"] is None or change["concept"] in concept_ids for change in changes))
                self.assertEqual({change["version"] for change in changes}, set(versions[language]))
                self.assertTrue(15 <= len(styles) <= 25)
                style_id, previous, introduced = {
                    "php": ("php-property-hook-arrow-spacing", "8.2", "8.4"),
                    "python": ("python-type-alias-statement-spacing", "3.11", "3.12"),
                }[language]
                style_by_id = {style["id"]: style for style in styles}
                self.assertIn(introduced, style_by_id[style_id]["versions"])
                self.assertNotIn(previous, style_by_id[style_id]["versions"])
            elif language == "typescript":
                self.assertTrue(all(change["concept"] is None or change["concept"] in concept_ids for change in changes))
                self.assertEqual({change["version"] for change in changes}, set(versions[language]))
                self.assertTrue(0 < len(styles) <= 25)
                by_id = {style["id"]: style for style in styles}
                applicable = by_id["ts-constrain-secondary-argument-with-noinfer"]["versions"]
                self.assertIn("5.4", applicable)
                self.assertNotIn("5.3", applicable)
            elif language == "rust":
                self.assertTrue(all(change["concept"] is None or change["concept"] in concept_ids for change in changes))
                self.assertLessEqual({change["version"] for change in changes}, set(versions[language]))
                self.assertTrue(15 <= len(styles) <= 25)
                by_id = {style["id"]: style for style in styles}
                applicable = by_id["rust-style-edition-2024-raw-identifier-order"]["versions"]
                self.assertIn("1.85", applicable)
                self.assertNotIn("1.84", applicable)
            else:
                self.assertTrue(all(change["concept"] in concept_ids for change in changes))
                self.assertTrue(4 <= len(styles) <= 6)
            references = self.repo.read(f"data/languages/{language}/references.json")["references"]
            for version in versions[language]:
                kinds = {ref["kind"] for ref in references if ref["version"] == version}
                self.assertEqual(kinds, {"documentation", "changes"}, f"{language} {version}")
        self.assertEqual(levels, {"same", "similar", "none"})

    def test_laravel_sample_scope(self) -> None:
        """Laravel 변경·권장 관례와 버전별 참고자료 및 필요한 PHP 버전을 확인한다."""
        categories = self.repo.read(CATEGORIES)["categories"]
        versions = next(item["versions"] for category in categories for item in category["items"] if item["id"] == "laravel")
        changes = self.repo.read("data/frameworks/laravel/changes.json")["changes"]
        self.assertEqual({change["version"] for change in changes}, set(versions))
        self.assertTrue(all(change["previous"]["description"] for change in changes))
        practices = self.repo.read("data/frameworks/laravel/practices.json")["practices"]
        self.assertTrue(15 <= len(practices) <= 25)
        applicable = {
            version: {practice["id"] for practice in practices if version in practice.get("versions", versions)}
            for version in versions
        }
        self.assertIn("laravel-configure-request-forgery", applicable["13"] - applicable["12"])
        references = self.repo.read("data/frameworks/laravel/references.json")["references"]
        requirements = self.repo.read(LARAVEL_REQUIREMENTS)["runtime_requirements"]
        self.assertEqual(sorted(requirement["version"] for requirement in requirements), sorted(versions))
        for version in versions:
            kinds = {ref["kind"] for ref in references if ref["version"] == version}
            self.assertEqual(kinds, {"documentation", "changes"}, f"laravel {version}")

    def test_categories_and_areas(self) -> None:
        categories = self.repo.read(CATEGORIES)["categories"]
        self.assertEqual([category["id"] for category in categories], ["language", "framework", "database"])
        self.assertEqual(
            [item["id"] for item in categories[0]["items"]],
            ["php", "typescript", "rust", "python"],
        )
        self.assertEqual([item["id"] for item in categories[1]["items"]], ["laravel"])
        self.assertEqual(categories[2]["items"], [])
        areas = self.repo.read(AREAS)["areas"]
        self.assertEqual([area["number"] for area in areas], list(range(1, 23)))
        self.assertEqual(areas[5]["name"], "조건문과 패턴 매칭")
        self.assertEqual(areas[21]["name"], "메타프로그래밍")


class MissingFieldTest(CheckFormatTestCase):
    def test_cell_without_concept(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].pop("concept"))
        self.assertViolation(f"{PHP_CELLS}#/cells/0", "필수 필드가 없습니다: concept")

    def test_concept_without_intent(self) -> None:
        self.repo.edit(CONCEPTS, lambda data: data["concepts"][0].pop("intent"))
        self.assertViolation(f"{CONCEPTS}#/concepts/0", "필수 필드가 없습니다: intent")

    def test_item_without_versions(self) -> None:
        self.repo.edit(CATEGORIES, lambda data: data["categories"][0]["items"][0].pop("versions"))
        self.assertViolation(f"{CATEGORIES}#/categories/0/items/0", "필수 필드가 없습니다: versions")

    def test_area_without_name(self) -> None:
        self.repo.edit(AREAS, lambda data: data["areas"][3].pop("name"))
        self.assertViolation(f"{AREAS}#/areas/3", "필수 필드가 없습니다: name")

    def test_entry_without_format_version(self) -> None:
        self.repo.edit(check_format.ENTRY_FILE, lambda data: data.pop("format_version"))
        self.assertViolation(f"{check_format.ENTRY_FILE}#/", "필수 필드가 없습니다: format_version")

    def test_entry_without_item_file(self) -> None:
        self.repo.edit(check_format.ENTRY_FILE, lambda data: data["items"]["rust"].pop("styles"))
        self.assertViolation(f"{check_format.ENTRY_FILE}#/items/rust", "필수 필드가 없습니다: styles")

    def test_missing_data_file(self) -> None:
        (self.repo.root / PHP_STYLES).unlink()
        self.assertViolation(f"{PHP_STYLES}#/", "파일이 없습니다")

    def test_nested_source_without_url(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0]["sources"][1].pop("url"))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/sources/1", "필수 필드가 없습니다: url")

    def test_cell_without_sources_entries(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(sources=[]))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/sources", "근거 링크가 하나 이상")

    def test_framework_change_without_previous(self) -> None:
        change = {
            "id": "example",
            "name": "예시 변경",
            "version": "13",
            "kind": "changed",
            "verification": {"status": "unverified"},
        }
        self.repo.write(LARAVEL_CHANGES, {"changes": [change]})
        self.assertViolation(f"{LARAVEL_CHANGES}#/changes/0", "필수 필드가 없습니다: previous")


class DuplicateIdentifierTest(CheckFormatTestCase):
    def test_duplicate_concept(self) -> None:
        self.repo.edit(CONCEPTS, lambda data: data["concepts"].insert(1, dict(data["concepts"][0])))
        self.assertViolation(f"{CONCEPTS}#/concepts/1/id", "식별자가 중복됩니다: value-match")

    def test_duplicate_cell_for_concept(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"].insert(1, dict(data["cells"][0])))
        self.assertViolation(f"{PHP_CELLS}#/cells/1/concept", "식별자가 중복됩니다: value-match")

    def test_duplicate_item_across_categories(self) -> None:
        def change(data: Any) -> None:
            data["categories"][1]["items"][0]["id"] = "php"

        self.repo.edit(CATEGORIES, change)
        self.assertViolation(f"{CATEGORIES}#/categories/1/items/0/id", "식별자가 중복됩니다: php")

    def test_duplicate_reference_id(self) -> None:
        first = reference("8.4")
        second = reference("8.5", id=first["id"])
        self.repo.write(PHP_REFERENCES, {"references": [first, second]})
        self.assertViolation(f"{PHP_REFERENCES}#/references/1/id", "식별자가 중복됩니다")

    def test_duplicate_area_number(self) -> None:
        self.repo.edit(AREAS, lambda data: data["areas"][1].update(number=1))
        self.assertViolation(f"{AREAS}#/areas/1/number", "영역 번호가 중복됩니다: 1")

    def test_duplicate_runtime_requirement_version(self) -> None:
        self.repo.edit(
            LARAVEL_REQUIREMENTS,
            lambda data: data["runtime_requirements"].append(dict(data["runtime_requirements"][0])),
        )
        index = len(self.repo.read(LARAVEL_REQUIREMENTS)["runtime_requirements"]) - 1
        self.assertViolation(f"{LARAVEL_REQUIREMENTS}#/runtime_requirements/{index}/version", "식별자가 중복됩니다: 12")

    def test_duplicate_json_key(self) -> None:
        path = self.repo.root / CONCEPTS
        text = path.read_text(encoding="utf-8").replace('"area": 6', '"area": 6, "area": 7', 1)
        path.write_text(text, encoding="utf-8")
        self.assertViolation(f"{CONCEPTS}#/", "같은 키가 두 번 있습니다: area")


class DanglingReferenceTest(CheckFormatTestCase):
    def test_concept_points_to_missing_area(self) -> None:
        self.repo.edit(CONCEPTS, lambda data: data["concepts"][0].update(area=23))
        self.assertViolation(f"{CONCEPTS}#/concepts/0/area", "없는 영역을 가리킵니다: 23")

    def test_cell_points_to_missing_concept(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(concept="null-safe-access"))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/concept", "없는 개념을 가리킵니다: null-safe-access")

    def test_change_points_to_missing_concept(self) -> None:
        self.repo.write(PHP_CHANGES, {"changes": [language_change(concept="no-such-concept")]})
        self.assertViolation(f"{PHP_CHANGES}#/changes/0/concept", "없는 개념을 가리킵니다: no-such-concept")

    def test_entry_points_to_missing_item(self) -> None:
        def change(data: Any) -> None:
            data["items"]["go"] = dict(data["items"]["php"])

        self.repo.edit(check_format.ENTRY_FILE, change)
        self.assertViolation(f"{check_format.ENTRY_FILE}#/items/go", "분류·항목 목록에 없는 항목을 가리킵니다: go")

    def test_framework_points_to_missing_runtime(self) -> None:
        self.repo.edit(CATEGORIES, lambda data: data["categories"][1]["items"][0].update(runtime="ruby"))
        self.assertViolation(f"{CATEGORIES}#/categories/1/items/0/runtime", "없는 언어 항목을 가리킵니다: ruby")

    def test_entry_points_to_missing_file(self) -> None:
        self.repo.edit(check_format.ENTRY_FILE, lambda data: data.update(concepts="data/no-such.json"))
        self.assertViolation("data/no-such.json#/", "파일이 없습니다")


class AllowedValueTest(CheckFormatTestCase):
    def test_invalid_correspondence(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(correspondence="partial"))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/correspondence", "허용되지 않은 대응 수준입니다: 'partial'")

    def test_invalid_change_kind(self) -> None:
        self.repo.write(PHP_CHANGES, {"changes": [language_change(kind="renamed")]})
        self.assertViolation(f"{PHP_CHANGES}#/changes/0/kind", "허용되지 않은 변경 종류입니다: 'renamed'")

    def test_invalid_verification_status(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(verification={"status": "checked"}))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/verification/status", "허용되지 않은 검증 상태입니다: 'checked'")

    def test_invalid_verification_status_on_runtime_requirement(self) -> None:
        self.repo.edit(
            LARAVEL_REQUIREMENTS,
            lambda data: data["runtime_requirements"][0].update(verification={"status": "검증됨"}),
        )
        self.assertViolation(
            f"{LARAVEL_REQUIREMENTS}#/runtime_requirements/0/verification/status",
            "허용되지 않은 검증 상태입니다",
        )

    def test_verified_with_requires_verified_status(self) -> None:
        self.repo.edit(
            PHP_CELLS,
            lambda data: data["cells"][0].update(
                verification={"status": "unverified", "verified_with": [{"runtime": "php", "version": "8.4.1"}]}
            ),
        )
        self.assertViolation(f"{PHP_CELLS}#/cells/0/verification/verified_with", "verified일 때만")

    def test_verified_without_verified_with(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(verification={"status": "verified"}))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/verification", "verified_with")

    def test_verified_with_empty_list(self) -> None:
        self.repo.edit(
            LARAVEL_REQUIREMENTS,
            lambda data: data["runtime_requirements"][0].update(
                verification={"status": "verified", "verified_with": [], "checked_on": "2026-12-05"}
            ),
        )
        self.assertViolation(
            f"{LARAVEL_REQUIREMENTS}#/runtime_requirements/0/verification/verified_with",
            "검증한 실행기가 하나 이상",
        )

    def test_verified_cell_with_runtime_passes(self) -> None:
        self.repo.edit(
            PHP_CELLS,
            lambda data: data["cells"][0].update(
                verification={
                    "status": "verified",
                    "verified_with": [{"runtime": "php", "version": "8.4.1"}],
                    "checked_on": "2026-12-05",
                }
            ),
        )
        self.assertEqual(self.repo.violations(), [])

    def test_unsupported_format_version(self) -> None:
        self.repo.edit(check_format.ENTRY_FILE, lambda data: data.update(format_version="2.0"))
        self.assertViolation(f"{check_format.ENTRY_FILE}#/format_version", "지원하지 않는 형식 버전")

    def test_unknown_field(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(level="same"))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/level", "형식에 없는 필드입니다: level")

    def test_invalid_version_text(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(introduced="8.4.1"))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/introduced", "주 또는 주.부 버전")

    def test_unsorted_item_versions(self) -> None:
        self.repo.edit(
            CATEGORIES,
            lambda data: data["categories"][0]["items"][0].update(versions=["8.2", "8.4", "8.3"]),
        )
        self.assertViolation(f"{CATEGORIES}#/categories/0/items/0/versions/2", "오름차순")

    def test_rust_versions_compare_numerically(self) -> None:
        """1.100은 1.99보다 뒤라서 오름차순 위반이 아니다."""
        rust = next(
            item
            for item in self.repo.read(CATEGORIES)["categories"][0]["items"]
            if item["id"] == "rust"
        )
        self.assertEqual(rust["versions"][-2:], ["1.99", "1.100"])
        self.assertLess(check_format.version_key("1.99"), check_format.version_key("1.100"))
        self.assertEqual(self.repo.violations(), [])

    def test_database_items_not_defined(self) -> None:
        self.repo.edit(
            CATEGORIES,
            lambda data: data["categories"][2]["items"].append({"id": "mysql", "name": "MySQL", "versions": ["8.4"]}),
        )
        self.assertViolation(f"{CATEGORIES}#/categories/2/items", "데이터베이스 항목의 자료 형식을 정하지 않았습니다")


class CorrespondenceRuleTest(CheckFormatTestCase):
    def test_none_without_alternative(self) -> None:
        self.repo.edit(TS_CELLS, lambda data: data["cells"][0].pop("alternative"))
        self.assertViolation(f"{TS_CELLS}#/cells/0", "대안 작성법(alternative)이 있어야 합니다")

    def test_none_with_incomplete_alternative(self) -> None:
        self.repo.edit(TS_CELLS, lambda data: data["cells"][0]["alternative"].pop("example"))
        self.assertViolation(f"{TS_CELLS}#/cells/0/alternative", "필수 필드가 없습니다: example")

    def test_alternative_only_for_none(self) -> None:
        def change(data: Any) -> None:
            data["cells"][0]["alternative"] = {"description": "대안", "example": "x"}

        self.repo.edit(PHP_CELLS, change)
        self.assertViolation(f"{PHP_CELLS}#/cells/0/alternative", "none일 때만")

    def test_similar_requires_differences(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].update(differences=[]))
        self.assertViolation(f"{PHP_CELLS}#/cells/0/differences", "의미 차이가 하나 이상")

    def test_same_has_no_differences(self) -> None:
        rust_cells = "data/languages/rust/cells.json"
        self.repo.edit(rust_cells, lambda data: data["cells"][0].update(differences=["함정"]))
        self.assertViolation(f"{rust_cells}#/cells/0/differences", "same이면 의미 차이를 적지 않습니다")


class ItemVersionReferenceTest(CheckFormatTestCase):
    def test_reference_with_unlisted_version(self) -> None:
        self.repo.write(PHP_REFERENCES, {"references": [reference("8.1")]})
        self.assertViolation(f"{PHP_REFERENCES}#/references/0/version", "다루는 버전 목록에 없는 버전입니다: 8.1")

    def test_reference_with_listed_version_passes(self) -> None:
        self.repo.write(PHP_REFERENCES, {"references": [reference("8.4"), reference("8.5")]})
        self.assertEqual(self.repo.violations(), [])

    def test_framework_reference_with_unlisted_version(self) -> None:
        laravel_references = "data/frameworks/laravel/references.json"
        entry = {
            "id": "laravel-11-upgrade",
            "version": "11",
            "kind": "changes",
            "title": "Laravel 11 업그레이드 안내",
            "url": "https://laravel.com/docs/11.x/upgrade",
        }
        self.repo.write(laravel_references, {"references": [entry]})
        self.assertViolation(f"{laravel_references}#/references/0/version", "다루는 버전 목록에 없는 버전입니다: 11")

    def test_reference_has_no_verification(self) -> None:
        self.repo.write(PHP_REFERENCES, {"references": [reference(verification={"status": "verified"})]})
        self.assertViolation(f"{PHP_REFERENCES}#/references/0/verification", "검증 상태를 달지 않습니다")

    def test_change_with_unlisted_version(self) -> None:
        self.repo.write(PHP_CHANGES, {"changes": [language_change(version="8.0")]})
        self.assertViolation(f"{PHP_CHANGES}#/changes/0/version", "다루는 버전 목록에 없는 버전입니다: 8.0")

    def test_style_with_unlisted_version(self) -> None:
        style = {
            "id": "example-style",
            "rule": "규칙",
            "example": "<?php",
            "versions": ["8.4", "9.0"],
            "verification": {"status": "unverified"},
            "sources": [{"title": "PER Coding Style", "url": "https://www.php-fig.org/per/coding-style/"}],
        }
        self.repo.write(PHP_STYLES, {"styles": [style]})
        self.assertViolation(f"{PHP_STYLES}#/styles/0/versions/1", "다루는 버전 목록에 없는 버전입니다: 9.0")

    def test_runtime_requirement_with_unlisted_version(self) -> None:
        self.repo.edit(LARAVEL_REQUIREMENTS, lambda data: data["runtime_requirements"][0].update(version="11"))
        self.assertViolation(
            f"{LARAVEL_REQUIREMENTS}#/runtime_requirements/0/version",
            "다루는 버전 목록에 없는 버전입니다: 11",
        )


class FileProblemTest(CheckFormatTestCase):
    def test_invalid_json_reports_line(self) -> None:
        (self.repo.root / CONCEPTS).write_text('{"concepts": [\n  {"id": "value-match"\n   "area": 6}]}', encoding="utf-8")
        self.assertViolation(f"{CONCEPTS}#/", "JSON 문법 오류(줄 3")
        # 개념 파일을 읽지 못한 원인 하나만 보고하고, 개념을 가리키는 칸마다 위반을 반복하지 않는다.
        self.assertEqual(len(self.repo.violations()), 1)

    def test_path_outside_repository(self) -> None:
        self.repo.edit(check_format.ENTRY_FILE, lambda data: data.update(concepts="../concepts.json"))
        self.assertViolation(f"{check_format.ENTRY_FILE}#/concepts", "상대 경로")

    def test_same_file_twice(self) -> None:
        self.repo.edit(
            check_format.ENTRY_FILE,
            lambda data: data["items"]["php"].update(styles=data["items"]["php"]["changes"]),
        )
        self.assertViolation(f"{check_format.ENTRY_FILE}#/items/php/styles", "같은 파일을 두 곳에서 가리킵니다")


@unittest.skipUnless(shutil.which("git"), "Git 인덱스 사례에는 Git이 필요합니다.")
class FlowArchiveTest(CheckFormatTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.git("init", "--quiet", "--template=")
        self.git("config", "core.autocrlf", "false")

    def git(self, *args: str, input_bytes: bytes = b"") -> bytes:
        result = subprocess.run(
            ["git", *args], cwd=self.repo.root, input=input_bytes, capture_output=True, check=True,
        )
        return result.stdout

    def write_bytes(self, name: str, content: bytes) -> None:
        path = self.repo.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    def stage_entries(self, entries: dict[str, int]) -> None:
        # 작업 파일 복사 없이 실제 blob 객체를 만들어 한도 경계를 검사한다.
        objects = {
            size: self.git("hash-object", "-w", "--stdin", input_bytes=b"x" * size).strip()
            for size in set(entries.values())
        }
        index_info = b"".join(
            b"100644 " + objects[size] + b"\t" + name.encode("utf-8") + b"\0"
            for name, size in entries.items()
        )
        self.git("update-index", "-z", "--index-info", input_bytes=index_info)

    def run_with_output(self) -> tuple[int, str, str]:
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = check_format.main(["--root", str(self.repo.root)])
        return code, stdout.getvalue(), stderr.getvalue()

    def test_counts_index_paths_and_unique_parent_directories(self) -> None:
        entries = {
            ".gitignore": b"ignored/\n",
            "files/nested/first.txt": b"same",
            "files/nested/second.txt": b"same",
            "files/other/빈 파일.txt": b"",
            "old.txt": b"removed",
        }
        for path, content in entries.items():
            self.write_bytes(path, content)
        self.write_bytes("ignored/file.txt", b"ignored")
        self.write_bytes("untracked/file.txt", b"untracked")
        self.write_bytes("intent/file.txt", b"intent")
        (self.repo.root / "empty-dir").mkdir()
        self.git("add", "--", *entries)
        self.git("add", "-N", "--", "intent/file.txt")
        self.git("rm", "--cached", "--", "old.txt")
        self.assertTrue((self.repo.root / "old.txt").exists())

        usage = check_format.flow_archive_usage(self.repo.root)
        self.assertEqual(usage, check_format.FlowArchiveUsage(7, 9, 17, ".gitignore"))

    def test_staged_blob_size_uses_the_committed_object_bytes(self) -> None:
        self.write_bytes(".gitattributes", b"*.txt text eol=crlf\n")
        self.write_bytes("line.txt", b"line\r\n" * 10)
        self.git("add", ".gitattributes", "line.txt")
        self.assertEqual(self.git("show", ":line.txt"), b"line\n" * 10)
        self.write_bytes("line.txt", b"unstaged edit\n" * 100)
        staged = self.git("rev-parse", ":line.txt").strip().decode("ascii")
        replacement = self.git("hash-object", "-w", "--stdin", input_bytes=b"local").strip().decode("ascii")
        self.git("replace", staged, replacement)
        self.assertEqual(self.git("cat-file", "-s", staged), b"5\n")

        self.assertEqual(
            check_format.flow_archive_usage(self.repo.root),
            check_format.FlowArchiveUsage(2, 50, 70, "line.txt"),
        )

    def test_sparse_checkout_includes_tracked_files_absent_from_disk(self) -> None:
        self.write_bytes("visible/entry.txt", b"on")
        self.write_bytes("omitted/nested/entry.txt", b"off disk")
        self.git("add", "visible", "omitted")
        self.git("-c", "user.name=형식 검사", "-c", "user.email=fixture@example.test",
                 "commit", "--quiet", "--no-gpg-sign", "-m", "희소 체크아웃 사례")
        self.git("sparse-checkout", "init", "--cone", "--sparse-index")
        self.git("sparse-checkout", "set", "visible")
        self.assertFalse((self.repo.root / "omitted/nested/entry.txt").exists())
        index = self.repo.root / ".git/index"
        previous_index = index.read_bytes()
        self.assertEqual(
            check_format.flow_archive_usage(self.repo.root),
            check_format.FlowArchiveUsage(5, 8, 10, "omitted/nested/entry.txt"),
        )
        self.assertEqual(index.read_bytes(), previous_index)

    def test_entry_boundary_and_one_over(self) -> None:
        limit = check_format.FLOW_ENTRY_LIMIT
        self.stage_entries({f"entries/{index:04d}.txt": 0 for index in range(limit - 1)})

        code, stdout, stderr = self.run_with_output()
        self.assertEqual(code, 0, stderr)
        self.assertIn(f"Git 트리 항목 {limit:,}/{limit:,}개", stdout)
        self.assertIn("경고: Git 트리 항목", stderr)

        self.stage_entries({"entries/extra.txt": 0})
        code, stdout, stderr = self.run_with_output()
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn(f"Git 트리 항목 {limit + 1:,}/{limit:,}개 (1개 초과)", stderr)

    def test_exact_file_and_total_boundaries_and_total_one_over(self) -> None:
        file_limit = check_format.FLOW_FILE_LIMIT
        total_limit = check_format.FLOW_TOTAL_LIMIT
        self.stage_entries({f"entry-{index}.bin": file_limit for index in range(total_limit // file_limit)})

        code, stdout, stderr = self.run_with_output()
        self.assertEqual(code, 0, stderr)
        self.assertIn(f"{file_limit:,}/{file_limit:,}바이트", stdout)
        self.assertIn(f"전체 파일 크기 {total_limit:,}/{total_limit:,}바이트", stdout)
        self.assertIn("경고: 가장 큰 파일", stderr)
        self.assertIn("경고: 전체 파일 크기", stderr)

        self.stage_entries({"extra.bin": 1})
        code, stdout, stderr = self.run_with_output()
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn(f"전체 파일 크기 {total_limit + 1:,}/{total_limit:,}바이트 (1바이트 초과)", stderr)
        self.assertNotIn("가장 큰 파일", stderr)

    def test_single_file_one_over(self) -> None:
        limit = check_format.FLOW_FILE_LIMIT
        self.stage_entries({"큰 파일.bin": limit + 1})
        code, stdout, stderr = self.run_with_output()
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn(f"'큰 파일.bin' {limit + 1:,}/{limit:,}바이트 (1바이트 초과)", stderr)
        self.assertNotIn("전체 파일 크기", stderr)

    def test_warning_includes_first_integer_at_eighty_percent(self) -> None:
        measurements = (
            ("entries", check_format.FLOW_ENTRY_LIMIT, "Git 트리 항목"),
            ("file_bytes", check_format.FLOW_FILE_LIMIT, "가장 큰 파일"),
            ("total_bytes", check_format.FLOW_TOTAL_LIMIT, "전체 파일 크기"),
        )
        for field, limit, label in measurements:
            first_warning = (limit * 80 + 99) // 100
            for used, expected_warning in ((first_warning - 1, False), (first_warning, True)):
                with self.subTest(field=field, used=used):
                    values = dict(entries=0, file_bytes=0, total_bytes=0)
                    values[field] = used
                    usage = check_format.FlowArchiveUsage(**values)
                    with patch.object(check_format, "flow_archive_usage", return_value=usage):
                        code, stdout, stderr = self.run_with_output()
                    self.assertEqual(code, 0)
                    self.assertIn(f"Flow 동기화 사용량: {label} {used:,}/{limit:,}", stdout)
                    self.assertEqual(f"경고: {label}" in stderr, expected_warning)

    def test_unmerged_path_cannot_produce_a_commit_snapshot(self) -> None:
        blob = self.git("hash-object", "-w", "--stdin", input_bytes=b"conflict").strip()
        self.git("update-index", "--index-info", input_bytes=b"100644 " + blob + b" 2\tconflict.txt\n")
        code, _, stderr = self.run_with_output()
        self.assertEqual(code, 1)
        self.assertIn("커밋할 상태를 확정하지 못한 Git 항목", stderr)
        self.assertIn("conflict.txt", stderr)

    def test_special_git_entries_cannot_be_measured_as_regular_files(self) -> None:
        blob = self.git("hash-object", "-w", "--stdin", input_bytes=b"target").strip().decode("ascii")
        self.git("update-index", "--add", "--cacheinfo", f"120000,{blob},link.txt")
        code, _, stderr = self.run_with_output()
        self.assertEqual(code, 1)
        self.assertIn("Flow에 보낼 수 있는 일반 파일이 아닙니다: 'link.txt'", stderr)

    def test_missing_blob_is_reported_without_guessed_size(self) -> None:
        object_id = self.git("hash-object", "--stdin", input_bytes="없는 객체".encode("utf-8")).strip().decode("ascii")
        self.git("update-index", "--add", "--cacheinfo", f"100644,{object_id},missing.txt")
        code, _, stderr = self.run_with_output()
        self.assertEqual(code, 1)
        self.assertIn("로컬 Git에서 파일의 blob 크기를 읽지 못했습니다: 'missing.txt'", stderr)

    def test_format_violation_keeps_existing_output(self) -> None:
        self.repo.edit(PHP_CELLS, lambda data: data["cells"][0].pop("verification"))
        with patch.object(check_format, "flow_archive_usage", side_effect=AssertionError("Git 검사 호출")):
            code, stdout, stderr = self.run_with_output()
        self.assertEqual(code, 1)
        self.assertEqual(stdout, f"{PHP_CELLS}#/cells/0: 필수 필드가 없습니다: verification\n")
        self.assertRegex(stderr, r"^형식 위반 1건 \(파일 \d+개 확인\)\n$")


if __name__ == "__main__":
    unittest.main()
