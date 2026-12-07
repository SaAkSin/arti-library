#!/usr/bin/env python3
"""언어 자료의 실행 검증.

verification/<언어>/cases.json에 적은 검증 사례를 언어 버전별 실행기로 돌려,
언어별 칸·버전별 변화·코딩 스타일의 검증 상태를 정한다.

사용법:
    python3 tools/verify_examples.py                 # 실행하고 결과만 보고한다
    python3 tools/verify_examples.py --write         # 실행 결과를 자료와 verification/results.json에 기록한다
    python3 tools/verify_examples.py --check         # 실행하지 않고 자료가 마지막 결과와 같은지, 그 뒤에 예제·사례가 바뀌지 않았는지 확인한다
    python3 tools/verify_examples.py --language rust # 한 언어만 실행한다(여러 번 쓸 수 있음)

종료 코드: 0 = 실패 없음(실행기가 없어 미실행인 칸은 실패가 아님), 1 = 기대와 다른 결과나 불일치, 2 = 사례 정의 오류.
표준 라이브러리만 쓴다. 실행기 위치는 환경 변수, PATH, uv·rustup·npx·Homebrew·docker 조회로 찾는다.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import hashlib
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
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

ENTRY_FILE = "library.json"
VERIFICATION_DIR = "verification"
RESULTS_FILE = "verification/results.json"
FACTS_FILE = "verification/facts.json"

# 검증 상태를 다는 언어 자료 종류
TARGET_KINDS = ("cells", "changes", "styles")
CASE_MODES = ("run", "compile", "style", "unverified")
EXPECT_RESULTS = ("pass", "fail", "warn")
CASE_FIELDS = {"id", "file", "targets", "facts", "mode", "options", "expect", "since", "previous", "before", "from", "through", "note"}
EXPECT_FIELDS = {"result", "stdout", "output"}

RUN_TIMEOUT_SECONDS = 120
RESOLVE_TIMEOUT_SECONDS = 600


def version_key(value: str) -> Tuple[int, ...]:
    return tuple(int(part) for part in value.split("."))


def previous_version(version: str, covered: Sequence[str]) -> Optional[str]:
    """도입 버전의 직전 버전. 다루는 버전 목록 안이면 앞 항목, 아니면 부 버전에서 1을 뺀다."""
    if version in covered:
        index = list(covered).index(version)
        if index > 0:
            return covered[index - 1]
    parts = version.split(".")
    if len(parts) == 2 and int(parts[1]) > 0:
        return f"{parts[0]}.{int(parts[1]) - 1}"
    return None


def normalize_code(text: str) -> str:
    """예제 비교용: 줄마다 앞뒤 공백을 지우고 빈 줄을 뺀다(들여쓰기 깊이 차이를 무시)."""
    return "\n".join(line.strip() for line in text.splitlines() if line.strip())


def normalize_output(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.replace("\r\n", "\n").strip("\n").split("\n"))


class DefinitionError(Exception):
    """사례 정의나 자료 구조가 잘못돼 검증을 시작할 수 없음."""


# ---------------------------------------------------------------------------
# 실행 결과와 실행기
# ---------------------------------------------------------------------------


@dataclass
class Outcome:
    """실행 한 번의 결과. exit_code가 None이면 실행기가 없어 실행하지 못한 것."""

    exit_code: Optional[int]
    stdout: str = ""
    diagnostics: str = ""
    runtimes: List[Tuple[str, str]] = field(default_factory=list)
    missing_reason: str = ""


class Runtime:
    """한 언어·버전의 실행 명령. resolve 결과는 스레드 사이에서 한 번만 만든다."""

    def __init__(self, runtime_id: str, version: str, command: Optional[List[str]], full_version: str, reason: str = "") -> None:
        self.runtime_id = runtime_id
        self.version = version
        self.command = command
        self.full_version = full_version
        self.reason = reason

    @property
    def available(self) -> bool:
        return self.command is not None


def _run(command: Sequence[str], cwd: Optional[Path] = None, timeout: int = RUN_TIMEOUT_SECONDS, env: Optional[Dict[str, str]] = None) -> subprocess.CompletedProcess:
    merged = dict(os.environ)
    merged.update(env or {})
    return subprocess.run(
        list(command), cwd=str(cwd) if cwd else None, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=timeout, env=merged,
    )


def _try_output(command: Sequence[str], timeout: int = RESOLVE_TIMEOUT_SECONDS) -> Optional[str]:
    try:
        result = _run(command, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def env_override(prefix: str, version: Optional[str]) -> Optional[str]:
    """LIBRARY_RUNTIME_PHP_8_4 같은 환경 변수로 실행기 위치를 직접 지정한다."""
    name = prefix if version is None else f"{prefix}_{version.replace('.', '_')}"
    value = os.environ.get(name)
    return value or None


class Executor:
    """언어별 실행기의 공통 부분. 하위 클래스가 resolve와 execute를 구현한다."""

    language = ""
    # 통과로 보지 않을 진단 문구(경고가 나오면 통과가 아님)
    warning_pattern: Optional[re.Pattern] = None
    file_suffix = ""

    def __init__(self, offline: bool = False) -> None:
        self.offline = offline
        self._cache: Dict[Tuple[str, str], Runtime] = {}
        self._locks: Dict[Tuple[str, str], threading.Lock] = {}
        self._guard = threading.Lock()

    def runtime(self, kind: str, version: str) -> Runtime:
        key = (kind, version)
        with self._guard:
            lock = self._locks.setdefault(key, threading.Lock())
        with lock:
            if key not in self._cache:
                self._cache[key] = self.resolve(kind, version)
            return self._cache[key]

    def resolve(self, kind: str, version: str) -> Runtime:  # pragma: no cover - 하위 클래스가 구현
        raise NotImplementedError

    def execute(self, mode: str, version: Optional[str], source: Path, workdir: Path, options: Dict[str, Any]) -> Outcome:  # pragma: no cover
        raise NotImplementedError

    @staticmethod
    def missing(runtime: Runtime) -> Outcome:
        return Outcome(exit_code=None, missing_reason=runtime.reason or f"{runtime.runtime_id} {runtime.version} 실행기 없음")

    @staticmethod
    def completed(result: subprocess.CompletedProcess, runtimes: List[Tuple[str, str]], merge_stdout_into_diagnostics: bool = False) -> Outcome:
        diagnostics = result.stderr
        stdout = result.stdout
        if merge_stdout_into_diagnostics:
            diagnostics = stdout + diagnostics
            stdout = ""
        return Outcome(exit_code=result.returncode, stdout=stdout, diagnostics=diagnostics, runtimes=runtimes)


def _docker_available() -> bool:
    return shutil.which("docker") is not None and _try_output(["docker", "info", "--format", "{{.ServerVersion}}"], timeout=30) is not None


class PhpExecutor(Executor):
    language = "php"
    warning_pattern = re.compile(r"\b(Warning|Deprecated|Notice|Fatal error|Parse error):")
    file_suffix = ".php"
    flags = ["-n", "-d", "error_reporting=-1", "-d", "display_errors=stderr", "-d", "zend.assertions=1", "-d", "assert.exception=1"]

    def resolve(self, kind: str, version: str) -> Runtime:
        if kind == "style":
            return self._resolve_phpcs()
        candidates: List[str] = []
        override = env_override("LIBRARY_RUNTIME_PHP", version)
        if override:
            candidates.append(override)
        for name in (f"php{version}", f"php{version.replace('.', '')}", f"php-{version}"):
            found = shutil.which(name)
            if found:
                candidates.append(found)
        if shutil.which("brew"):
            prefix = _try_output(["brew", "--prefix", f"php@{version}"], timeout=60)
            if prefix:
                candidates.append(str(Path(prefix) / "bin" / "php"))
        plain = shutil.which("php")
        if plain:
            candidates.append(plain)
        for candidate in candidates:
            full = _try_output([candidate, "-n", "-r", "echo PHP_VERSION;"], timeout=60)
            if full and (full == version or full.startswith(version + ".")):
                return Runtime("php", version, [candidate] + self.flags, full)
        if _docker_available():
            image = f"php:{version}-cli"
            present = _try_output(["docker", "image", "inspect", image, "--format", "{{.Id}}"], timeout=60)
            if not present and not self.offline:
                _try_output(["docker", "pull", "--quiet", image])
                present = _try_output(["docker", "image", "inspect", image, "--format", "{{.Id}}"], timeout=60)
            if present:
                full = _try_output(["docker", "run", "--rm", image, "php", "-n", "-r", "echo PHP_VERSION;"], timeout=300)
                if full and full.startswith(version + "."):
                    return Runtime("php", version, ["docker-image", image], full)
        return Runtime("php", version, None, "", f"PHP {version} 실행기 없음(PATH·Homebrew·docker 이미지 php:{version}-cli에서 찾지 못함)")

    def _resolve_phpcs(self) -> Runtime:
        candidates = [c for c in (env_override("LIBRARY_PHPCS", None), shutil.which("phpcs")) if c]
        for candidate in candidates:
            text = _try_output([candidate, "--version"], timeout=60)
            match = re.search(r"version (\d+\.\d+\.\d+)", text or "")
            if match:
                return Runtime("phpcs", "style", [candidate], match.group(1))
        return Runtime("phpcs", "style", None, "", "PHP_CodeSniffer(phpcs) 없음(LIBRARY_PHPCS나 PATH에서 찾지 못함)")

    def execute(self, mode: str, version: Optional[str], source: Path, workdir: Path, options: Dict[str, Any]) -> Outcome:
        if mode == "style":
            runtime = self.runtime("style", "style")
            if not runtime.available:
                return self.missing(runtime)
            standard = options.get("standard", "PSR12")
            command = runtime.command + [f"--standard={standard}", "--report=emacs", "-q", "--no-colors", source.name]
            if options.get("sniffs"):
                command.append("--sniffs=" + ",".join(options["sniffs"]))
            result = _run(command, cwd=workdir)
            return self.completed(result, [("phpcs", runtime.full_version)], merge_stdout_into_diagnostics=True)
        assert version is not None
        runtime = self.runtime("run", version)
        if not runtime.available:
            return self.missing(runtime)
        if runtime.command[0] == "docker-image":
            command = ["docker", "run", "--rm", "-v", f"{workdir}:/work:ro", "-w", "/work", runtime.command[1], "php"] + self.flags + [source.name]
        else:
            command = runtime.command + [source.name]
        result = _run(command, cwd=workdir)
        return self.completed(result, [("php", runtime.full_version)])


class PythonExecutor(Executor):
    language = "python"
    warning_pattern = re.compile(r"Warning:|Traceback")
    file_suffix = ".py"

    def resolve(self, kind: str, version: str) -> Runtime:
        if kind == "style":
            return self._resolve_pycodestyle()
        candidates: List[str] = []
        override = env_override("LIBRARY_RUNTIME_PYTHON", version)
        if override:
            candidates.append(override)
        if shutil.which("uv"):
            found = _try_output(["uv", "python", "find", "--no-project", version], timeout=120)
            if not found and not self.offline:
                _try_output(["uv", "python", "install", version])
                found = _try_output(["uv", "python", "find", "--no-project", version], timeout=120)
            if found:
                candidates.append(found)
        plain = shutil.which(f"python{version}")
        if plain:
            candidates.append(plain)
        for candidate in candidates:
            full = _try_output([candidate, "-c", "import platform; print(platform.python_version())"], timeout=60)
            if full and full.startswith(version + "."):
                return Runtime("python", version, [candidate, "-X", "utf8", "-W", "default"], full)
        return Runtime("python", version, None, "", f"Python {version} 실행기 없음(uv·PATH에서 찾지 못함)")

    def _resolve_pycodestyle(self) -> Runtime:
        commands: List[List[str]] = []
        override = env_override("LIBRARY_PYCODESTYLE", None)
        if override:
            commands.append([override])
        if shutil.which("pycodestyle"):
            commands.append([shutil.which("pycodestyle")])
        if shutil.which("uvx"):
            commands.append(["uvx", "--offline", "pycodestyle"] if self.offline else ["uvx", "pycodestyle"])
        for command in commands:
            text = _try_output(command + ["--version"])
            if text and re.fullmatch(r"\d+\.\d+\.\d+", text):
                return Runtime("pycodestyle", "style", command, text)
        return Runtime("pycodestyle", "style", None, "", "pycodestyle 없음(LIBRARY_PYCODESTYLE·PATH·uvx에서 찾지 못함)")

    def execute(self, mode: str, version: Optional[str], source: Path, workdir: Path, options: Dict[str, Any]) -> Outcome:
        if mode == "style":
            runtime = self.runtime("style", "style")
            if not runtime.available:
                return self.missing(runtime)
            command = runtime.command + list(options.get("flags", [])) + [source.name]
            result = _run(command, cwd=workdir)
            return self.completed(result, [("pycodestyle", runtime.full_version)], merge_stdout_into_diagnostics=True)
        assert version is not None
        runtime = self.runtime("run", version)
        if not runtime.available:
            return self.missing(runtime)
        result = _run(runtime.command + [source.name], cwd=workdir, env={"PYTHONDONTWRITEBYTECODE": "1"})
        return self.completed(result, [("python", runtime.full_version)])


class RustExecutor(Executor):
    language = "rust"
    file_suffix = ".rs"

    def resolve(self, kind: str, version: str) -> Runtime:
        if kind == "style":
            return self._resolve_rustfmt()
        override = env_override("LIBRARY_RUNTIME_RUST", version)
        if override:
            text = _try_output([override, "--version"], timeout=60)
            match = re.match(r"rustc (\d+\.\d+\.\d+)", text or "")
            if match and match.group(1).startswith(version + "."):
                return Runtime("rust", version, [override], match.group(1))
        if shutil.which("rustup"):
            installed = _try_output(["rustup", "toolchain", "list"], timeout=60) or ""
            names = [line.split()[0] for line in installed.splitlines() if line.strip()]
            if any(name == version or name.startswith(version + "-") or name.startswith(version + ".") for name in names):
                text = _try_output(["rustup", "run", version, "rustc", "--version"], timeout=120)
                match = re.match(r"rustc (\d+\.\d+\.\d+)", text or "")
                if match and match.group(1).startswith(version + "."):
                    return Runtime("rust", version, ["rustup", "run", version, "rustc"], match.group(1))
        return Runtime("rust", version, None, "", f"Rust {version} 도구 모음 없음(rustup toolchain install {version} --profile minimal로 설치)")

    def _resolve_rustfmt(self) -> Runtime:
        override = env_override("LIBRARY_RUSTFMT", None)
        commands: List[List[str]] = [[override]] if override else []
        if shutil.which("rustup"):
            installed = _try_output(["rustup", "toolchain", "list"], timeout=60) or ""
            names = [line.split()[0] for line in installed.splitlines() if line.strip()]

            def newest_first(name: str) -> Tuple[int, ...]:
                match = re.match(r"(\d+(?:\.\d+)*)", name)
                return version_key(match.group(1)) if match else (0,)

            for name in sorted(names, key=newest_first, reverse=True):
                commands.append(["rustup", "run", name, "rustfmt"])
        for command in commands:
            text = _try_output(command + ["--version"], timeout=60)
            match = re.match(r"rustfmt (\d+\.\d+\.\d+)", text or "")
            if match:
                return Runtime("rustfmt", "style", command, match.group(1))
        return Runtime("rustfmt", "style", None, "", "rustfmt 없음(rustup component add rustfmt로 설치)")

    def execute(self, mode: str, version: Optional[str], source: Path, workdir: Path, options: Dict[str, Any]) -> Outcome:
        edition = str(options.get("edition", "2021"))
        if mode == "style":
            runtime = self.runtime("style", "style")
            if not runtime.available:
                return self.missing(runtime)
            command = runtime.command + ["--check", "--edition", edition]
            if "style_edition" in options:
                command += ["--style-edition", options["style_edition"]]
            result = _run(command + [source.name], cwd=workdir)
            return self.completed(result, [("rustfmt", runtime.full_version)], merge_stdout_into_diagnostics=True)
        assert version is not None
        runtime = self.runtime("run", version)
        if not runtime.available:
            return self.missing(runtime)
        binary = workdir / "example-bin"
        command = runtime.command + ["--edition", edition, "--crate-type", "bin", "--crate-name", "example", "-o", str(binary), source.name]
        runtimes = [("rust", runtime.full_version)]
        if "library" in options:
            archive = workdir / "libfixture_aux.rlib"
            library = runtime.command + [
                "--edition", edition, "--crate-type", "rlib", "--crate-name", "fixture_aux",
                "-o", str(archive), options["library"],
            ]
            auxiliary = _run(library, cwd=workdir)
            if auxiliary.returncode != 0:
                return Outcome(exit_code=None, missing_reason=f"Rust 보조 라이브러리 컴파일 실패: {options['library']}")
            command += ["--extern", f"fixture_aux={archive}"]
        if mode == "compile" and options.get("typecheck_only"):
            command += ["--emit=metadata"]
        if options.get("deny_warnings"):
            command += ["-D", "warnings"]
        compiled = _run(command, cwd=workdir)
        if compiled.returncode != 0 or mode == "compile":
            return self.completed(compiled, runtimes)
        result = _run([str(binary)], cwd=workdir)
        return Outcome(exit_code=result.returncode, stdout=result.stdout, diagnostics=compiled.stderr + result.stderr, runtimes=runtimes)


class TypeScriptExecutor(Executor):
    language = "typescript"
    file_suffix = ".ts"
    warning_pattern = re.compile(r"error TS\d+")

    def resolve(self, kind: str, version: str) -> Runtime:
        if kind == "node":
            node = env_override("LIBRARY_NODE", None) or shutil.which("node")
            text = _try_output([node, "--version"], timeout=60) if node else None
            if text:
                return Runtime("node", "node", [node], text.lstrip("v"))
            return Runtime("node", "node", None, "", "node 없음")
        node = self.runtime("node", "node")
        if not node.available:
            return Runtime("typescript", version, None, "", "node 없음")
        tsc = env_override("LIBRARY_RUNTIME_TYPESCRIPT", version)
        if not tsc and shutil.which("npx"):
            command = ["npx", "--yes", "--package", f"typescript@{version}", "-c", "command -v tsc"]
            if self.offline:
                command.insert(1, "--offline")
            tsc = _try_output(command)
        if tsc:
            text = _try_output(node.command + [tsc, "--version"], timeout=120)
            match = re.search(r"Version (\d+\.\d+\.\d+)", text or "")
            if match and match.group(1).startswith(version + "."):
                return Runtime("typescript", version, node.command + [tsc], match.group(1))
        return Runtime("typescript", version, None, "", f"TypeScript {version} 컴파일러 없음(npx --package typescript@{version}로 받지 못함)")

    def execute(self, mode: str, version: Optional[str], source: Path, workdir: Path, options: Dict[str, Any]) -> Outcome:
        assert version is not None
        runtime = self.runtime("tsc", version)
        if not runtime.available:
            return self.missing(runtime)
        out_dir = workdir / "out"
        command = runtime.command + ["--pretty", "false", "--outDir", str(out_dir)]
        if options.get("project"):
            command += ["--project", options["project"]] + list(options.get("flags", []))
        else:
            command += ["--target", "es2020"] + list(options.get("flags", ["--strict"])) + [source.name]
        if mode == "compile":
            command.insert(len(runtime.command), "--noEmit")
        compiled = _run(command, cwd=workdir)
        runtimes = [("typescript", runtime.full_version)]
        if compiled.returncode != 0 or mode == "compile":
            return self.completed(compiled, runtimes, merge_stdout_into_diagnostics=True)
        if "emit" in options:
            emitted_file = out_dir / options["emit"]
            if not emitted_file.is_file():
                return Outcome(exit_code=1, diagnostics=f"출력 파일을 찾지 못함: {options['emit']}", runtimes=runtimes)
            return Outcome(exit_code=0, stdout=emitted_file.read_text(encoding="utf-8"),
                           diagnostics=compiled.stdout + compiled.stderr, runtimes=runtimes)
        node = self.runtime("node", "node")
        outputs = sorted(out_dir.rglob(source.stem + ".js"))
        if not outputs:
            return Outcome(exit_code=1, diagnostics="컴파일 결과 파일을 찾지 못함", runtimes=runtimes)
        result = _run(node.command + [str(outputs[0])], cwd=workdir)
        return Outcome(exit_code=result.returncode, stdout=result.stdout, diagnostics=compiled.stdout + result.stderr,
                       runtimes=runtimes + [("node", node.full_version)])


EXECUTORS = {
    "php": PhpExecutor,
    "python": PythonExecutor,
    "rust": RustExecutor,
    "typescript": TypeScriptExecutor,
}


# ---------------------------------------------------------------------------
# 자료와 사례 읽기
# ---------------------------------------------------------------------------


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, data: Any) -> None:
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    path.write_text(text, encoding="utf-8")


@dataclass
class Case:
    language: str
    id: str
    file: Path
    targets: List[str]
    facts: List[str]
    mode: str
    options: Dict[str, Any]
    expect: Dict[str, Any]
    since: Optional[str]
    previous: Optional[str]
    before: Optional[Dict[str, Any]]
    first_version: Optional[str] = None
    last_version: Optional[str] = None
    unverified_reason: Optional[str] = None
    support_files: Tuple[Path, ...] = ()

    def input_sha256(self) -> Optional[str]:
        """프로젝트 입력 또는 edition 비교를 사용하는 사례의 실행 입력 지문."""
        if not self.support_files and not {"emit", "before_edition"} & self.options.keys():
            return None
        files = [Path(self.file.name), *self.support_files]
        manifest = {
            "files": {path.as_posix(): hashlib.sha256((self.file.parent / path).read_bytes()).hexdigest() for path in files},
            "mode": self.mode,
            "options": self.options,
            "expect": self.expect,
            "before": self.before,
        }
        return hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()


@dataclass
class Library:
    root: Path
    versions: Dict[str, List[str]]
    paths: Dict[str, Dict[str, Path]]
    data: Dict[str, Dict[str, Any]]

    def targets(self, language: str) -> Dict[str, Dict[str, Any]]:
        """검증 상태를 다는 자료: '<종류>/<식별자>' → 자료 항목."""
        found: Dict[str, Dict[str, Any]] = {}
        for kind in TARGET_KINDS:
            for entry in self.data[language].get(kind, []):
                key = entry["concept"] if kind == "cells" else entry["id"]
                found[f"{kind}/{key}"] = entry
        return found


def load_library(root: Path) -> Library:
    entry = load_json(root / ENTRY_FILE)
    categories = load_json(root / entry["categories"])["categories"]
    versions: Dict[str, List[str]] = {}
    for category in categories:
        if category["id"] == "language":
            for item in category["items"]:
                versions[item["id"]] = list(item["versions"])
    paths: Dict[str, Dict[str, Path]] = {}
    data: Dict[str, Dict[str, Any]] = {}
    for language in versions:
        files = entry["items"][language]
        paths[language] = {kind: root / files[kind] for kind in TARGET_KINDS}
        data[language] = {kind: load_json(paths[language][kind])[kind] for kind in TARGET_KINDS}
    return Library(root=root, versions=versions, paths=paths, data=data)


def load_facts(root: Path) -> List[Dict[str, Any]]:
    path = root / FACTS_FILE
    if not path.exists():
        return []
    return load_json(path)["facts"]


def _check_expect(where: str, expect: Any) -> Dict[str, Any]:
    if not isinstance(expect, dict) or expect.get("result") not in EXPECT_RESULTS:
        raise DefinitionError(f"{where}: result는 {', '.join(EXPECT_RESULTS)} 중 하나여야 합니다")
    unknown = set(expect) - EXPECT_FIELDS
    if unknown:
        raise DefinitionError(f"{where}: 모르는 필드 {sorted(unknown)}")
    if expect["result"] == "warn" and not expect.get("output"):
        raise DefinitionError(f"{where}: warn에는 경고 문구 정규식(output)이 필요합니다")
    for key in ("output",):
        if key in expect:
            try:
                re.compile(expect[key])
            except re.error as error:
                raise DefinitionError(f"{where}: 정규식 오류: {error}") from error
    return expect


def relative_case_path(where: str, value: Any) -> Path:
    if not isinstance(value, str) or not value:
        raise DefinitionError(f"{where}: 파일 경로가 문자열이어야 합니다")
    path = Path(value)
    if path.is_absolute() or path == Path(".") or ".." in path.parts:
        raise DefinitionError(f"{where}: 사례 내부의 상대 파일 경로가 필요합니다: {value!r}")
    return path


def case_support_files(where: str, file: Path, files: Any) -> Tuple[Path, ...]:
    """보조 파일이 사례 디렉터리 안의 입력만 가리키는지 확인한다."""
    if not isinstance(files, list):
        raise DefinitionError(f"{where}: files는 보조 파일 경로 목록이어야 합니다")
    paths = tuple(relative_case_path(where, value) for value in files)
    if len(set(paths)) != len(paths) or Path(file.name) in paths:
        raise DefinitionError(f"{where}: 보조 파일 경로가 겹칩니다")
    base = file.parent.resolve()
    for path in paths:
        if not (base / path).is_file() or base not in (base / path).resolve().parents:
            raise DefinitionError(f"{where}: 사례 디렉터리에 보조 파일이 없습니다: {path}")
    return paths


def typescript_support_files(where: str, file: Path, mode: str, options: Dict[str, Any]) -> Tuple[Path, ...]:
    paths = case_support_files(where, file, options.get("files", []))
    if "project" in options and relative_case_path(where, options["project"]) not in paths:
        raise DefinitionError(f"{where}: project에 지정한 구성 파일을 files에 적어야 합니다")
    if "emit" in options:
        relative_case_path(where, options["emit"])
        if mode != "run":
            raise DefinitionError(f"{where}: emit은 run 사례에서만 쓸 수 있습니다")
    return paths


def load_cases(root: Path, library: Library, facts: List[Dict[str, Any]]) -> Dict[str, List[Case]]:
    fact_ids = {fact["id"] for fact in facts}
    cases: Dict[str, List[Case]] = {}
    for language in library.versions:
        path = root / VERIFICATION_DIR / language / "cases.json"
        cases[language] = []
        if not path.exists():
            continue
        targets = library.targets(language)
        seen = set()
        for index, raw in enumerate(load_json(path)["cases"]):
            where = f"{VERIFICATION_DIR}/{language}/cases.json#/cases/{index}"
            unknown = set(raw) - CASE_FIELDS
            if unknown:
                raise DefinitionError(f"{where}: 모르는 필드 {sorted(unknown)}")
            case_id = raw.get("id")
            if not case_id or case_id in seen:
                raise DefinitionError(f"{where}: id가 없거나 겹칩니다: {case_id!r}")
            seen.add(case_id)
            file = path.parent / raw.get("file", "")
            if not raw.get("file") or not file.is_file():
                raise DefinitionError(f"{where}: 검증 파일이 없습니다: {raw.get('file')!r}")
            for target in raw.get("targets", []):
                if target not in targets:
                    raise DefinitionError(f"{where}: 자료에 없는 대상입니다: {target}")
            if not raw.get("targets") and not raw.get("facts"):
                raise DefinitionError(f"{where}: targets나 facts가 하나 이상 있어야 합니다")
            for fact in raw.get("facts", []):
                if fact not in fact_ids:
                    raise DefinitionError(f"{where}: facts.json에 없는 사실입니다: {fact}")
            mode = raw.get("mode", "run")
            if mode not in CASE_MODES:
                raise DefinitionError(f"{where}: mode는 {', '.join(CASE_MODES)} 중 하나여야 합니다")
            since = raw.get("since")
            before = raw.get("before")
            previous = raw.get("previous")
            first_version = raw.get("from")
            last_version = raw.get("through")
            unverified_reason = None
            if mode == "unverified":
                unverified_reason = raw.get("note")
                if not isinstance(unverified_reason, str) or not unverified_reason.strip():
                    raise DefinitionError(f"{where}: unverified 사례는 note에 미검증 이유가 필요합니다")
                if set(raw) & {"since", "previous", "before", "from", "through", "expect", "options", "facts"}:
                    raise DefinitionError(f"{where}: unverified 사례에는 실행 조건이나 facts를 쓰지 않습니다")
            if since is not None:
                if mode == "style":
                    raise DefinitionError(f"{where}: style 사례에는 since를 쓰지 않습니다")
                if before is None:
                    raise DefinitionError(f"{where}: since가 있으면 직전 버전의 기대 결과(before)가 필요합니다")
                preceding = previous or previous_version(since, library.versions[language])
                if preceding is None:
                    raise DefinitionError(f"{where}: {since}의 직전 버전을 계산할 수 없어 previous가 필요합니다")
                _check_expect(where + "/before", before)
                if "from" in raw:
                    if not isinstance(first_version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+", first_version):
                        raise DefinitionError(f"{where}: from은 부 버전이어야 합니다")
                    if version_key(first_version) > version_key(preceding):
                        raise DefinitionError(f"{where}: from은 직전 버전 {preceding}보다 뒤일 수 없습니다")
                if "through" in raw:
                    if not isinstance(last_version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+", last_version):
                        raise DefinitionError(f"{where}: through는 부 버전이어야 합니다")
                    if version_key(last_version) < version_key(since):
                        raise DefinitionError(f"{where}: through는 도입 버전 {since}보다 앞일 수 없습니다")
            elif before is not None or "from" in raw or "through" in raw:
                raise DefinitionError(f"{where}: before, from, through는 since와 함께만 씁니다")
            options = dict(raw.get("options", {}))
            if "before_edition" in options:
                editions = ["2015", "2018", "2021", "2024"]
                if language != "rust" or since is None or options.get("edition") not in editions:
                    raise DefinitionError(f"{where}: before_edition은 edition과 since를 정한 Rust 사례에만 씁니다")
                earlier = options["before_edition"]
                if earlier not in editions or editions.index(earlier) >= editions.index(options["edition"]):
                    raise DefinitionError(f"{where}: before_edition은 도입 판보다 앞선 Rust edition이어야 합니다")
            support_files = typescript_support_files(where, file, mode, options) if language == "typescript" else ()
            if language == "rust" and "library" in options:
                support_files = case_support_files(where, file, [options["library"]])
            cases[language].append(Case(
                language=language, id=case_id, file=file, targets=list(raw.get("targets", [])),
                facts=list(raw.get("facts", [])), mode=mode, options=options,
                expect={} if mode == "unverified" else _check_expect(where + "/expect", raw.get("expect")),
                since=since, previous=previous, before=before,
                first_version=first_version, last_version=last_version, unverified_reason=unverified_reason,
                support_files=support_files,
            ))
    return cases


# ---------------------------------------------------------------------------
# 실행 계획과 판정
# ---------------------------------------------------------------------------


@dataclass
class Run:
    case: Case
    version: Optional[str]  # style 사례는 None(버전과 무관한 도구 실행)
    expect: Dict[str, Any]
    outcome: Optional[Outcome] = None
    verdict: str = ""  # match | mismatch | missing
    detail: str = ""

    @property
    def label(self) -> str:
        return self.version or "도구"


def run_record(run: Any) -> str:
    """결과 파일의 matched에 적는 실행 한 건: '<버전>:<기대 결과>'."""
    return f"{run.label}:{run.expect['result']}"


def plan_runs(case: Case, covered: Sequence[str]) -> List[Run]:
    if case.mode == "style":
        return [Run(case, None, case.expect)]
    if case.mode == "unverified":
        return []
    runs: List[Run] = []
    for version in covered:
        if case.first_version is not None and version_key(version) < version_key(case.first_version):
            continue
        if case.last_version is not None and version_key(version) > version_key(case.last_version):
            continue
        if case.since is not None and version_key(version) < version_key(case.since):
            runs.append(Run(case, version, case.before or {}))
        else:
            runs.append(Run(case, version, case.expect))
    if case.since is not None:
        # 도입 버전과 직전 버전이 다루는 범위 밖이어도(예: PHP 8.0과 7.4) 따로 실행한다.
        if case.since not in covered:
            runs.insert(0, Run(case, case.since, case.expect))
        previous = case.previous or previous_version(case.since, covered)
        if previous is not None and previous not in covered:
            runs.insert(0, Run(case, previous, case.before or {}))
    return runs


def plan_case(library: Library, case: Case) -> List[Run]:
    covered = library.versions[case.language]
    if case.language == "typescript" and case.targets and not case.facts and all(
        target.startswith("styles/") for target in case.targets
    ):
        targets = library.targets("typescript")
        applicable = {version for target in case.targets for version in targets[target].get("versions", covered)}
        covered = [version for version in covered if version in applicable]
    return plan_runs(case, covered)


def judge(run: Run, outcome: Outcome, warning_pattern: Optional[re.Pattern]) -> Tuple[str, str]:
    if outcome.exit_code is None:
        return "missing", outcome.missing_reason
    expect = run.expect
    result = expect["result"]
    combined = outcome.diagnostics + "\n" + outcome.stdout
    if result == "fail":
        if outcome.exit_code == 0:
            return "mismatch", "기대: 실패, 실제: 통과"
        if expect.get("output") and not re.search(expect["output"], combined):
            return "mismatch", f"실패했지만 기대한 오류 문구가 없음: /{expect['output']}/"
        return "match", ""
    if outcome.exit_code != 0:
        return "mismatch", f"기대: {'통과' if result == 'pass' else '경고와 함께 통과'}, 실제: 실패(종료 코드 {outcome.exit_code})"
    if result == "warn":
        if not re.search(expect["output"], outcome.diagnostics):
            return "mismatch", f"기대한 경고 문구가 없음: /{expect['output']}/"
    elif warning_pattern is not None and warning_pattern.search(outcome.diagnostics):
        return "mismatch", "기대: 경고 없이 통과, 실제: 경고·오류 출력"
    if "stdout" in expect and normalize_output(outcome.stdout) != normalize_output(expect["stdout"]):
        return "mismatch", "출력이 기대와 다름"
    return "match", ""


def execute_runs(runs: List[Run], executors: Dict[str, Executor], jobs: int) -> None:
    def work(run: Run) -> None:
        executor = executors.get(run.case.language)
        if executor is None:
            run.outcome = Outcome(exit_code=None, missing_reason=f"{run.case.language} 실행기 정의 없음")
        else:
            with tempfile.TemporaryDirectory(prefix="library-verify-") as temp:
                workdir = Path(temp)
                filename = run.case.file.name if run.case.support_files else "example" + run.case.file.suffix
                source = workdir / filename
                shutil.copyfile(run.case.file, source)
                for path in run.case.support_files:
                    destination = workdir / path
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(run.case.file.parent / path, destination)
                options = run.case.options
                if "before_edition" in options and version_key(run.version) < version_key(run.case.since):
                    options = {**options, "edition": options["before_edition"]}
                try:
                    run.outcome = executor.execute(run.case.mode, run.version, source, workdir, options)
                except subprocess.TimeoutExpired:
                    run.outcome = Outcome(exit_code=124, diagnostics="시간 초과")
        warning = executor.warning_pattern if executor else None
        if run.case.language == "rust" and run.expect["result"] == "pass":
            warning = next(
                (re.compile(check["output"]) for check in (run.case.expect, run.case.before)
                 if check is not None and check["result"] == "warn"),
                warning,
            )
        run.verdict, run.detail = judge(run, run.outcome, warning)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        list(pool.map(work, runs))


def _example_texts(kind: str, entry: Dict[str, Any]) -> List[str]:
    if kind == "cells":
        if entry.get("correspondence") == "none":
            return [entry.get("alternative", {}).get("example", "")]
        return [entry.get("example", "")]
    if kind == "styles":
        return [entry.get("example", "")]
    return []


def example_in_files(text: str, related: Sequence[Any]) -> bool:
    """자료의 예제가 그 자료의 검증 파일 중 하나에 그대로 들어 있는지 본다(줄마다 앞뒤 공백은 무시)."""
    wanted = normalize_code(text)
    return any(wanted in normalize_code(case.file.read_text(encoding="utf-8")) for case in related)


def stale_reasons(examples: Sequence[str], related: Sequence[Any], planned: Dict[str, List[str]], item: Dict[str, Any]) -> List[str]:
    """실행하지 않고 알 수 있는, 마지막 실행 뒤에 바뀐 점. 결과 파일에 검증됨으로 적힌 자료에 쓴다.

    planned는 지금의 사례 정의와 다루는 버전으로 계산한 사례별 실행 목록이다(run_record의 모양).
    """
    reasons: List[str] = []
    if any(text and not example_in_files(text, related) for text in examples):
        reasons.append("자료의 예제가 검증 파일에 없습니다(마지막 실행 뒤에 예제나 검증 파일이 바뀜)")
    recorded = {case["id"]: case.get("matched", []) for case in item.get("cases", [])}
    if recorded != planned:
        reasons.append("검증 사례나 실행할 버전이 마지막 실행과 다릅니다(사례 정의나 다루는 버전이 바뀜)")
    return reasons


def summarize(library: Library, cases: Dict[str, List[Case]], runs: List[Run], facts: List[Dict[str, Any]], languages: Iterable[str]) -> Dict[str, Any]:
    by_case: Dict[Tuple[str, str], List[Run]] = {}
    for run in runs:
        by_case.setdefault((run.case.language, run.case.id), []).append(run)

    def case_report(case: Case) -> Dict[str, Any]:
        """사례별 요약: 기대대로 나온 버전, 기대와 다른 버전, 실행하지 못한 버전."""
        report_item: Dict[str, Any] = {"id": case.id, "matched": [], "mismatched": [], "missing": []}
        digest = case.input_sha256()
        if digest is not None:
            report_item["input_sha256"] = digest
        for run in by_case.get((case.language, case.id), []):
            if run.verdict == "match":
                report_item["matched"].append(run_record(run))
            else:
                report_item["mismatched" if run.verdict == "mismatch" else "missing"].append({"version": run.label, "detail": run.detail})
        return {key: value for key, value in report_item.items() if value or key == "matched"}

    def case_problems(case: Case) -> Tuple[List[str], List[str]]:
        failures, missing = [], []
        if case.unverified_reason is not None:
            missing.append(f"{case.id}: {case.unverified_reason}")
        for run in by_case.get((case.language, case.id), []):
            label = f"{case.id} {run.label}"
            if run.verdict == "mismatch":
                failures.append(f"{label}: {run.detail}")
            elif run.verdict == "missing":
                missing.append(f"{label}: {run.detail}")
        return failures, missing

    report: Dict[str, Any] = {"languages": {}, "facts": []}
    for language in languages:
        items = []
        counts = {"verified": 0, "unverified": 0, "failed": 0}
        for key, entry in library.targets(language).items():
            kind = key.split("/", 1)[0]
            related = [case for case in cases[language] if key in case.targets]
            reasons: List[str] = []
            failures: List[str] = []
            runtimes: Dict[Tuple[str, str], None] = {}
            if not related:
                reasons.append("검증 사례 없음")
            for case in related:
                case_failures, case_missing = case_problems(case)
                failures += case_failures
                reasons += case_missing
                for run in by_case.get((language, case.id), []):
                    if run.outcome is not None:
                        for runtime in run.outcome.runtimes:
                            runtimes[runtime] = None
            for text in _example_texts(kind, entry):
                if text and related and not example_in_files(text, related):
                    failures.append("자료의 예제가 검증 파일에 없음(예제와 검증 코드가 다름)")
            if failures:
                status = "unverified"
                counts["failed"] += 1
            elif reasons:
                status = "unverified"
            else:
                status = "verified"
            counts[status] += 1
            # 보고용 결과: pass(통과), fail(실패), not-run(실행기가 없어 미실행), no-case(검증 사례 없음)
            outcome = "fail" if failures else ("no-case" if not related else ("not-run" if reasons else "pass"))
            item: Dict[str, Any] = {"target": key, "status": status, "outcome": outcome}
            if status == "verified":
                item["verified_with"] = [
                    {"runtime": runtime_id, "version": version}
                    for runtime_id, version in sorted(runtimes, key=lambda pair: (pair[0], version_key(pair[1])))
                ]
            else:
                item["reasons"] = failures + reasons
            item["cases"] = [case_report(case) for case in related]
            items.append(item)
        report["languages"][language] = {"summary": counts, "items": items}

    for fact in facts:
        if fact["language"] not in report["languages"]:
            continue
        related = [case for case in cases[fact["language"]] if fact["id"] in case.facts]
        failures, missing = [], []
        for case in related:
            case_failures, case_missing = case_problems(case)
            failures += case_failures
            missing += case_missing
        if not related:
            missing.append("검증 사례 없음")
        status = "verified" if not failures and not missing else "unverified"
        entry = {"id": fact["id"], "language": fact["language"], "statement": fact["statement"], "status": status,
                 "cases": [case.id for case in related]}
        if status != "verified":
            entry["reasons"] = failures + missing
        report["facts"].append(entry)
    return report


# ---------------------------------------------------------------------------
# 기록과 확인
# ---------------------------------------------------------------------------


def verification_object(item: Dict[str, Any], checked_on: str) -> Dict[str, Any]:
    if item["status"] == "verified":
        return {"status": "verified", "verified_with": item["verified_with"], "checked_on": checked_on}
    return {"status": "unverified"}


def _compact_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def _result_array(records: List[Dict[str, Any]], indent: int) -> str:
    record_indent = " " * (indent + 2)
    # 배열의 첫 번째나 마지막 자료를 바꿔도 기존 자료 줄의 쉼표를 고치지 않는다.
    separator = f"\n{record_indent},\n"
    rows = [f"{record_indent}{_compact_json(record)}" for record in records]
    body = separator.join(rows) + "\n" if rows else ""
    return f"[\n{body}{' ' * indent}]"


def write_results_json(path: Path, results: Dict[str, Any]) -> None:
    """기존 JSON 구조에서 자료와 사실의 내용을 각각 한 줄로 기록한다."""
    sections = []
    for language, section in results["languages"].items():
        metadata = [
            f"      {_compact_json(key)}: {_compact_json(value)},"
            for key, value in section.items() if key != "items"
        ]
        sections.append("\n".join([
            f"    {_compact_json(language)}: {{",
            *metadata,
            f'      "items": {_result_array(section["items"], indent=6)}',
            "    }",
        ]))
    lines = [
        "{",
        f'  "note": {_compact_json(results["note"])},',
        '  "languages": {',
        ",\n".join(sections),
        "  },",
        f'  "facts": {_result_array(results["facts"], indent=2)}',
        "}",
    ]
    path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def write_results(library: Library, report: Dict[str, Any], checked_on: str) -> None:
    results_path = library.root / RESULTS_FILE
    previous = load_json(results_path) if results_path.exists() else {"languages": {}, "facts": []}
    for language, section in report["languages"].items():
        lookup = {item["target"]: item for item in section["items"]}
        for kind in TARGET_KINDS:
            path = library.paths[language][kind]
            document = load_json(path)
            for entry in document[kind]:
                key = f"{kind}/{entry['concept'] if kind == 'cells' else entry['id']}"
                entry["verification"] = verification_object(lookup[key], checked_on)
            write_json(path, document)
        section["checked_on"] = checked_on
        previous["languages"][language] = section
    kept = [fact for fact in previous.get("facts", []) if fact["language"] not in report["languages"]]
    previous["facts"] = sorted(kept + report["facts"], key=lambda fact: (fact["language"], fact["id"]))
    previous["languages"] = dict(sorted(previous["languages"].items()))
    previous["note"] = "tools/verify_examples.py --write가 만든 마지막 실행 결과입니다. 손으로 고치지 않습니다."
    write_results_json(results_path, previous)


def check_consistency(library: Library) -> List[str]:
    """자료의 검증 상태가 마지막 실행 결과(results.json)와 같은지, 그 뒤에 예제나 사례가 바뀌지 않았는지 본다."""
    problems: List[str] = []
    results_path = library.root / RESULTS_FILE
    if not results_path.exists():
        return [f"{RESULTS_FILE}이 없습니다. --write로 한 번 실행하세요"]
    results = load_json(results_path)
    cases = load_cases(library.root, library, load_facts(library.root))
    for language in library.versions:
        section = results.get("languages", {}).get(language)
        if section is None:
            problems.append(f"{language}: 실행 결과가 없습니다")
            continue
        lookup = {item["target"]: item for item in section["items"]}
        checked_on = section.get("checked_on")
        targets = library.targets(language)
        for key, entry in targets.items():
            item = lookup.get(key)
            label = f"{language} {key}"
            if item is None:
                problems.append(f"{label}: 실행 결과에 없는 자료입니다")
                continue
            if entry.get("verification") != verification_object(item, checked_on):
                problems.append(f"{label}: 자료의 검증 상태가 마지막 실행 결과와 다릅니다")
            if item["status"] != "verified" and not item.get("reasons"):
                problems.append(f"{label}: 미검증인데 이유가 없습니다")
            related = [case for case in cases[language] if key in case.targets]
            declared_reasons = {f"{case.id}: {case.unverified_reason}" for case in related if case.unverified_reason is not None}
            if not declared_reasons.issubset(item.get("reasons", [])):
                problems.append(f"{label}: 선언한 미검증 이유가 마지막 실행 결과와 다릅니다")
            if item["status"] == "verified":
                planned = {case.id: [run_record(run) for run in plan_case(library, case)] for case in related}
                for reason in stale_reasons(_example_texts(key.split("/", 1)[0], entry), related, planned, item):
                    problems.append(f"{label}: {reason}")
                recorded_inputs = {case["id"]: case["input_sha256"] for case in item.get("cases", []) if "input_sha256" in case}
                current_inputs = {case.id: digest for case in related if (digest := case.input_sha256()) is not None}
                if recorded_inputs != current_inputs:
                    problems.append(f"{label}: 프로젝트·보조 파일, 출력 검사 또는 Rust edition 비교 입력이 마지막 실행과 다릅니다")
        for key in lookup:
            if key not in targets:
                problems.append(f"{language} {key}: 자료에 없는 실행 결과입니다")
    return problems


# ---------------------------------------------------------------------------
# 출력
# ---------------------------------------------------------------------------


def print_report(report: Dict[str, Any], stream=sys.stdout) -> None:
    for language, section in report["languages"].items():
        counts = section["summary"]
        print(f"[{language}] 검증됨 {counts['verified']} · 미검증 {counts['unverified']} (그중 실패 {counts['failed']})", file=stream)
        for item in section["items"]:
            runs = sum(len(case["matched"]) + len(case.get("mismatched", [])) + len(case.get("missing", [])) for case in item["cases"])
            if item["status"] == "verified":
                print(f"  통과   {item['target']} (사례 {len(item['cases'])}개, 실행 {runs}회)", file=stream)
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
            print(f"  {mark} {fact['language']} {fact['id']}: {fact['statement']}", file=stream)
            for reason in fact.get("reasons", [])[:3]:
                print(f"         - {reason}", file=stream)


def has_failures(report: Dict[str, Any]) -> bool:
    return any(section["summary"]["failed"] for section in report["languages"].values())


def build_executors(offline: bool) -> Dict[str, Executor]:
    return {language: factory(offline=offline) for language, factory in EXECUTORS.items()}


def verify(root: Path, languages: Optional[List[str]], executors: Dict[str, Executor], jobs: int) -> Tuple[Library, Dict[str, Any]]:
    library = load_library(root)
    facts = load_facts(root)
    cases = load_cases(root, library, facts)
    selected = languages or list(library.versions)
    for language in selected:
        if language not in library.versions:
            raise DefinitionError(f"언어 항목이 아닙니다: {language}")
    runs = [run for language in selected for case in cases[language] for run in plan_case(library, case)]
    execute_runs(runs, executors, jobs)
    return library, summarize(library, cases, runs, facts, selected)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="언어 자료의 예제를 버전별 실행기로 검증합니다.")
    parser.add_argument("--root", default=Path(__file__).resolve().parent.parent, type=Path, help="저장소 루트")
    parser.add_argument("--language", action="append", help="이 언어만 실행(여러 번 지정 가능)")
    parser.add_argument("--write", action="store_true", help="결과를 자료와 verification/results.json에 기록")
    parser.add_argument("--check", action="store_true", help="실행하지 않고 자료가 마지막 결과와 같은지, 그 뒤에 예제·사례가 바뀌지 않았는지 확인")
    parser.add_argument("--offline", action="store_true", help="실행기를 내려받지 않음(npx·uv·docker pull 금지)")
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 4, help="동시에 실행할 수")
    parser.add_argument("--json", action="store_true", help="보고를 JSON으로 출력")
    args = parser.parse_args(argv)
    root = args.root.resolve()

    try:
        if args.check:
            problems = check_consistency(load_library(root))
            for problem in problems:
                print(problem)
            if problems:
                print("자료나 검증 사례를 바꿨다면 버전별 실행기로 다시 실행해 기록하세요: python3 tools/verify_examples.py --write")
                return 1
            print("검증 상태 일치: 자료의 검증 상태가 마지막 실행 결과와 같습니다")
            return 0
        library, report = verify(root, args.language, build_executors(args.offline), args.jobs)
    except DefinitionError as error:
        print(f"사례 정의 오류: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_report(report)
    if args.write:
        write_results(library, report, datetime.date.today().isoformat())
        print(f"기록함: 자료의 검증 상태와 {RESULTS_FILE}")
    return 1 if has_failures(report) else 0


if __name__ == "__main__":
    sys.exit(main())
