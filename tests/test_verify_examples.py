"""실행 검증 스크립트(tools/verify_examples.py)의 테스트.

실제 실행기 대신 가짜 실행기로 사례를 돌려, 버전별 판정·직전 버전 확인·미실행 이유·기록과 일치 확인, 검증 뒤에 바뀐 예제·사례 찾기를 본다.
마지막 두 테스트는 저장소의 실제 사례 정의와 자료가 마지막 실행 결과와 맞는지 확인한다(실행기는 쓰지 않음).
"""

from __future__ import annotations

import difflib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from typing import Any, Dict, List, Optional
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import verify_examples as ve  # noqa: E402


class FakeExecutor(ve.Executor):
    """검증 파일 내용(JSON)에 적힌 버전별 결과를 돌려주는 가짜 실행기.

    파일 내용 예: {"*": [0, "ok", ""], "1.1": [1, "", "error"], "missing": ["1.3"]}
    값은 [종료 코드, 표준 출력, 진단]이다. 맨 앞의 // 줄(자료 예제)은 무시한다.
    """

    language = "toy"

    def __init__(self) -> None:
        super().__init__(offline=True)
        self.calls: List[Optional[str]] = []

    def execute(self, mode: str, version: Optional[str], source: Path, workdir: Path, options: Dict[str, Any]) -> ve.Outcome:
        self.calls.append(version)
        lines = [line for line in source.read_text(encoding="utf-8").splitlines() if not line.startswith("//")]
        table = json.loads("\n".join(lines))
        if version in table.get("missing", []):
            return ve.Outcome(exit_code=None, missing_reason=f"toy {version} 실행기 없음")
        exit_code, stdout, diagnostics = table.get(version or "tool", table["*"])
        return ve.Outcome(exit_code=exit_code, stdout=stdout, diagnostics=diagnostics, runtimes=[("toy", f"{version or '0'}.0")])


class ToyRepository:
    """언어 항목 하나(toy)만 있는 임시 저장소."""

    def __init__(self, root: Path, versions: List[str]) -> None:
        self.root = root
        files = {kind: f"data/toy/{kind}.json" for kind in ("cells", "changes", "styles", "references")}
        self.write("library.json", {"format_version": "1.0", "areas": "data/areas.json", "categories": "data/categories.json",
                                    "concepts": "data/concepts.json", "items": {"toy": files}})
        self.write("data/categories.json", {"categories": [{"id": "language", "name": "언어", "items": [
            {"id": "toy", "name": "Toy", "versions": versions}]}]})
        self.write("data/toy/cells.json", {"cells": [{
            "concept": "value-match", "correspondence": "same", "syntax": "match", "example": "match x {}",
            "introduced": "1.0", "previous": None, "differences": [], "verification": {"status": "unverified"},
            "sources": [{"title": "t", "url": "https://example.com"}]}]})
        self.write("data/toy/changes.json", {"changes": [{
            "id": "toy-1-2-feature", "name": "기능", "version": "1.2", "kind": "added", "concept": "value-match",
            "verification": {"status": "unverified"}}]})
        self.write("data/toy/styles.json", {"styles": []})
        self.write("data/toy/references.json", {"references": []})
        self.write("verification/facts.json", {"facts": [{"id": "toy-fact", "language": "toy", "statement": "사실", "origin": "issue"}]})
        self.cases: List[Dict[str, Any]] = []

    def write(self, rel: str, data: Any) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def read(self, rel: str) -> Any:
        return json.loads((self.root / rel).read_text(encoding="utf-8"))

    def add_case(self, case_id: str, table: Dict[str, Any], prefix: str = "// match x {}\n", **fields: Any) -> None:
        name = f"{case_id}.toy"
        path = self.root / "verification" / "toy" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(prefix + json.dumps(table), encoding="utf-8")
        entry = {"id": case_id, "file": name}
        entry.update(fields)
        self.cases.append(entry)
        self.write("verification/toy/cases.json", {"cases": self.cases})

    def verify(self) -> Dict[str, Any]:
        self.executor = FakeExecutor()
        _, report = ve.verify(self.root, None, {"toy": self.executor}, jobs=2)
        return report

    @staticmethod
    def item(report: Dict[str, Any], target: str) -> Dict[str, Any]:
        return next(item for item in report["languages"]["toy"]["items"] if item["target"] == target)


PASS = {"*": [0, "ok", ""]}


class TypeScriptProjectTest(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = ToyRepository(Path(temp.name), ["5.9", "6.0"])
        categories = self.repo.read("data/categories.json")
        categories["categories"][0]["items"][0]["id"] = "typescript"
        self.repo.write("data/categories.json", categories)
        index = self.repo.read("library.json")
        index["items"]["typescript"] = index["items"].pop("toy")
        self.repo.write("library.json", index)
        self.repo.write("verification/facts.json", {"facts": []})
        self.repo.write("verification/typescript/project/tsconfig.json", {"files": ["main.ts", "src/helper.ts"]})
        for path, text in (
            ("main.ts", "import './src/helper';\n"),
            ("src/helper.ts", "export {};\n"),
        ):
            full = self.repo.root / "verification/typescript/project" / path
            full.parent.mkdir(parents=True, exist_ok=True)
            full.write_text(text, encoding="utf-8")
        self.case = {
            "id": "project", "file": "project/main.ts", "targets": ["changes/toy-1-2-feature"],
            "mode": "compile", "expect": {"result": "pass"},
            "options": {"project": "tsconfig.json", "files": ["tsconfig.json", "src/helper.ts"]},
        }
        self.write_case()

    def write_case(self) -> None:
        self.repo.write("verification/typescript/cases.json", {"cases": [self.case]})

    def test_project_inputs_are_copied_and_checked_for_freshness(self) -> None:
        executor = ve.TypeScriptExecutor(offline=True)

        def compile_project(command: List[str], cwd: Path) -> Any:
            self.assertIn("--noEmit", command)
            self.assertEqual(command[-2:], ["--project", "tsconfig.json"])
            self.assertNotIn("--target", command)
            self.assertNotIn("--strict", command)
            self.assertEqual((cwd / "main.ts").read_text(encoding="utf-8"), "import './src/helper';\n")
            self.assertTrue((cwd / "tsconfig.json").is_file())
            self.assertTrue((cwd / "src/helper.ts").is_file())
            return subprocess.CompletedProcess(command, 0, "", "")

        with patch.object(executor, "runtime", return_value=ve.Runtime("typescript", "6.0", ["tsc"], "6.0.3")), \
             patch.object(ve, "_run", side_effect=compile_project):
            library, report = ve.verify(self.repo.root, None, {"typescript": executor}, jobs=1)
        ve.write_results(library, report, "2026-12-06")
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [])

        project = self.repo.root / "verification/typescript/project"
        alternatives = {
            "tsconfig.json": b'{"compilerOptions":{"strict":true},"files":["main.ts","src/helper.ts"]}\n',
            "src/helper.ts": b"export const count = 6;\n",
        }
        for name, alternative in alternatives.items():
            with self.subTest(name=name):
                path = project / name
                original = path.read_bytes()
                path.write_bytes(alternative)
                try:
                    problems = ve.check_consistency(ve.load_library(self.repo.root))
                    self.assertTrue(any("프로젝트·보조 파일" in problem for problem in problems))
                finally:
                    path.write_bytes(original)

    def test_project_cannot_stage_a_file_outside_its_directory(self) -> None:
        self.case["options"]["files"].append("../cases.json")
        self.write_case()
        library = ve.load_library(self.repo.root)
        with self.assertRaisesRegex(ve.DefinitionError, "사례 내부의 상대 파일 경로"):
            ve.load_cases(self.repo.root, library, [])

    def test_typescript_style_runs_only_on_applicable_compilers(self) -> None:
        self.repo.write("data/toy/styles.json", {"styles": [{"id": "new-style", "versions": ["6.0"]}]})
        self.case["targets"] = ["styles/new-style"]
        self.write_case()
        library = ve.load_library(self.repo.root)
        case, = ve.load_cases(self.repo.root, library, [])["typescript"]
        self.assertEqual([run.version for run in ve.plan_case(library, case)], ["6.0"])


class VerifyExamplesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = ToyRepository(Path(self.temp.name), ["1.1", "1.2", "1.3"])
        self.repo.add_case("cell-example", PASS, targets=["cells/value-match"], expect={"result": "pass", "stdout": "ok"})

    def test_previous_version(self) -> None:
        self.assertEqual(ve.previous_version("1.65", ["1.56", "1.100"]), "1.64")
        self.assertEqual(ve.previous_version("8.5", ["8.2", "8.3", "8.4", "8.5"]), "8.4")
        self.assertEqual(ve.previous_version("3.11", ["3.11", "3.12"]), "3.10")
        self.assertIsNone(ve.previous_version("7.0", ["7.0"]))

    def test_all_versions_pass_marks_verified(self) -> None:
        report = self.repo.verify()
        item = self.repo.item(report, "cells/value-match")
        self.assertEqual(item["status"], "verified")
        self.assertEqual([entry["version"] for entry in item["verified_with"]], ["1.1.0", "1.2.0", "1.3.0"])
        self.assertEqual(item["outcome"], "pass")
        output = io.StringIO()
        ve.print_report(report, output)
        self.assertIn("통과   cells/value-match", output.getvalue())
        self.assertFalse(ve.has_failures(report))

    def test_introduced_version_passes_and_previous_fails(self) -> None:
        self.repo.add_case("change", {"*": [0, "", ""], "1.1": [1, "", "unknown syntax"]}, targets=["changes/toy-1-2-feature"],
                           expect={"result": "pass"}, since="1.2", before={"result": "fail", "output": "unknown syntax"})
        report = self.repo.verify()
        self.assertEqual(self.repo.item(report, "changes/toy-1-2-feature")["status"], "verified")

    def test_case_start_keeps_cutover_pair_and_check_rejects_stale_matrix(self) -> None:
        self.repo.add_case(
            "change", {"*": [0, "", ""], "1.1": [2, "", "기반 기능 없음"], "1.2": [1, "", "변경 전"]},
            targets=["changes/toy-1-2-feature"], **{"from": "1.2", "since": "1.3"},
            expect={"result": "pass"}, before={"result": "fail", "output": "변경 전"},
        )
        report = self.repo.verify()
        item = self.repo.item(report, "changes/toy-1-2-feature")
        self.assertEqual(item["status"], "verified")
        self.assertEqual(item["cases"][0]["matched"], ["1.2:fail", "1.3:pass"])

        ve.write_results(ve.load_library(self.repo.root), report, "2026-12-06")
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [])
        del self.repo.cases[-1]["from"]
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        self.assertIn("검증 사례나 실행할 버전", ve.check_consistency(ve.load_library(self.repo.root))[0])

    def test_case_start_cannot_hide_the_immediately_previous_version(self) -> None:
        self.repo.add_case(
            "change", PASS, targets=["changes/toy-1-2-feature"], **{"from": "1.2", "since": "1.2"},
            expect={"result": "pass"}, before={"result": "fail"},
        )
        with self.assertRaisesRegex(ve.DefinitionError, "from은 직전 버전 1.1보다 뒤일 수 없습니다"):
            self.repo.verify()

    def test_case_end_keeps_the_introduced_and_previous_versions(self) -> None:
        self.repo.add_case(
            "temporary-warning", {"*": [1, "", "이후 오류"], "1.1": [0, "", ""], "1.2": [0, "", "임시 경고"]},
            targets=["changes/toy-1-2-feature"],
            **{"from": "1.1", "since": "1.2", "through": "1.2"},
            expect={"result": "warn", "output": "임시 경고"}, before={"result": "pass"},
        )
        report = self.repo.verify()
        item = self.repo.item(report, "changes/toy-1-2-feature")
        self.assertEqual(item["cases"][0]["matched"], ["1.1:pass", "1.2:warn"])

        self.repo.cases[-1]["through"] = "1.1"
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        with self.assertRaisesRegex(ve.DefinitionError, "through는 도입 버전 1.2보다 앞일 수 없습니다"):
            self.repo.verify()

    def test_rust_edition_uses_the_older_edition_only_before_the_change(self) -> None:
        source = self.repo.root / "example.rs"
        source.write_text("fn main() {}\n", encoding="utf-8")
        case = ve.Case(
            language="rust", id="edition", file=source, targets=[], facts=[], mode="compile",
            options={"edition": "2024", "before_edition": "2021"},
            expect={"result": "pass"}, before={"result": "pass"}, since="1.85", previous=None,
        )
        seen = {}

        def execute(_mode, version, _source, _workdir, options):
            seen[version] = options["edition"]
            return ve.Outcome(exit_code=0)

        executor = ve.RustExecutor(offline=True)
        with patch.object(executor, "execute", side_effect=execute):
            ve.execute_runs(ve.plan_runs(case, ["1.84", "1.85", "1.86"]), {"rust": executor}, jobs=1)
        self.assertEqual(seen, {"1.84": "2021", "1.85": "2024", "1.86": "2024"})

    def test_rust_warning_cutover_requires_warning_absence_on_pass(self) -> None:
        source = self.repo.root / "example.rs"
        source.write_text("fn main() {}\n", encoding="utf-8")
        case = ve.Case(
            language="rust", id="warning", file=source, targets=[], facts=[], mode="compile", options={},
            expect={"result": "warn", "output": "(?m)^warning: 변경된 lint$"},
            before={"result": "pass"}, since="1.85", previous=None,
        )
        runs = ve.plan_runs(case, ["1.84", "1.85"])
        executor = ve.RustExecutor(offline=True)
        outcome = ve.Outcome(exit_code=0, diagnostics="warning: 변경된 lint\n")
        with patch.object(executor, "execute", return_value=outcome):
            ve.execute_runs(runs, {"rust": executor}, jobs=1)
        self.assertEqual([run.verdict for run in runs], ["mismatch", "match"])

    def test_rust_auxiliary_library_precedes_primary_compile(self) -> None:
        root = self.repo.root
        source = root / "primary.rs"
        source.write_text("fn main() {}\n", encoding="utf-8")
        auxiliary = root / "entry.rs"
        auxiliary.write_text("pub struct Entry;\n", encoding="utf-8")
        case = ve.Case(
            language="rust", id="cross-crate", file=source, targets=[], facts=[], mode="compile",
            options={"library": "entry.rs", "typecheck_only": True}, support_files=(Path("entry.rs"),),
            expect={"result": "pass"}, before=None, since=None, previous=None,
        )
        calls = []
        executor = ve.RustExecutor(offline=True)

        def compile_fixture(command, cwd):
            calls.append(command)
            self.assertTrue((cwd / "entry.rs").is_file())
            return subprocess.CompletedProcess(command, 0, "", "")

        with patch.object(executor, "runtime", return_value=ve.Runtime("rust", "1.83", ["rustc"], "1.83.0")), \
             patch.object(ve, "_run", side_effect=compile_fixture):
            ve.execute_runs(ve.plan_runs(case, ["1.83"]), {"rust": executor}, jobs=1)
        self.assertEqual(len(calls), 2)
        self.assertIn("rlib", calls[0])
        self.assertEqual(calls[0][-1], "entry.rs")
        self.assertIn("--extern", calls[1])
        self.assertTrue(any(arg.endswith("/libfixture_aux.rlib") and arg.startswith("fixture_aux=") for arg in calls[1]))
        self.assertIn("--emit=metadata", calls[1])

    def test_declared_unverified_case_keeps_reason_without_running(self) -> None:
        self.repo.add_case(
            "documented-change", PASS, targets=["changes/toy-1-2-feature"],
            mode="unverified", note="실행 결과가 변하지 않는 소프트 폐기",
        )
        report = self.repo.verify()
        item = self.repo.item(report, "changes/toy-1-2-feature")
        self.assertEqual(item["status"], "unverified")
        self.assertEqual(item["outcome"], "not-run")
        self.assertEqual(item["cases"][0]["matched"], [])
        self.assertEqual(item["reasons"], ["documented-change: 실행 결과가 변하지 않는 소프트 폐기"])
        self.assertEqual(sorted(self.repo.executor.calls), ["1.1", "1.2", "1.3"])
        self.assertFalse(ve.has_failures(report))

        ve.write_results(ve.load_library(self.repo.root), report, "2026-12-06")
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [])
        self.repo.cases[-1]["note"] = "수정한 사유"
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        self.assertIn("선언한 미검증 이유", ve.check_consistency(ve.load_library(self.repo.root))[0])

    def test_example_passing_on_previous_version_is_failure(self) -> None:
        """도입 버전 전에도 통과하는 잘못된 예제는 실패로 잡는다(REQ-006)."""
        self.repo.add_case("change", PASS, targets=["changes/toy-1-2-feature"],
                           expect={"result": "pass"}, since="1.2", before={"result": "fail"})
        report = self.repo.verify()
        item = self.repo.item(report, "changes/toy-1-2-feature")
        self.assertEqual(item["status"], "unverified")
        self.assertIn("change 1.1: 기대: 실패, 실제: 통과", item["reasons"])
        self.assertEqual(item["outcome"], "fail")
        self.assertTrue(ve.has_failures(report))

    def test_previous_version_outside_covered_range_is_run(self) -> None:
        self.repo = ToyRepository(Path(self.temp.name), ["1.2", "1.3"])
        self.repo.add_case("cell-example", PASS, targets=["cells/value-match"], expect={"result": "pass"})
        self.repo.add_case("change", PASS, targets=["changes/toy-1-2-feature"],
                           expect={"result": "pass"}, since="1.2", before={"result": "fail"})
        report = self.repo.verify()
        self.assertIn("1.1", self.repo.executor.calls)
        self.assertEqual(self.repo.executor.calls.count("1.2"), 2)  # 사례 cell-example과 change
        self.assertIn("change 1.1: 기대: 실패, 실제: 통과", self.repo.item(report, "changes/toy-1-2-feature")["reasons"])

    def test_introduced_version_outside_covered_range_is_run(self) -> None:
        self.repo = ToyRepository(Path(self.temp.name), ["1.2", "1.3"])
        self.repo.add_case("cell-example", {"*": [0, "", ""], "1.0": [1, "", "unknown"], "1.1": [1, "", "regressed"]},
                           targets=["cells/value-match"], expect={"result": "pass"}, since="1.1", previous="1.0", before={"result": "fail"})
        report = self.repo.verify()
        self.assertEqual(sorted(self.repo.executor.calls), ["1.0", "1.1", "1.2", "1.3"])
        self.assertIn("cell-example 1.1: 기대: 통과, 실제: 실패(종료 코드 1)", self.repo.item(report, "cells/value-match")["reasons"])

    def test_failure_with_wrong_message_is_mismatch(self) -> None:
        self.repo.add_case("change", {"*": [0, "", ""], "1.1": [1, "", "other error"]}, targets=["changes/toy-1-2-feature"],
                           expect={"result": "pass"}, since="1.2", before={"result": "fail", "output": "unknown syntax"})
        item = self.repo.item(self.repo.verify(), "changes/toy-1-2-feature")
        self.assertEqual(item["status"], "unverified")
        self.assertIn("기대한 오류 문구가 없음", item["reasons"][0])

    def test_missing_runtime_is_unverified_with_reason_not_failure(self) -> None:
        self.repo.cases.clear()
        self.repo.add_case("cell-example", {"*": [0, "ok", ""], "missing": ["1.3"]}, targets=["cells/value-match"], expect={"result": "pass"})
        report = self.repo.verify()
        item = self.repo.item(report, "cells/value-match")
        self.assertEqual(item["status"], "unverified")
        self.assertEqual(item["reasons"], ["cell-example 1.3: toy 1.3 실행기 없음"])
        self.assertEqual(item["outcome"], "not-run")
        self.assertFalse(ve.has_failures(report))

    def test_target_without_case_is_unverified(self) -> None:
        item = self.repo.item(self.repo.verify(), "changes/toy-1-2-feature")
        self.assertEqual(item["status"], "unverified")
        self.assertEqual(item["reasons"], ["검증 사례 없음"])
        self.assertEqual(item["outcome"], "no-case")

    def test_output_mismatch_and_warning(self) -> None:
        self.repo.cases.clear()
        self.repo.add_case("cell-example", {"*": [0, "다른 값", ""]}, targets=["cells/value-match"], expect={"result": "pass", "stdout": "ok"})
        self.repo.add_case("warn", {"*": [0, "", "Deprecated: old"]}, targets=["cells/value-match"], expect={"result": "warn", "output": "Deprecated"})
        item = self.repo.item(self.repo.verify(), "cells/value-match")
        self.assertEqual(item["status"], "unverified")
        self.assertTrue(all("cell-example" in reason for reason in item["reasons"]))
        self.assertIn("출력이 기대와 다름", item["reasons"][0])

    def test_example_must_be_in_verification_file(self) -> None:
        self.repo.cases.clear()
        self.repo.add_case("cell-example", PASS, prefix="// 다른 코드\n", targets=["cells/value-match"], expect={"result": "pass"})
        report = self.repo.verify()
        item = self.repo.item(report, "cells/value-match")
        self.assertEqual(item["status"], "unverified")
        self.assertIn("자료의 예제가 검증 파일에 없음(예제와 검증 코드가 다름)", item["reasons"])
        self.assertTrue(ve.has_failures(report))

    def test_fact_status_follows_cases(self) -> None:
        self.repo.add_case("fact-case", {"*": [1, "", "boom"]}, facts=["toy-fact"], expect={"result": "pass"})
        fact = self.repo.verify()["facts"][0]
        self.assertEqual(fact["status"], "unverified")
        self.assertTrue(fact["reasons"])

    def test_definition_errors(self) -> None:
        self.repo.add_case("bad-target", PASS, targets=["cells/no-such-concept"], expect={"result": "pass"})
        with self.assertRaises(ve.DefinitionError):
            self.repo.verify()
        self.repo.cases.pop()
        self.repo.add_case("no-before", PASS, targets=["changes/toy-1-2-feature"], expect={"result": "pass"}, since="1.2")
        with self.assertRaises(ve.DefinitionError):
            self.repo.verify()

    def test_write_then_check_detects_hand_edit(self) -> None:
        library, report = ve.verify(self.repo.root, None, {"toy": FakeExecutor()}, jobs=1)
        ve.write_results(library, report, "2026-12-05")
        cell = self.repo.read("data/toy/cells.json")["cells"][0]
        self.assertEqual(cell["verification"]["status"], "verified")
        self.assertEqual(cell["verification"]["checked_on"], "2026-12-05")
        self.assertEqual(self.repo.read("data/toy/changes.json")["changes"][0]["verification"], {"status": "unverified"})
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [])

        changes = self.repo.read("data/toy/changes.json")
        changes["changes"][0]["verification"] = {"status": "verified", "verified_with": [{"runtime": "toy", "version": "1.2"}]}
        self.repo.write("data/toy/changes.json", changes)
        problems = ve.check_consistency(ve.load_library(self.repo.root))
        self.assertEqual(problems, ["toy changes/toy-1-2-feature: 자료의 검증 상태가 마지막 실행 결과와 다릅니다"])

    def write_results(self) -> None:
        library, report = ve.verify(self.repo.root, None, {"toy": FakeExecutor()}, jobs=1)
        ve.write_results(library, report, "2026-12-05")
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [])

    def test_result_layout_preserves_fields_and_repeats_bytes(self) -> None:
        self.repo.add_case(
            "mixed", {"1.2": [1, "", "다른 진단\n다음 줄"], "missing": ["1.3"], "*": [0, "ok", ""]},
            targets=["changes/toy-1-2-feature"], facts=["toy-fact"], expect={"result": "pass"},
        )
        library = ve.load_library(self.repo.root)
        report = self.repo.verify()
        report["languages"]["toy"]["checked_on"] = "2026-12-05"
        previous = {
            "note": "tools/verify_examples.py --write가 만든 마지막 실행 결과입니다. 손으로 고치지 않습니다.",
            **report,
        }
        self.repo.write(ve.RESULTS_FILE, previous)
        result_path = self.repo.root / ve.RESULTS_FILE
        self.assertIn(b'        {\n', result_path.read_bytes())
        ve.write_results(library, report, "2026-12-05")
        first = result_path.read_bytes()
        self.assertEqual(self.repo.read(ve.RESULTS_FILE), previous)

        ve.write_results(library, self.repo.verify(), "2026-12-05")
        self.assertEqual(result_path.read_bytes(), first)

    def test_added_target_keeps_existing_result_lines_at_every_position(self) -> None:
        result_path = self.repo.root / ve.RESULTS_FILE
        for position, kind, index in (("처음", "cells", 0), ("중간", "cells", 1), ("끝", "styles", 0)):
            with self.subTest(position=position):
                self.write_results()
                before = result_path.read_text(encoding="utf-8").splitlines()
                rel = f"data/toy/{kind}.json"
                original = self.repo.read(rel)
                added_target = {"verification": {"status": "unverified"}}
                added_target["concept" if kind == "cells" else "id"] = "added"
                updated = {kind: original[kind][:index] + [added_target] + original[kind][index:]}
                try:
                    self.repo.write(rel, updated)
                    self.write_results()
                    after = result_path.read_text(encoding="utf-8").splitlines()
                    rows_before = [line for line in before if line.lstrip().startswith('{"target":')]
                    rows_after = [line for line in after if line.lstrip().startswith('{"target":')]
                    result_index = {"처음": 0, "중간": 1, "끝": 2}[position]
                    self.assertEqual(rows_after[:result_index] + rows_after[result_index + 1:], rows_before)
                    added = rows_after[result_index].strip()
                    self.assertEqual(json.loads(added)["target"], f"{kind}/added")

                    diff = list(difflib.ndiff(before, after))
                    removed = [line[2:].strip() for line in diff if line.startswith("- ")]
                    inserted = [line[2:].strip() for line in diff if line.startswith("+ ")]
                    self.assertEqual(removed, ['"summary": {"verified":1,"unverified":1,"failed":0},'])
                    self.assertCountEqual(inserted, [added, ",", '"summary": {"verified":1,"unverified":2,"failed":0},'])
                finally:
                    self.repo.write(rel, original)

    def test_check_detects_missing_results_and_old_targets(self) -> None:
        self.write_results()
        library = ve.load_library(self.repo.root)
        result_path = self.repo.root / ve.RESULTS_FILE
        results = self.repo.read(ve.RESULTS_FILE)
        result_path.unlink()
        self.assertEqual(ve.check_consistency(library), [f"{ve.RESULTS_FILE}이 없습니다. --write로 한 번 실행하세요"])

        ve.write_results_json(result_path, {**results, "languages": {}})
        self.assertEqual(ve.check_consistency(library), ["toy: 실행 결과가 없습니다"])

        section = results["languages"]["toy"]
        items = section["items"]
        section["items"] = items[:-1]
        ve.write_results_json(result_path, results)
        self.assertEqual(ve.check_consistency(library), ["toy changes/toy-1-2-feature: 실행 결과에 없는 자료입니다"])

        section["items"] = items
        ve.write_results_json(result_path, results)
        self.repo.write("data/toy/changes.json", {"changes": []})
        self.assertEqual(
            ve.check_consistency(ve.load_library(self.repo.root)),
            ["toy changes/toy-1-2-feature: 자료에 없는 실행 결과입니다"],
        )

    def test_check_detects_missing_and_changed_unverified_reasons(self) -> None:
        self.repo.add_case(
            "declared", PASS, targets=["changes/toy-1-2-feature"],
            mode="unverified", note="실행 조건을 갖추지 못했습니다.",
        )
        self.write_results()
        results = self.repo.read(ve.RESULTS_FILE)
        changed_reason = "toy changes/toy-1-2-feature: 선언한 미검증 이유가 마지막 실행 결과와 다릅니다"
        self.repo.item(results, "changes/toy-1-2-feature").pop("reasons")
        ve.write_results_json(self.repo.root / ve.RESULTS_FILE, results)
        self.assertEqual(
            ve.check_consistency(ve.load_library(self.repo.root)),
            ["toy changes/toy-1-2-feature: 미검증인데 이유가 없습니다", changed_reason],
        )

        self.write_results()
        self.repo.cases[-1]["note"] = "새 실행 조건을 확인해야 합니다."
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [changed_reason])

    def test_check_detects_example_changed_after_run(self) -> None:
        """검증된 뒤에 자료의 예제만 바꾸면 실행하지 않고도 잡는다."""
        self.write_results()
        cells = self.repo.read("data/toy/cells.json")
        cells["cells"][0]["example"] = "match y {}"
        self.repo.write("data/toy/cells.json", cells)
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)),
                         ["toy cells/value-match: 자료의 예제가 검증 파일에 없습니다(마지막 실행 뒤에 예제나 검증 파일이 바뀜)"])
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(ve.main(["--root", str(self.repo.root), "--check"]), 1)
        self.assertIn("--write", output.getvalue())

    def test_check_allows_text_changed_after_run(self) -> None:
        """실행으로 확인하지 않는 설명 문장은 바꿔도 다시 실행하라고 하지 않는다."""
        self.write_results()
        cells = self.repo.read("data/toy/cells.json")
        cells["cells"][0]["notes"] = ["고친 설명"]
        self.repo.write("data/toy/cells.json", cells)
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [])

    def test_check_detects_cases_or_versions_changed_after_run(self) -> None:
        stale = ["toy cells/value-match: 검증 사례나 실행할 버전이 마지막 실행과 다릅니다(사례 정의나 다루는 버전이 바뀜)"]
        self.write_results()
        self.repo.add_case("cell-extra", PASS, targets=["cells/value-match"], expect={"result": "pass"})
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), stale)

        self.repo.cases.pop()
        self.repo.cases[0]["expect"] = {"result": "warn", "output": "old"}
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), stale)

        self.repo.cases[0]["expect"] = {"result": "pass", "stdout": "ok"}
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), [])
        saved_case = self.repo.cases.pop()
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        self.assertEqual(
            ve.check_consistency(ve.load_library(self.repo.root)),
            ["toy cells/value-match: 자료의 예제가 검증 파일에 없습니다(마지막 실행 뒤에 예제나 검증 파일이 바뀜)", *stale],
        )
        self.repo.cases.append(saved_case)
        self.repo.write("verification/toy/cases.json", {"cases": self.repo.cases})
        categories = self.repo.read("data/categories.json")
        categories["categories"][0]["items"][0]["versions"].append("1.4")
        self.repo.write("data/categories.json", categories)
        self.assertEqual(ve.check_consistency(ve.load_library(self.repo.root)), stale)


class RepositoryVerificationTest(unittest.TestCase):
    def test_repository_case_definitions_cover_every_target(self) -> None:
        library = ve.load_library(REPO_ROOT)
        cases = ve.load_cases(REPO_ROOT, library, ve.load_facts(REPO_ROOT))
        for language in library.versions:
            covered = {target for case in cases[language] for target in case.targets}
            for target in library.targets(language):
                with self.subTest(language=language, target=target):
                    self.assertIn(target, covered)

    def test_repository_data_matches_last_run(self) -> None:
        """자료의 검증 상태가 verification/results.json의 마지막 실행 결과와 같다(REQ-008)."""
        self.assertEqual(ve.check_consistency(ve.load_library(REPO_ROOT)), [])
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(ve.main(["--root", str(REPO_ROOT), "--check"]), 0)


if __name__ == "__main__":
    unittest.main()
