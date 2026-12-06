#!/usr/bin/env python3
"""Laravel 자료의 실행 검증.

Laravel을 PHP 버전별로 실제로 설치하고, verification/laravel/cases.json에 적은 사례를
Laravel 버전별로 실행해 버전별 변경·권장 관례·필요한 PHP 버전의 검증 상태를 정한다.

사용법:
    python3 tools/verify_laravel.py            # 실행하고 결과만 보고한다
    python3 tools/verify_laravel.py --write    # 실행 결과를 자료와 verification/laravel/results.json에 기록한다
    python3 tools/verify_laravel.py --check    # 실행하지 않고 자료가 마지막 결과와 같은지, 그 뒤에 예제·사례가 바뀌지 않았는지 확인한다

종료 코드: 0 = 실패 없음(실행기·네트워크가 없어 미실행인 항목은 실패가 아님), 1 = 기대와 다른 결과나 불일치, 2 = 사례 정의 오류.
표준 라이브러리만 쓴다. PHP 실행기는 언어 검증(tools/verify_examples.py)과 같은 순서로 찾고,
Composer는 환경 변수 LIBRARY_COMPOSER나 PATH에서 찾는다.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verify_examples as base  # noqa: E402

FRAMEWORK = "laravel"
CASES_FILE = "verification/laravel/cases.json"
RESULTS_FILE = "verification/laravel/results.json"
INSTALL_PROBE = "install-probe.php"

# 검증 상태를 다는 프레임워크 자료 종류
TARGET_KINDS = ("changes", "practices", "runtime_requirements")
CASE_MODES = ("run", "style", "application")
CASE_FIELDS = {"id", "file", "targets", "facts", "mode", "expect", "since", "previous", "before", "releases", "note"}
FACT_FIELDS = {"id", "statement", "targets", "origin"}
TOP_FIELDS = {"php", "requirement_previous", "facts", "cases", "note"}

# PHP 버전 조건 때문에 Composer가 설치를 거부했을 때의 문구
PHP_REJECTED = r"requires? php [^ ]+ -> your php version \([0-9.]+\) does not satisfy that requirement"
# Composer의 종료 코드 2는 의존성 해결 실패(설치 불가)다. 그 밖의 실패는 네트워크 등 환경 문제로 보고 미실행으로 남긴다.
COMPOSER_RESOLUTION_FAILED = 2

INSTALL_TIMEOUT_SECONDS = 900
# 설치한 패키지를 verified_with에 적을 때의 실행기 식별자
PACKAGE_RUNTIMES = {"laravel/framework": "laravel", "laravel/pint": "pint", "laravel/laravel": "laravel-skeleton"}
# php.ini와 추가 ini를 읽지 않는다(-n). PC마다 다른 확장 설정의 경고가 결과를 흔들지 않게 하려는 것으로, 언어 검증과 같다.
PHP_FLAGS = ["-n", "-d", "error_reporting=-1", "-d", "display_errors=stderr", "-d", "zend.assertions=1", "-d", "assert.exception=1"]


DefinitionError = base.DefinitionError
Outcome = base.Outcome


# ---------------------------------------------------------------------------
# 자료와 사례 읽기
# ---------------------------------------------------------------------------


@dataclass
class Framework:
    root: Path
    id: str
    runtime: str
    versions: List[str]
    paths: Dict[str, Path]
    data: Dict[str, List[Dict[str, Any]]]

    def targets(self) -> Dict[str, Dict[str, Any]]:
        """검증 상태를 다는 자료: '<종류>/<식별자>' → 자료 항목."""
        found: Dict[str, Dict[str, Any]] = {}
        for kind in TARGET_KINDS:
            for entry in self.data[kind]:
                key = entry["version"] if kind == "runtime_requirements" else entry["id"]
                found[f"{kind}/{key}"] = entry
        return found


def load_framework(root: Path, framework_id: str = FRAMEWORK) -> Framework:
    entry = base.load_json(root / base.ENTRY_FILE)
    categories = base.load_json(root / entry["categories"])["categories"]
    item = None
    for category in categories:
        if category["id"] == "framework":
            item = next((candidate for candidate in category["items"] if candidate["id"] == framework_id), None)
    if item is None:
        raise DefinitionError(f"프레임워크 항목이 없습니다: {framework_id}")
    files = entry["items"][framework_id]
    paths = {kind: root / files[kind] for kind in TARGET_KINDS}
    data = {kind: base.load_json(paths[kind])[kind] for kind in TARGET_KINDS}
    return Framework(root=root, id=framework_id, runtime=item["runtime"], versions=list(item["versions"]), paths=paths, data=data)


@dataclass
class Case:
    id: str
    file: Path
    targets: List[str]
    facts: List[str]
    mode: str  # run·application(Laravel 실행) | style(Pint) | install(자료의 PHP 요건)
    expect: Dict[str, Any]
    since: Optional[str] = None
    previous: Optional[str] = None
    before: Optional[Dict[str, Any]] = None
    laravel: Optional[str] = None  # install 사례: 설치할 Laravel 버전
    php: Optional[str] = None  # install 사례: 설치에 쓸 PHP 버전
    releases: Dict[str, str] = field(default_factory=dict)


@dataclass
class Plan:
    php: str  # run·style 사례를 실행할 PHP 버전
    facts: List[Dict[str, Any]]
    cases: List[Case]


def previous_php(minimum: str, overrides: Dict[str, str], version: str) -> Optional[str]:
    """필요한 PHP 버전의 바로 앞 부 버전. 8.0처럼 부 버전이 0이면 requirement_previous에 적는다."""
    if version in overrides:
        return overrides[version]
    return base.previous_version(minimum, [])


def install_cases(framework: Framework, overrides: Dict[str, str], probe: Path) -> List[Case]:
    """필요한 PHP 버전마다 두 사례를 만든다: 그 버전에서는 설치·실행 통과, 바로 앞 버전에서는 설치 거부."""
    cases: List[Case] = []
    for requirement in framework.data["runtime_requirements"]:
        version, minimum = requirement["version"], requirement["minimum"]
        target = f"runtime_requirements/{version}"
        below = previous_php(minimum, overrides, version)
        if below is None:
            raise DefinitionError(f"{CASES_FILE}: {minimum}의 바로 앞 PHP 버전을 계산할 수 없어 requirement_previous.{version}가 필요합니다")
        cases.append(Case(id=f"install-{version}-php-{minimum}", file=probe, targets=[target], facts=[], mode="install",
                          expect={"result": "pass"}, laravel=version, php=minimum))
        cases.append(Case(id=f"install-{version}-php-{below}", file=probe, targets=[target], facts=[], mode="install",
                          expect={"result": "fail", "output": PHP_REJECTED}, laravel=version, php=below))
    return cases


def load_plan(root: Path, framework: Framework) -> Plan:
    path = root / CASES_FILE
    if not path.exists():
        raise DefinitionError(f"{CASES_FILE}이 없습니다")
    raw = base.load_json(path)
    unknown = set(raw) - TOP_FIELDS
    if unknown:
        raise DefinitionError(f"{CASES_FILE}: 모르는 필드 {sorted(unknown)}")
    php = raw.get("php")
    if not isinstance(php, str) or not re.fullmatch(r"\d+\.\d+", php):
        raise DefinitionError(f"{CASES_FILE}#/php: 사례를 실행할 PHP 부 버전(예: \"8.3\")이 필요합니다")
    targets = framework.targets()
    probe = path.parent / INSTALL_PROBE
    if not probe.is_file():
        raise DefinitionError(f"{CASES_FILE}: 설치 확인 파일이 없습니다: {INSTALL_PROBE}")

    facts = []
    for index, fact in enumerate(raw.get("facts", [])):
        where = f"{CASES_FILE}#/facts/{index}"
        if set(fact) - FACT_FIELDS or not fact.get("id") or not fact.get("statement") or not fact.get("targets"):
            raise DefinitionError(f"{where}: id·statement·targets가 필요하고 {sorted(FACT_FIELDS)} 밖의 필드는 쓰지 않습니다")
        for target in fact["targets"]:
            if target not in targets:
                raise DefinitionError(f"{where}: 자료에 없는 대상입니다: {target}")
        facts.append(fact)
    fact_ids = {fact["id"] for fact in facts}

    cases = install_cases(framework, dict(raw.get("requirement_previous", {})), probe)
    seen = {case.id for case in cases}
    for index, entry in enumerate(raw.get("cases", [])):
        where = f"{CASES_FILE}#/cases/{index}"
        unknown = set(entry) - CASE_FIELDS
        if unknown:
            raise DefinitionError(f"{where}: 모르는 필드 {sorted(unknown)}")
        case_id = entry.get("id")
        if not case_id or case_id in seen:
            raise DefinitionError(f"{where}: id가 없거나 겹칩니다: {case_id!r}")
        seen.add(case_id)
        file = path.parent / entry.get("file", "")
        if not entry.get("file") or not file.is_file():
            raise DefinitionError(f"{where}: 검증 파일이 없습니다: {entry.get('file')!r}")
        if not entry.get("targets"):
            raise DefinitionError(f"{where}: targets가 하나 이상 있어야 합니다")
        for target in entry["targets"]:
            if target not in targets:
                raise DefinitionError(f"{where}: 자료에 없는 대상입니다: {target}")
            if target.startswith("runtime_requirements/"):
                raise DefinitionError(f"{where}: 필요한 PHP 버전은 자료에서 만든 설치 사례로만 검증합니다: {target}")
        for fact in entry.get("facts", []):
            if fact not in fact_ids:
                raise DefinitionError(f"{where}: facts에 없는 사실입니다: {fact}")
        mode = entry.get("mode", "run")
        if mode not in CASE_MODES:
            raise DefinitionError(f"{where}: mode는 {', '.join(CASE_MODES)} 중 하나여야 합니다")
        since, before = entry.get("since"), entry.get("before")
        if since is not None:
            if mode == "style":
                raise DefinitionError(f"{where}: style 사례에는 since를 쓰지 않습니다")
            if before is None:
                raise DefinitionError(f"{where}: since가 있으면 직전 버전의 기대 결과(before)가 필요합니다")
            if entry.get("previous") is None and base.previous_version(since, framework.versions) in (None, since):
                raise DefinitionError(f"{where}: {since}의 직전 버전을 계산할 수 없어 previous가 필요합니다")
            base._check_expect(where + "/before", before)
        elif before is not None:
            raise DefinitionError(f"{where}: before는 since와 함께만 씁니다")
        case = Case(
            id=case_id, file=file, targets=list(entry["targets"]), facts=list(entry.get("facts", [])), mode=mode,
            expect=base._check_expect(where + "/expect", entry.get("expect")), since=since,
            previous=entry.get("previous"), before=before,
        )
        releases = entry.get("releases", {})
        if not isinstance(releases, dict) or ("releases" in entry and mode != "run"):
            raise DefinitionError(f"{where}: releases는 run 사례에 설치할 프레임워크 버전을 적는 객체입니다")
        if releases:
            planned_versions = {run.version for run in plan_runs(case, framework.versions)}
            for major, release in releases.items():
                if (major not in planned_versions or not isinstance(release, str)
                        or not re.fullmatch(rf"{re.escape(major)}\.[0-9]+\.[0-9]+", release)):
                    raise DefinitionError(f"{where}: releases에는 실행할 주 버전과 같은 정식 릴리스를 적습니다: {major}")
            case.releases = releases
        cases.append(case)
    return Plan(php=php, facts=facts, cases=cases)


def previous_framework_version(case: Case, covered: Sequence[str]) -> Optional[str]:
    """도입 버전의 직전 Laravel 버전. 다루는 목록의 앞 항목이 있으면 그것, 아니면 사례의 previous."""
    if case.previous:
        return case.previous
    if case.since in covered:
        index = list(covered).index(case.since)
        if index > 0:
            return covered[index - 1]
    return None


# ---------------------------------------------------------------------------
# 설치와 실행
# ---------------------------------------------------------------------------


@dataclass
class Installation:
    """한 Laravel 버전·PHP 버전의 설치 결과. outcome이 실패면 project는 None이다."""

    outcome: Outcome
    project: Optional[Path] = None
    runtimes: List[Tuple[str, str]] = field(default_factory=list)


class Environment:
    """Laravel 설치와 사례 실행. 테스트에서는 가짜 환경으로 바꾼다."""

    def install(self, package: str, version: str, php: str) -> Installation:  # pragma: no cover - 하위 클래스가 구현
        raise NotImplementedError

    def run(self, installation: Installation, php: str, source: Path, mode: str) -> Outcome:  # pragma: no cover
        raise NotImplementedError


def _composer_phar(command: Optional[str]) -> Optional[Path]:
    """Composer 실행 파일이 PHP 스크립트(phar)면 그 경로. 다른 PHP로 Composer를 돌릴 때 쓴다."""
    if not command:
        return None
    path = Path(command).resolve()
    try:
        with path.open("rb") as handle:
            head = handle.read(64)
    except OSError:
        return None
    if path.suffix == ".phar" or (head.startswith(b"#!") and b"php" in head.split(b"\n", 1)[0]):
        return path
    return None


class ComposerEnvironment(Environment):
    """Composer로 실제 설치하는 환경.

    1. 의존성 해결: 확인할 PHP 버전으로 Composer를 실행한다(`update --no-install`). PHP 버전이 맞지 않으면 여기서 거부된다.
    2. 파일 받기: 만든 잠금 파일대로 이 PC의 Composer가 파일을 받는다(`install`). 압축 해제 도구가 없는 docker 이미지도 쓰기 위해서다.
    3. 실행: 확인할 PHP 버전으로 Laravel을 불러와 사례를 실행한다.
    """

    def __init__(self, workdir: Path, offline: bool = False) -> None:
        self.workdir = workdir
        self.offline = offline
        self.php = base.PhpExecutor(offline=offline)
        self._installations: Dict[Tuple[str, str, str], Installation] = {}
        self._locks: Dict[Tuple[str, str, str], threading.Lock] = {}
        self._guard = threading.Lock()
        # Composer 캐시를 여러 프로세스가 동시에 쓰지 않도록 설치는 한 번에 하나씩 한다.
        self._install_lock = threading.Lock()
        self.composer = base.env_override("LIBRARY_COMPOSER", None) or shutil.which("composer")
        self.composer_phar = _composer_phar(self.composer)
        self._cache_dir: Optional[str] = None

    # Composer -------------------------------------------------------------

    def composer_env(self) -> Dict[str, str]:
        env = {"COMPOSER_NO_INTERACTION": "1", "COMPOSER_NO_AUDIT": "1"}
        if self.offline:
            env["COMPOSER_DISABLE_NETWORK"] = "1"
        return env

    def cache_dir(self) -> Optional[str]:
        if self._cache_dir is None and self.composer:
            self._cache_dir = os.environ.get("COMPOSER_CACHE_DIR") or base._try_output([self.composer, "config", "--global", "cache-dir"], timeout=60) or ""
        return self._cache_dir or None

    def resolve_command(self, runtime: base.Runtime, project: Path) -> List[str]:
        args = ["update", "--no-install", "--no-scripts", "--no-plugins", "--no-progress", "--no-interaction"]
        if runtime.command[0] == "docker-image":
            phar_dir = project.parent / "composer-phar"
            phar_dir.mkdir(exist_ok=True)
            shutil.copyfile(self.composer_phar, phar_dir / "composer.phar")
            command = ["docker", "run", "--rm", "-v", f"{project}:/app", "-v", f"{phar_dir}:/opt/composer:ro", "-w", "/app", "-e", "HOME=/tmp"]
            if hasattr(os, "getuid"):
                command += ["--user", f"{os.getuid()}:{os.getgid()}"]
            cache = self.cache_dir()
            if cache and Path(cache).is_dir():
                command += ["-v", f"{cache}:/composer-cache", "-e", "COMPOSER_CACHE_DIR=/composer-cache"]
            for key, value in self.composer_env().items():
                command += ["-e", f"{key}={value}"]
            return command + [runtime.command[1], "php", "-n", "/opt/composer/composer.phar"] + args
        return [runtime.command[0], "-n", str(self.composer_phar)] + args

    def install(self, package: str, version: str, php: str) -> Installation:
        key = (package, version, php)
        with self._guard:
            lock = self._locks.setdefault(key, threading.Lock())
        with lock:
            if key not in self._installations:
                with self._install_lock:
                    self._installations[key] = self._install(package, version, php)
            return self._installations[key]

    def _install(self, package: str, version: str, php: str) -> Installation:
        runtime = self.php.runtime("run", php)
        if not runtime.available:
            return Installation(base.Executor.missing(runtime))
        if not self.composer:
            return Installation(Outcome(exit_code=None, missing_reason="Composer 없음(LIBRARY_COMPOSER나 PATH에서 찾지 못함)"))
        if not self.composer_phar:
            return Installation(Outcome(exit_code=None, missing_reason="Composer가 PHP 스크립트(phar)가 아니어서 다른 PHP 버전으로 실행할 수 없음(LIBRARY_COMPOSER에 composer.phar 경로를 지정)"))
        runtimes = [("php", runtime.full_version)]
        folder = re.sub(r"[^A-Za-z0-9.-]", "", f"{package.replace('/', '-')}-{version}-php-{php}")
        project = self.workdir / folder / "app"
        project.mkdir(parents=True)
        constraint = f"^{version}.0" if version.isdecimal() else version
        # 보안 공지로 막힌 과거 릴리스도 설치 판정과 이전 동작 비교에 쓰므로 막지 않는다(검증용 임시 설치에만 적용).
        manifest = {"require": {package: constraint}, "config": {"audit": {"block-insecure": False}}}
        base.write_json(project / "composer.json", manifest)

        try:
            resolved = base._run(self.resolve_command(runtime, project), cwd=project, timeout=INSTALL_TIMEOUT_SECONDS, env=self.composer_env())
        except subprocess.TimeoutExpired:
            return Installation(Outcome(exit_code=None, missing_reason=f"Composer 의존성 해결 시간 초과(PHP {php})"), runtimes=runtimes)
        if resolved.returncode == COMPOSER_RESOLUTION_FAILED:
            return Installation(Outcome(exit_code=resolved.returncode, stdout=resolved.stdout, diagnostics=resolved.stderr, runtimes=runtimes))
        if resolved.returncode != 0:
            tail = " ".join((resolved.stderr or resolved.stdout).strip().splitlines()[-2:])
            return Installation(Outcome(exit_code=None, missing_reason=f"Composer 의존성 해결을 마치지 못함(PHP {php}, 종료 코드 {resolved.returncode}): {tail}"), runtimes=runtimes)

        try:
            installed = base._run([self.composer, "install", "--no-scripts", "--no-plugins", "--no-progress", "--no-interaction", "--ignore-platform-reqs"],
                                  cwd=project, timeout=INSTALL_TIMEOUT_SECONDS, env=self.composer_env())
        except subprocess.TimeoutExpired:
            return Installation(Outcome(exit_code=None, missing_reason="Composer 파일 받기 시간 초과"), runtimes=runtimes)
        if installed.returncode != 0:
            tail = " ".join((installed.stderr or installed.stdout).strip().splitlines()[-2:])
            return Installation(Outcome(exit_code=None, missing_reason=f"Composer 파일 받기 실패(종료 코드 {installed.returncode}): {tail}"), runtimes=runtimes)

        full = installed_version(project, package)
        if full:
            runtimes.append((PACKAGE_RUNTIMES.get(package, package.split("/")[-1]), full))
        if package == "laravel/laravel":
            framework = installed_version(project, "laravel/framework")
            if framework:
                runtimes.append(("laravel", framework))
        return Installation(Outcome(exit_code=0, runtimes=runtimes), project=project, runtimes=runtimes)

    # 실행 -----------------------------------------------------------------

    def run(self, installation: Installation, php: str, source: Path, mode: str) -> Outcome:
        runtime = self.php.runtime("run", php)
        if not runtime.available:
            return base.Executor.missing(runtime)
        project = installation.project
        assert project is not None
        if mode == "style":
            inner = ["php", "-n", "{project}/vendor/bin/pint", "--test", "--no-interaction", "--no-ansi", "-v", source.name]
        else:
            inner = ["php"] + PHP_FLAGS + ["-d", "auto_prepend_file={project}/vendor/autoload.php", source.name]
        if runtime.command[0] == "docker-image":
            command = ["docker", "run", "--rm", "-v", f"{project}:/project:ro", "-v", f"{source.parent}:/work:ro", "-w", "/work", runtime.command[1]]
            command += [part.replace("{project}", "/project") for part in inner]
        else:
            command = [runtime.command[0]] + [part.replace("{project}", str(project)) for part in inner[1:]]
        result = base._run(command, cwd=source.parent)
        return base.Executor.completed(result, list(installation.runtimes), merge_stdout_into_diagnostics=(mode == "style"))


def installed_version(project: Path, package: str) -> Optional[str]:
    """설치한 패키지의 실제 버전(예: 13.45.0)을 vendor/composer/installed.json에서 읽는다."""
    path = project / "vendor" / "composer" / "installed.json"
    if not path.exists():
        return None
    data = base.load_json(path)
    packages = data.get("packages", data) if isinstance(data, dict) else data
    for entry in packages:
        if entry.get("name") == package:
            return str(entry.get("version", "")).lstrip("v") or None
    return None


# ---------------------------------------------------------------------------
# 실행 계획과 판정
# ---------------------------------------------------------------------------


@dataclass
class Run:
    case: Case
    version: Optional[str]  # Laravel 버전. style 사례는 None
    expect: Dict[str, Any]
    outcome: Optional[Outcome] = None
    verdict: str = ""  # match | mismatch | missing
    detail: str = ""

    @property
    def label(self) -> str:
        if self.case.mode == "install":
            return f"Laravel {self.case.laravel} · PHP {self.case.php}"
        if self.case.mode == "application":
            return f"Laravel {self.version} 앱 스켈레톤"
        release = self.case.releases.get(self.version or "", self.version)
        return f"Laravel {release}" if release else "도구"


def plan_runs(case: Case, covered: Sequence[str]) -> List[Run]:
    if case.mode == "install":
        return [Run(case, case.laravel, case.expect)]
    if case.mode == "style":
        return [Run(case, None, case.expect)]
    runs: List[Run] = []
    for version in covered:
        if case.since is not None and base.version_key(version) < base.version_key(case.since):
            runs.append(Run(case, version, case.before or {}))
        else:
            runs.append(Run(case, version, case.expect))
    if case.since is not None:
        if case.since not in covered:
            runs.insert(0, Run(case, case.since, case.expect))
        previous = previous_framework_version(case, covered)
        if previous is not None and previous not in covered:
            runs.insert(0, Run(case, previous, case.before or {}))
    return runs


def judge(run: Run, outcome: Outcome) -> Tuple[str, str]:
    verdict, detail = base.judge(run, outcome, base.PhpExecutor.warning_pattern)  # type: ignore[arg-type]
    if verdict != "match" or run.case.mode != "install" or run.expect["result"] != "pass":
        return verdict, detail
    # 설치 통과는 설치한 Laravel이 그 주 버전인지까지 본다.
    first = base.normalize_output(outcome.stdout).split("\n", 1)[0]
    if not first.startswith(f"{run.case.laravel}."):
        return "mismatch", f"설치한 Laravel 버전이 다름: {first or '출력 없음'}"
    return "match", ""


def execute_runs(runs: List[Run], environment: Environment, php: str, jobs: int) -> None:
    def work(run: Run) -> None:
        case = run.case
        if case.mode == "install":
            installation = environment.install("laravel/framework", case.laravel or "", case.php or "")
            run_php = case.php or ""
        elif case.mode == "style":
            installation = environment.install("laravel/pint", "^1.0", php)
            run_php = php
        else:
            package = "laravel/laravel" if case.mode == "application" else "laravel/framework"
            version = run.version or ""
            installation = environment.install(package, case.releases.get(version, version), php)
            run_php = php
        if installation.project is None:
            run.outcome = installation.outcome
        else:
            with tempfile.TemporaryDirectory(prefix="library-laravel-") as temp:
                source = Path(temp) / ("example" + case.file.suffix)
                shutil.copyfile(case.file, source)
                try:
                    run.outcome = environment.run(installation, run_php, source, case.mode)
                except subprocess.TimeoutExpired:
                    run.outcome = Outcome(exit_code=124, diagnostics="시간 초과", runtimes=list(installation.runtimes))
        run.verdict, run.detail = judge(run, run.outcome)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        list(pool.map(work, runs))


def _example_texts(kind: str, entry: Dict[str, Any]) -> List[str]:
    """검증 파일에 그대로 들어 있어야 하는 자료의 예제."""
    if kind == "practices":
        return [entry.get("example", "")]
    if kind == "changes":
        return [(entry.get("previous") or {}).get("example", "")]
    return []


def summarize(framework: Framework, plan: Plan, runs: List[Run]) -> Dict[str, Any]:
    by_case: Dict[str, List[Run]] = {}
    for run in runs:
        by_case.setdefault(run.case.id, []).append(run)

    def case_report(case: Case) -> Dict[str, Any]:
        report_item: Dict[str, Any] = {"id": case.id, "matched": [], "mismatched": [], "missing": []}
        for run in by_case.get(case.id, []):
            if run.verdict == "match":
                report_item["matched"].append(base.run_record(run))
            else:
                report_item["mismatched" if run.verdict == "mismatch" else "missing"].append({"version": run.label, "detail": run.detail})
        return {key: value for key, value in report_item.items() if value or key == "matched"}

    def case_problems(case: Case) -> Tuple[List[str], List[str]]:
        failures, missing = [], []
        for run in by_case.get(case.id, []):
            text = f"{case.id} {run.label}: {run.detail}"
            if run.verdict == "mismatch":
                failures.append(text)
            elif run.verdict == "missing":
                missing.append(text)
        return failures, missing

    items = []
    counts = {"verified": 0, "unverified": 0, "failed": 0}
    statuses: Dict[str, str] = {}
    for key, entry in framework.targets().items():
        kind = key.split("/", 1)[0]
        related = [case for case in plan.cases if key in case.targets]
        reasons: List[str] = []
        failures: List[str] = []
        runtimes: Dict[Tuple[str, str], None] = {}
        if not related:
            reasons.append("검증 사례 없음")
        for case in related:
            case_failures, case_missing = case_problems(case)
            failures += case_failures
            reasons += case_missing
            for run in by_case.get(case.id, []):
                if run.outcome is not None:
                    for runtime in run.outcome.runtimes:
                        runtimes[runtime] = None
        for text in _example_texts(kind, entry):
            if text and related and not base.example_in_files(text, related):
                failures.append("자료의 예제가 검증 파일에 없음(예제와 검증 코드가 다름)")
        if failures:
            status = "unverified"
            counts["failed"] += 1
        elif reasons:
            status = "unverified"
        else:
            status = "verified"
        counts[status] += 1
        statuses[key] = status
        outcome = "fail" if failures else ("no-case" if not related else ("not-run" if reasons else "pass"))
        item: Dict[str, Any] = {"target": key, "status": status, "outcome": outcome}
        if status == "verified":
            item["verified_with"] = [
                {"runtime": runtime_id, "version": version}
                for runtime_id, version in sorted(runtimes, key=lambda pair: (pair[0], base.version_key(pair[1])))
            ]
        else:
            item["reasons"] = failures + reasons
        item["cases"] = [case_report(case) for case in related]
        items.append(item)

    facts = []
    for fact in plan.facts:
        related = [case for case in plan.cases if fact["id"] in case.facts]
        failures, missing = [], []
        for target in fact["targets"]:
            if statuses.get(target) != "verified":
                missing.append(f"{target}이(가) 검증되지 않음")
        for case in related:
            case_failures, case_missing = case_problems(case)
            failures += case_failures
            missing += case_missing
        status = "verified" if not failures and not missing else "unverified"
        result = {"id": fact["id"], "statement": fact["statement"], "status": status, "targets": list(fact["targets"])}
        if status != "verified":
            result["reasons"] = failures + missing
        facts.append(result)
    return {"framework": framework.id, "php": plan.php, "summary": counts, "items": items, "facts": facts}


# ---------------------------------------------------------------------------
# 기록과 확인
# ---------------------------------------------------------------------------


def target_key(kind: str, entry: Dict[str, Any]) -> str:
    return f"{kind}/{entry['version'] if kind == 'runtime_requirements' else entry['id']}"


def write_results(framework: Framework, report: Dict[str, Any], checked_on: str) -> None:
    lookup = {item["target"]: item for item in report["items"]}
    for kind in TARGET_KINDS:
        document = base.load_json(framework.paths[kind])
        for entry in document[kind]:
            entry["verification"] = base.verification_object(lookup[target_key(kind, entry)], checked_on)
        base.write_json(framework.paths[kind], document)
    results = {"note": "tools/verify_laravel.py --write가 만든 마지막 실행 결과입니다. 손으로 고치지 않습니다.", "checked_on": checked_on}
    results.update(report)
    base.write_json(framework.root / RESULTS_FILE, results)


def check_consistency(framework: Framework) -> List[str]:
    """자료의 검증 상태가 마지막 실행 결과(results.json)와 같은지, 그 뒤에 예제나 사례가 바뀌지 않았는지 본다."""
    path = framework.root / RESULTS_FILE
    if not path.exists():
        return [f"{RESULTS_FILE}이 없습니다. --write로 한 번 실행하세요"]
    results = base.load_json(path)
    plan = load_plan(framework.root, framework)
    problems: List[str] = []
    if results.get("php") != plan.php:
        problems.append(f"{framework.id}: 사례를 실행할 PHP 버전({plan.php})이 마지막 실행({results.get('php')})과 다릅니다")
    lookup = {item["target"]: item for item in results.get("items", [])}
    targets = framework.targets()
    for key, entry in targets.items():
        item = lookup.get(key)
        if item is None:
            problems.append(f"{framework.id} {key}: 실행 결과에 없는 자료입니다")
            continue
        if entry.get("verification") != base.verification_object(item, results.get("checked_on")):
            problems.append(f"{framework.id} {key}: 자료의 검증 상태가 마지막 실행 결과와 다릅니다")
        if item["status"] != "verified" and not item.get("reasons"):
            problems.append(f"{framework.id} {key}: 미검증인데 이유가 없습니다")
        if item["status"] == "verified":
            related = [case for case in plan.cases if key in case.targets]
            planned = {case.id: [base.run_record(run) for run in plan_runs(case, framework.versions)] for case in related}
            for reason in base.stale_reasons(_example_texts(key.split("/", 1)[0], entry), related, planned, item):
                problems.append(f"{framework.id} {key}: {reason}")
    for key in lookup:
        if key not in targets:
            problems.append(f"{framework.id} {key}: 자료에 없는 실행 결과입니다")
    for fact in results.get("facts", []):
        if fact["status"] != "verified" and not fact.get("reasons"):
            problems.append(f"{framework.id} 사실 {fact['id']}: 미검증인데 이유가 없습니다")
    return problems


# ---------------------------------------------------------------------------
# 출력
# ---------------------------------------------------------------------------


def print_report(report: Dict[str, Any], stream=sys.stdout) -> None:
    counts = report["summary"]
    print(f"[{report['framework']}] 검증됨 {counts['verified']} · 미검증 {counts['unverified']} (그중 실패 {counts['failed']}) · 사례 실행 PHP {report['php']}", file=stream)
    for item in report["items"]:
        runs = sum(len(case["matched"]) + len(case.get("mismatched", [])) + len(case.get("missing", [])) for case in item["cases"])
        if item["status"] == "verified":
            print(f"  통과   {item['target']} (사례 {len(item['cases'])}개, 실행 {runs}회)", file=stream)
            if item["target"].startswith("runtime_requirements/"):
                for case in item["cases"]:
                    for matched in case["matched"]:
                        label, result = matched.rsplit(":", 1)
                        print(f"         - {label}: {'설치·실행 통과' if result == 'pass' else '설치 거부(기대대로)'}", file=stream)
            continue
        label = {"fail": "실패  ", "not-run": "미실행", "no-case": "미검증"}[item["outcome"]]
        print(f"  {label} {item['target']}", file=stream)
        for reason in item["reasons"][:5]:
            print(f"         - {reason}", file=stream)
        if len(item["reasons"]) > 5:
            print(f"         - 외 {len(item['reasons']) - 5}건", file=stream)
    if report["facts"]:
        print("[미확인 사실]", file=stream)
        for fact in report["facts"]:
            mark = "검증됨" if fact["status"] == "verified" else "미검증"
            print(f"  {mark} {fact['id']}: {fact['statement']}", file=stream)
            for reason in fact.get("reasons", [])[:3]:
                print(f"         - {reason}", file=stream)


def has_failures(report: Dict[str, Any]) -> bool:
    return bool(report["summary"]["failed"])


def verify(root: Path, environment: Environment, jobs: int) -> Tuple[Framework, Dict[str, Any]]:
    framework = load_framework(root)
    plan = load_plan(root, framework)
    runs = [run for case in plan.cases for run in plan_runs(case, framework.versions)]
    execute_runs(runs, environment, plan.php, jobs)
    return framework, summarize(framework, plan, runs)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Laravel 자료를 실제 설치와 실행으로 검증합니다.")
    parser.add_argument("--root", default=Path(__file__).resolve().parent.parent, type=Path, help="저장소 루트")
    parser.add_argument("--write", action="store_true", help="결과를 자료와 verification/laravel/results.json에 기록")
    parser.add_argument("--check", action="store_true", help="실행하지 않고 자료가 마지막 결과와 같은지, 그 뒤에 예제·사례가 바뀌지 않았는지 확인")
    parser.add_argument("--offline", action="store_true", help="내려받지 않음(docker pull 금지, Composer는 캐시만 사용)")
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 4, help="동시에 실행할 수")
    parser.add_argument("--json", action="store_true", help="보고를 JSON으로 출력")
    args = parser.parse_args(argv)
    root = args.root.resolve()

    try:
        if args.check:
            problems = check_consistency(load_framework(root))
            for problem in problems:
                print(problem)
            if problems:
                print("자료나 검증 사례를 바꿨다면 Laravel을 다시 설치·실행해 기록하세요: python3 tools/verify_laravel.py --write")
                return 1
            print("검증 상태 일치: Laravel 자료의 검증 상태가 마지막 실행 결과와 같습니다")
            return 0
        with tempfile.TemporaryDirectory(prefix="library-laravel-install-") as temp:
            framework, report = verify(root, ComposerEnvironment(Path(temp), offline=args.offline), args.jobs)
    except DefinitionError as error:
        print(f"사례 정의 오류: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_report(report)
    if args.write:
        write_results(framework, report, datetime.date.today().isoformat())
        print(f"기록함: Laravel 자료의 검증 상태와 {RESULTS_FILE}")
    return 1 if has_failures(report) else 0


if __name__ == "__main__":
    sys.exit(main())
