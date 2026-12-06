"""Laravel 검증 스크립트(tools/verify_laravel.py)의 테스트.

실제 Composer·PHP 대신 가짜 환경으로 설치·실행 결과를 정해, 필요한 PHP 버전의 설치 판정, 버전별 변경의 직전 버전 확인,
미실행 이유, 기록과 일치 확인, 검증 뒤에 바뀐 예제·사례 찾기를 본다. 마지막 테스트들은 저장소의 실제 사례 정의와 자료가 마지막 실행 결과와 맞는지 확인한다.
"""

from __future__ import annotations

import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import verify_examples as ve  # noqa: E402
import verify_laravel as vl  # noqa: E402

REJECTED = "  - laravel/framework[v13.0.0, ..., v13.45.0] require php ^8.3 -> your php version (8.2.30) does not satisfy that requirement."


class FakeEnvironment(vl.Environment):
    """설치 결과는 installs 표로, 실행 결과는 검증 파일에 적은 JSON 표로 정하는 가짜 환경.

    installs 값: ("ok", 설치된 버전) | ("rejected", 진단) | ("missing", 이유). 표에 없으면 ("ok", "<버전>.5.0").
    검증 파일 예: {"*": [0, "ok", ""], "11": [1, "", "error"]}. 값은 [종료 코드, 표준 출력, 진단]이고 키는 Laravel 버전이다.
    맨 앞의 // 줄(자료 예제)은 무시한다. 설치 확인 파일은 설치된 버전을 출력한다.
    """

    def __init__(self, installs: Optional[Dict[Tuple[str, str, str], Tuple[str, str]]] = None) -> None:
        self.installs = installs or {}
        self.install_calls: List[Tuple[str, str, str]] = []
        self.run_calls: List[Tuple[str, str, str]] = []

    def install(self, package: str, version: str, php: str) -> vl.Installation:
        self.install_calls.append((package, version, php))
        kind, value = self.installs.get((package, version, php), ("ok", f"{version.lstrip('^')}.5.0"))
        runtimes = [("php", f"{php}.9")]
        if kind == "rejected":
            return vl.Installation(ve.Outcome(exit_code=2, diagnostics=value, runtimes=runtimes), runtimes=runtimes)
        if kind == "missing":
            return vl.Installation(ve.Outcome(exit_code=None, missing_reason=value), runtimes=runtimes)
        runtimes.append((vl.PACKAGE_RUNTIMES[package], value))
        return vl.Installation(ve.Outcome(exit_code=0, runtimes=runtimes), project=Path("/fake") / version / value, runtimes=runtimes)

    def run(self, installation: vl.Installation, php: str, source: Path, mode: str) -> ve.Outcome:
        assert installation.project is not None
        version, full = installation.project.parent.name, installation.project.name
        self.run_calls.append((version, php, mode))
        text = source.read_text(encoding="utf-8")
        if text.startswith("<?php"):  # 설치 확인 파일
            return ve.Outcome(exit_code=0, stdout=f"{full}\n12\n", runtimes=list(installation.runtimes))
        table = json.loads("\n".join(line for line in text.splitlines() if not line.startswith("//")))
        exit_code, stdout, diagnostics = table.get(version, table["*"]) if mode != "style" else table["*"]
        return ve.Outcome(exit_code=exit_code, stdout=stdout, diagnostics=diagnostics, runtimes=list(installation.runtimes))


class ToyRepository:
    """프레임워크 항목 laravel 하나만 있는 임시 저장소."""

    def __init__(self, root: Path, minimums: Optional[Dict[str, str]] = None) -> None:
        self.root = root
        files = {
            "changes": "data/laravel/changes.json", "practices": "data/laravel/practices.json",
            "references": "data/laravel/references.json", "runtime_requirements": "data/laravel/runtime-requirements.json",
        }
        self.write("library.json", {"format_version": "1.0", "areas": "data/areas.json", "categories": "data/categories.json",
                                    "concepts": "data/concepts.json", "items": {"laravel": files}})
        self.write("data/categories.json", {"categories": [
            {"id": "language", "name": "언어", "items": []},
            {"id": "framework", "name": "프레임워크", "items": [{"id": "laravel", "name": "Laravel", "runtime": "php", "versions": ["12", "13"]}]},
        ]})
        self.write("data/laravel/changes.json", {"changes": [{
            "id": "laravel-13-new-name", "name": "새 이름", "version": "13", "kind": "changed",
            "verification": {"status": "unverified"}, "previous": {"description": "옛 이름", "example": "old_name();"}}]})
        self.write("data/laravel/practices.json", {"practices": [{
            "id": "laravel-good-habit", "rule": "규칙", "example": "good();", "verification": {"status": "unverified"},
            "sources": [{"title": "t", "url": "https://example.com"}]}]})
        self.write("data/laravel/references.json", {"references": []})
        minimums = minimums or {"12": "8.2", "13": "8.3"}
        self.write("data/laravel/runtime-requirements.json", {"runtime_requirements": [
            {"version": version, "minimum": minimum, "verification": {"status": "unverified"}} for version, minimum in minimums.items()]})
        (root / "verification" / "laravel").mkdir(parents=True, exist_ok=True)
        (root / "verification" / "laravel" / vl.INSTALL_PROBE).write_text("<?php\n", encoding="utf-8")
        self.cases: List[Dict[str, Any]] = []
        self.top: Dict[str, Any] = {"php": "8.3", "facts": [
            {"id": "laravel-13-php-minimum", "statement": "Laravel 13의 PHP 최소 버전은 8.3이다", "targets": ["runtime_requirements/13"], "origin": "issue"}]}
        self.save()

    def write(self, rel: str, data: Any) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def read(self, rel: str) -> Any:
        return json.loads((self.root / rel).read_text(encoding="utf-8"))

    def save(self) -> None:
        self.write(vl.CASES_FILE, dict(self.top, cases=self.cases))

    def add_case(self, case_id: str, table: Dict[str, Any], prefix: str = "", **fields: Any) -> None:
        name = f"{case_id}.toy"
        (self.root / "verification" / "laravel" / name).write_text(prefix + json.dumps(table), encoding="utf-8")
        entry = {"id": case_id, "file": name}
        entry.update(fields)
        self.cases.append(entry)
        self.save()

    def add_default_cases(self) -> None:
        self.add_case("new-name", {"*": [0, "ok", ""], "12": [1, "", "Class \"NewName\" not found"]}, targets=["changes/laravel-13-new-name"],
                      expect={"result": "pass", "stdout": "ok"}, since="13", before={"result": "fail", "output": "not found"})
        self.add_case("old-name", {"*": [0, "", "Warning: old"], "12": [0, "old", ""]}, prefix="// old_name();\n",
                      targets=["changes/laravel-13-new-name"], expect={"result": "warn", "output": "old"}, since="13",
                      before={"result": "pass", "stdout": "old"})
        self.add_case("habit", {"*": [0, "ok", ""]}, prefix="// good();\n", targets=["practices/laravel-good-habit"], expect={"result": "pass"})

    def verify(self, environment: Optional[FakeEnvironment] = None) -> Dict[str, Any]:
        self.environment = environment or FakeEnvironment()
        _, report = vl.verify(self.root, self.environment, jobs=2)
        return report

    @staticmethod
    def item(report: Dict[str, Any], target: str) -> Dict[str, Any]:
        return next(item for item in report["items"] if item["target"] == target)


class VerifyLaravelTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = ToyRepository(Path(self.temp.name))
        self.repo.add_default_cases()

    def rejected(self, version: str, php: str) -> Dict[Tuple[str, str, str], Tuple[str, str]]:
        return {("laravel/framework", version, php): ("rejected", REJECTED)}

    def all_rejections(self) -> Dict[Tuple[str, str, str], Tuple[str, str]]:
        installs = self.rejected("12", "8.1")
        installs.update(self.rejected("13", "8.2"))
        return installs

    def test_application_case_installs_both_skeleton_majors(self) -> None:
        self.repo.add_case(
            "app-default", {"*": [0, "제한", ""], "12": [0, "이전 기본값", ""]},
            targets=["changes/laravel-13-new-name"], mode="application",
            expect={"result": "pass", "stdout": "제한"}, since="13",
            before={"result": "pass", "stdout": "이전 기본값"},
        )
        item = self.repo.item(self.repo.verify(FakeEnvironment(self.all_rejections())), "changes/laravel-13-new-name")
        outcomes = {case["id"]: case["matched"] for case in item["cases"]}
        self.assertEqual(outcomes["app-default"], ["Laravel 12 앱 스켈레톤:pass", "Laravel 13 앱 스켈레톤:pass"])
        self.assertIn(("laravel/laravel", "12", "8.3"), self.repo.environment.install_calls)
        self.assertIn(("laravel/laravel", "13", "8.3"), self.repo.environment.install_calls)

    def test_pinned_release_is_installed_and_part_of_persisted_plan(self) -> None:
        self.repo.add_case(
            "historical", {"*": [0, "변경", ""], "12.0.1": [0, "이전", ""]},
            targets=["changes/laravel-13-new-name"], releases={"12": "12.0.1"},
            expect={"result": "pass", "stdout": "변경"}, since="13",
            before={"result": "pass", "stdout": "이전"},
        )
        installs = self.all_rejections()
        installs[("laravel/framework", "12.0.1", "8.3")] = ("ok", "12.0.1")
        report = self.repo.verify(FakeEnvironment(installs))
        item = self.repo.item(report, "changes/laravel-13-new-name")
        cases = {case["id"]: case["matched"] for case in item["cases"]}
        self.assertEqual(cases["historical"], ["Laravel 12.0.1:pass", "Laravel 13:pass"])
        self.assertIn(("laravel/framework", "12.0.1", "8.3"), self.repo.environment.install_calls)

        vl.write_results(vl.load_framework(self.repo.root), report, "2026-12-06")
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)), [])
        self.repo.cases[-1]["releases"]["12"] = "12.1.0"
        self.repo.save()
        self.assertIn("검증 사례나 실행할 버전", vl.check_consistency(vl.load_framework(self.repo.root))[0])

    def test_release_must_belong_to_a_planned_major(self) -> None:
        self.repo.add_case(
            "historical", {"*": [0, "변경", ""]},
            targets=["changes/laravel-13-new-name"], releases={"12": "13.0.0"},
            expect={"result": "pass"}, since="13", before={"result": "pass"},
        )
        with self.assertRaisesRegex(vl.DefinitionError, "같은 정식 릴리스를 적습니다"):
            self.repo.verify()

    def test_install_below_minimum_rejected_is_recorded_as_expected_failure(self) -> None:
        """요구 PHP보다 낮은 PHP에서 설치가 거부되면 그 실행을 '실패(기대대로)'로 기록하고 필요한 PHP 버전은 검증됨이 된다."""
        report = self.repo.verify(FakeEnvironment(self.all_rejections()))
        item = self.repo.item(report, "runtime_requirements/13")
        self.assertEqual(item["status"], "verified")
        install_cases = {case["id"]: case for case in item["cases"]}
        self.assertEqual(install_cases["install-13-php-8.2"]["matched"], ["Laravel 13 · PHP 8.2:fail"])
        self.assertEqual(install_cases["install-13-php-8.3"]["matched"], ["Laravel 13 · PHP 8.3:pass"])
        self.assertEqual(item["verified_with"], [{"runtime": "laravel", "version": "13.5.0"},
                                                 {"runtime": "php", "version": "8.2.9"}, {"runtime": "php", "version": "8.3.9"}])
        self.assertEqual(report["facts"][0]["status"], "verified")
        self.assertIn(("laravel/framework", "13", "8.2"), self.repo.environment.install_calls)
        output = io.StringIO()
        vl.print_report(report, output)
        self.assertIn("Laravel 13 · PHP 8.2: 설치 거부(기대대로)", output.getvalue())
        self.assertFalse(vl.has_failures(report))

    def test_install_below_minimum_passing_is_failure(self) -> None:
        """바로 앞 PHP 버전에서도 설치되면 자료의 최소 버전이 틀린 것이므로 실패로 잡는다."""
        report = self.repo.verify(FakeEnvironment(self.rejected("12", "8.1")))
        item = self.repo.item(report, "runtime_requirements/13")
        self.assertEqual(item["status"], "unverified")
        self.assertEqual(item["outcome"], "fail")
        self.assertIn("install-13-php-8.2 Laravel 13 · PHP 8.2: 기대: 실패, 실제: 통과", item["reasons"])
        fact = report["facts"][0]
        self.assertEqual(fact["status"], "unverified")
        self.assertIn("runtime_requirements/13이(가) 검증되지 않음", fact["reasons"])
        self.assertTrue(vl.has_failures(report))

    def test_install_on_minimum_rejected_is_failure(self) -> None:
        installs = self.all_rejections()
        installs[("laravel/framework", "13", "8.3")] = ("rejected", REJECTED)
        item = self.repo.item(self.repo.verify(FakeEnvironment(installs)), "runtime_requirements/13")
        self.assertEqual(item["outcome"], "fail")
        self.assertIn("install-13-php-8.3 Laravel 13 · PHP 8.3: 기대: 통과, 실제: 실패(종료 코드 2)", item["reasons"])

    def test_install_failure_for_other_reason_is_not_expected_failure(self) -> None:
        """PHP 버전과 무관한 이유로 거부되면 기대한 실패가 아니다."""
        installs = self.all_rejections()
        installs[("laravel/framework", "13", "8.2")] = ("rejected", "laravel/framework requires ext-mbstring * -> it is missing")
        item = self.repo.item(self.repo.verify(FakeEnvironment(installs)), "runtime_requirements/13")
        self.assertEqual(item["outcome"], "fail")
        self.assertIn("기대한 오류 문구가 없음", item["reasons"][0])

    def test_network_failure_is_unverified_with_reason_not_failure(self) -> None:
        installs = self.all_rejections()
        installs[("laravel/framework", "13", "8.2")] = ("missing", "Composer 의존성 해결을 마치지 못함(PHP 8.2, 종료 코드 1): 네트워크 오류")
        report = self.repo.verify(FakeEnvironment(installs))
        item = self.repo.item(report, "runtime_requirements/13")
        self.assertEqual(item["status"], "unverified")
        self.assertEqual(item["outcome"], "not-run")
        self.assertEqual(item["reasons"], ["install-13-php-8.2 Laravel 13 · PHP 8.2: Composer 의존성 해결을 마치지 못함(PHP 8.2, 종료 코드 1): 네트워크 오류"])
        self.assertFalse(vl.has_failures(report))

    def test_installed_major_version_must_match(self) -> None:
        installs = self.all_rejections()
        installs[("laravel/framework", "13", "8.3")] = ("ok", "12.9.0")
        item = self.repo.item(self.repo.verify(FakeEnvironment(installs)), "runtime_requirements/13")
        self.assertIn("install-13-php-8.3 Laravel 13 · PHP 8.3: 설치한 Laravel 버전이 다름: 12.9.0", item["reasons"])

    def test_change_passes_on_new_version_and_fails_on_previous(self) -> None:
        report = self.repo.verify(FakeEnvironment(self.all_rejections()))
        item = self.repo.item(report, "changes/laravel-13-new-name")
        self.assertEqual(item["status"], "verified")
        self.assertEqual([entry for entry in item["verified_with"] if entry["runtime"] == "laravel"],
                         [{"runtime": "laravel", "version": "12.5.0"}, {"runtime": "laravel", "version": "13.5.0"}])
        self.assertEqual(self.repo.item(report, "practices/laravel-good-habit")["status"], "verified")
        self.assertEqual(report["summary"], {"verified": 4, "unverified": 0, "failed": 0})

    def test_change_passing_on_previous_version_is_failure(self) -> None:
        self.repo.cases[0]["file"] = "always.toy"
        (self.repo.root / "verification" / "laravel" / "always.toy").write_text(json.dumps({"*": [0, "ok", ""]}), encoding="utf-8")
        self.repo.save()
        item = self.repo.item(self.repo.verify(FakeEnvironment(self.all_rejections())), "changes/laravel-13-new-name")
        self.assertEqual(item["outcome"], "fail")
        self.assertIn("new-name Laravel 12: 기대: 실패, 실제: 통과", item["reasons"])

    def test_previous_version_outside_covered_range_is_run(self) -> None:
        """다루는 버전보다 앞선 직전 버전(예: 12의 직전 11)도 설치해 실행한다."""
        self.repo.add_case("since-12", {"*": [0, "new", ""], "11": [0, "old", ""]}, targets=["practices/laravel-good-habit"],
                           expect={"result": "pass", "stdout": "new"}, since="12", previous="11", before={"result": "pass", "stdout": "old"})
        report = self.repo.verify(FakeEnvironment(self.all_rejections()))
        self.assertIn(("11", "8.3", "run"), self.repo.environment.run_calls)
        self.assertEqual(self.repo.item(report, "practices/laravel-good-habit")["status"], "verified")

    def test_examples_must_be_in_verification_files(self) -> None:
        practices = self.repo.read("data/laravel/practices.json")
        practices["practices"][0]["example"] = "other();"
        self.repo.write("data/laravel/practices.json", practices)
        changes = self.repo.read("data/laravel/changes.json")
        changes["changes"][0]["previous"]["example"] = "missing_old();"
        self.repo.write("data/laravel/changes.json", changes)
        report = self.repo.verify(FakeEnvironment(self.all_rejections()))
        for target in ("practices/laravel-good-habit", "changes/laravel-13-new-name"):
            self.assertIn("자료의 예제가 검증 파일에 없음(예제와 검증 코드가 다름)", self.repo.item(report, target)["reasons"])

    def test_style_case_runs_once_with_pint(self) -> None:
        self.repo.add_case("habit-style", {"*": [1, "", "not_operator_with_successor_space"]}, targets=["practices/laravel-good-habit"],
                           mode="style", expect={"result": "fail", "output": "not_operator_with_successor_space"})
        report = self.repo.verify(FakeEnvironment(self.all_rejections()))
        self.assertEqual(self.repo.environment.run_calls.count(("^1.0", "8.3", "style")), 1)
        self.assertIn(("laravel/pint", "^1.0", "8.3"), self.repo.environment.install_calls)
        self.assertIn({"runtime": "pint", "version": "1.0.5.0"}, self.repo.item(report, "practices/laravel-good-habit")["verified_with"])

    def test_definition_errors(self) -> None:
        self.repo.add_case("bad", {"*": [0, "", ""]}, targets=["runtime_requirements/13"], expect={"result": "pass"})
        with self.assertRaises(vl.DefinitionError):
            self.repo.verify()
        self.repo.cases.pop()
        self.repo.add_case("no-before", {"*": [0, "", ""]}, targets=["practices/laravel-good-habit"], expect={"result": "pass"}, since="13")
        with self.assertRaises(vl.DefinitionError):
            self.repo.verify()
        self.repo.cases.pop()
        self.repo.add_case("no-previous", {"*": [0, "", ""]}, targets=["practices/laravel-good-habit"], expect={"result": "pass"},
                           since="12", before={"result": "fail"})
        with self.assertRaises(vl.DefinitionError):
            self.repo.verify()

    def test_requirement_previous_override_for_minor_zero(self) -> None:
        repo = ToyRepository(Path(self.temp.name) / "zero", minimums={"12": "8.0", "13": "8.3"})
        with self.assertRaises(vl.DefinitionError):
            repo.verify()
        repo.top["requirement_previous"] = {"12": "7.4"}
        repo.save()
        repo.verify(FakeEnvironment(self.rejected("12", "7.4")))
        self.assertIn(("laravel/framework", "12", "7.4"), repo.environment.install_calls)

    def test_write_then_check_detects_hand_edit(self) -> None:
        framework, report = vl.verify(self.repo.root, FakeEnvironment(self.all_rejections()), jobs=1)
        vl.write_results(framework, report, "2026-12-06")
        requirement = self.repo.read("data/laravel/runtime-requirements.json")["runtime_requirements"][1]
        self.assertEqual(requirement["verification"]["status"], "verified")
        self.assertEqual(requirement["verification"]["checked_on"], "2026-12-06")
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)), [])

        changes = self.repo.read("data/laravel/changes.json")
        changes["changes"][0]["verification"] = {"status": "unverified"}
        self.repo.write("data/laravel/changes.json", changes)
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)),
                         ["laravel changes/laravel-13-new-name: 자료의 검증 상태가 마지막 실행 결과와 다릅니다"])

    def write_results(self) -> None:
        framework, report = vl.verify(self.repo.root, FakeEnvironment(self.all_rejections()), jobs=1)
        vl.write_results(framework, report, "2026-12-06")
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)), [])

    def test_check_detects_examples_changed_after_run(self) -> None:
        """검증된 뒤에 권장 관례의 예제나 이전 작성법의 예제만 바꾸면 실행하지 않고도 잡는다."""
        self.write_results()
        practices = self.repo.read("data/laravel/practices.json")
        practices["practices"][0]["example"] = "other();"
        self.repo.write("data/laravel/practices.json", practices)
        changes = self.repo.read("data/laravel/changes.json")
        changes["changes"][0]["previous"]["example"] = "missing_old();"
        self.repo.write("data/laravel/changes.json", changes)
        stale = "자료의 예제가 검증 파일에 없습니다(마지막 실행 뒤에 예제나 검증 파일이 바뀜)"
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)),
                         [f"laravel changes/laravel-13-new-name: {stale}", f"laravel practices/laravel-good-habit: {stale}"])
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(vl.main(["--root", str(self.repo.root), "--check"]), 1)
        self.assertIn("--write", output.getvalue())

    def test_check_detects_minimum_or_cases_changed_after_run(self) -> None:
        stale = "검증 사례나 실행할 버전이 마지막 실행과 다릅니다(사례 정의나 다루는 버전이 바뀜)"
        self.write_results()
        requirements = self.repo.read("data/laravel/runtime-requirements.json")
        requirements["runtime_requirements"][1]["minimum"] = "8.4"
        self.repo.write("data/laravel/runtime-requirements.json", requirements)
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)), [f"laravel runtime_requirements/13: {stale}"])

        requirements["runtime_requirements"][1]["minimum"] = "8.3"
        self.repo.write("data/laravel/runtime-requirements.json", requirements)
        self.repo.add_case("habit-extra", {"*": [0, "ok", ""]}, targets=["practices/laravel-good-habit"], expect={"result": "pass"})
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)), [f"laravel practices/laravel-good-habit: {stale}"])

        self.repo.cases.pop()
        self.repo.top["php"] = "8.4"
        self.repo.save()
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)),
                         ["laravel: 사례를 실행할 PHP 버전(8.4)이 마지막 실행(8.3)과 다릅니다"])

    def test_check_requires_reason_for_unverified(self) -> None:
        installs = self.all_rejections()
        installs[("laravel/framework", "13", "8.2")] = ("missing", "네트워크 오류")
        framework, report = vl.verify(self.repo.root, FakeEnvironment(installs), jobs=1)
        vl.write_results(framework, report, "2026-12-06")
        self.assertEqual(vl.check_consistency(vl.load_framework(self.repo.root)), [])
        results = self.repo.read(vl.RESULTS_FILE)
        for item in results["items"]:
            item.pop("reasons", None)
        self.repo.write(vl.RESULTS_FILE, results)
        self.assertIn("laravel runtime_requirements/13: 미검증인데 이유가 없습니다", vl.check_consistency(vl.load_framework(self.repo.root)))


class ComposerEnvironmentTest(unittest.TestCase):
    """Composer 종료 코드로 설치 거부(실패)와 환경 문제(미실행)를 나누는지 본다. 실제 명령은 실행하지 않는다."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.phar = root / "composer.phar"
        self.phar.write_text("#!/usr/bin/env php\n<?php\n", encoding="utf-8")
        self.environment = vl.ComposerEnvironment(root / "work")
        self.environment.composer = str(self.phar)
        self.environment.composer_phar = self.phar
        self.environment._cache_dir = ""
        runtime = ve.Runtime("php", "8.2", ["/fake/php"] + ve.PhpExecutor.flags, "8.2.30")
        self.environment.php._cache[("run", "8.2")] = runtime

    def install_with(self, *results: subprocess.CompletedProcess) -> vl.Installation:
        with mock.patch.object(vl.base, "_run", side_effect=list(results)) as run:
            installation = self.environment.install("laravel/framework", "13", "8.2")
        self.calls = [call.args[0] for call in run.call_args_list]
        return installation

    def test_resolution_rejected_is_install_failure(self) -> None:
        installation = self.install_with(subprocess.CompletedProcess([], 2, "", REJECTED))
        self.assertIsNone(installation.project)
        self.assertEqual(installation.outcome.exit_code, 2)
        self.assertIn("require php ^8.3", installation.outcome.diagnostics)
        self.assertEqual(self.calls[0][:3], ["/fake/php", "-n", str(self.phar)])
        self.assertIn("--no-install", self.calls[0])
        manifest = json.loads((Path(self.temp.name) / "work" / "laravel-framework-13-php-8.2" / "app" / "composer.json").read_text())
        self.assertEqual(manifest["require"], {"laravel/framework": "^13.0"})

    def test_other_composer_error_is_missing(self) -> None:
        installation = self.install_with(subprocess.CompletedProcess([], 1, "", "curl error 6 while downloading"))
        self.assertIsNone(installation.outcome.exit_code)
        self.assertIn("Composer 의존성 해결을 마치지 못함(PHP 8.2, 종료 코드 1)", installation.outcome.missing_reason)

    def test_successful_install_reads_installed_version(self) -> None:
        def fake_run(command, cwd=None, timeout=None, env=None):
            if "install" in command:
                installed = Path(cwd) / "vendor" / "composer"
                installed.mkdir(parents=True)
                (installed / "installed.json").write_text(json.dumps({"packages": [{"name": "laravel/framework", "version": "v13.45.0"}]}))
            return subprocess.CompletedProcess(command, 0, "", "")

        with mock.patch.object(vl.base, "_run", side_effect=fake_run):
            installation = self.environment.install("laravel/framework", "13", "8.2")
        self.assertIsNotNone(installation.project)
        self.assertEqual(installation.runtimes, [("php", "8.2.30"), ("laravel", "13.45.0")])

    def test_composer_wrapper_without_phar_is_missing(self) -> None:
        self.environment.composer_phar = None
        installation = self.environment.install("laravel/framework", "13", "8.2")
        self.assertIsNone(installation.outcome.exit_code)
        self.assertIn("phar", installation.outcome.missing_reason)


class RepositoryVerificationTest(unittest.TestCase):
    def test_repository_case_definitions_cover_every_target(self) -> None:
        framework = vl.load_framework(REPO_ROOT)
        plan = vl.load_plan(REPO_ROOT, framework)
        covered = {target for case in plan.cases for target in case.targets}
        for target in framework.targets():
            with self.subTest(target=target):
                self.assertIn(target, covered)

    def test_repository_data_matches_last_run(self) -> None:
        """Laravel 자료의 검증 상태가 verification/laravel/results.json의 마지막 실행 결과와 같다(REQ-010)."""
        self.assertEqual(vl.check_consistency(vl.load_framework(REPO_ROOT)), [])
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(vl.main(["--root", str(REPO_ROOT), "--check"]), 0)

    def test_laravel_13_php_minimum_fact_is_settled(self) -> None:
        """'Laravel 13의 PHP 최소 버전'이 검증됨이거나 이유가 있는 미검증으로 정리돼 있다(REQ-010)."""
        results = json.loads((REPO_ROOT / vl.RESULTS_FILE).read_text(encoding="utf-8"))
        fact = next(fact for fact in results["facts"] if fact["id"] == "laravel-13-php-minimum")
        self.assertTrue(fact["status"] == "verified" or fact.get("reasons"))


if __name__ == "__main__":
    unittest.main()
