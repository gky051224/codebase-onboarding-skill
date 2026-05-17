#!/usr/bin/env python3
"""
Validate project inputs for codebase-onboarding-skill.

Scans a project directory for key files and checks whether enough context
exists to generate meaningful onboarding docs.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable


# Files that indicate a project root
PROJECT_MARKERS = (
    "package.json",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "Cargo.toml",
    "go.mod",
    "pyproject.toml",
    "setup.py",
    "requirements.txt",
    "Makefile",
    "CMakeLists.txt",
)

# Files that help with onboarding
ONBOARDING_HELPERS = (
    "README.md",
    "README.rst",
    ".env.example",
    ".env.sample",
    "docker-compose.yml",
    "docker-compose.yaml",
    "Dockerfile",
    "CONTRIBUTING.md",
)

# Directories to skip
SKIP_DIRS = {
    "node_modules",
    ".git",
    "dist",
    "build",
    "out",
    ".next",
    ".nuxt",
    "__pycache__",
    ".venv",
    "venv",
    "vendor",
    ".idea",
    ".vscode",
    "target",
    "bin",
    "obj",
}


@dataclass
class CheckResult:
    """Outcome of project validation."""

    ok: bool
    project_name: str = ""
    detected_stack: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    suggestions: list[str] = field(default_factory=list)
    stats: dict[str, int] = field(default_factory=dict)


def _find_project_root(start: Path) -> Path | None:
    """Walk up from start looking for project marker files."""
    current = start.resolve()
    for _ in range(10):  # max 10 levels up
        for marker in PROJECT_MARKERS:
            if (current / marker).is_file():
                return current
        parent = current.parent
        if parent == current:
            break
        current = parent
    return None


def _detect_stack(project_dir: Path) -> list[str]:
    """Detect technology stack from project files."""
    stack = []

    pkg = project_dir / "package.json"
    if pkg.is_file():
        try:
            data = json.loads(pkg.read_text(encoding="utf-8"))
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            name = data.get("name", "")
            if name:
                stack.append(f"project: {name}")

            # Frontend
            for fw in ("react", "vue", "angular", "svelte", "solid"):
                if fw in deps:
                    stack.append(f"frontend: {fw}")
            for fw in ("next", "nuxt", "gatsby", "remix", "astro"):
                if fw in deps:
                    stack.append(f"framework: {fw}")

            # Backend
            for fw in ("express", "koa", "fastify", "hono", "@nestjs/core"):
                if fw in deps:
                    stack.append(f"backend: {fw}")

            # State
            for s in ("zustand", "jotai", "recoil", "redux", "mobx", "pinia", "vuex"):
                if s in deps:
                    stack.append(f"state: {s}")

            # Build
            for b in ("vite", "webpack", "esbuild", "turbopack"):
                if b in deps:
                    stack.append(f"build: {b}")

            # Test
            for t in ("vitest", "jest", "mocha"):
                if t in deps:
                    stack.append(f"test: {t}")

        except (json.JSONDecodeError, OSError):
            pass

    # Java
    if (project_dir / "pom.xml").is_file():
        stack.append("language: java")
        stack.append("build: maven")
    if (project_dir / "build.gradle").is_file() or (project_dir / "build.gradle.kts").is_file():
        stack.append("language: java/kotlin")
        stack.append("build: gradle")

    # Rust
    if (project_dir / "Cargo.toml").is_file():
        stack.append("language: rust")
        stack.append("build: cargo")

    # Go
    go_mod = project_dir / "go.mod"
    if go_mod.is_file():
        stack.append("language: go")
        try:
            first_line = go_mod.read_text(encoding="utf-8").splitlines()[0]
            if "module" in first_line:
                module = first_line.split()[-1]
                stack.append(f"module: {module}")
        except (OSError, IndexError):
            pass

    # Python
    for py_marker in ("pyproject.toml", "setup.py", "requirements.txt"):
        if (project_dir / py_marker).is_file():
            stack.append("language: python")
            break

    # Docker
    for d in ("docker-compose.yml", "docker-compose.yaml"):
        if (project_dir / d).is_file():
            stack.append("docker: compose")
            break
    if (project_dir / "Dockerfile").is_file():
        stack.append("docker: Dockerfile")

    return stack


def _count_files(project_dir: Path) -> dict[str, int]:
    """Count source files by type, skipping common non-source dirs."""
    counts: dict[str, int] = {}
    extensions = {
        ".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte",
        ".py", ".go", ".rs", ".java", ".kt", ".scala",
        ".css", ".scss", ".less", ".html",
        ".json", ".yaml", ".yml", ".toml",
        ".md", ".mdx",
        ".sql", ".graphql", ".proto",
    }

    for path in project_dir.rglob("*"):
        if not path.is_file():
            continue
        # Skip hidden and build dirs
        parts = path.relative_to(project_dir).parts
        if any(p.startswith(".") or p in SKIP_DIRS for p in parts):
            continue
        ext = path.suffix.lower()
        if ext in extensions:
            counts[ext] = counts.get(ext, 0) + 1

    return dict(sorted(counts.items(), key=lambda x: -x[1]))


def _check_onboarding_helpers(project_dir: Path) -> tuple[list[str], list[str]]:
    """Check for onboarding helper files."""
    missing = []
    suggestions = []

    readme = project_dir / "README.md"
    if not readme.is_file():
        readme_alt = project_dir / "README.rst"
        if not readme_alt.is_file():
            missing.append("README.md — 新人通常第一个看这个，建议补充")

    env_example = project_dir / ".env.example"
    env_sample = project_dir / ".env.sample"
    if not env_example.is_file() and not env_sample.is_file():
        # Check if there are any env references
        suggestions.append(
            "未发现 .env.example — 如果项目需要环境变量，建议创建一个模板文件"
        )

    return missing, suggestions


def analyze(project_dir: Path) -> CheckResult:
    """
    Analyze a project directory for onboarding readiness.

    Args:
        project_dir: Path to project root.

    Returns:
        CheckResult with analysis findings.
    """
    missing: list[str] = []
    suggestions: list[str] = []

    if not project_dir.is_dir():
        return CheckResult(ok=False, missing=[f"目录不存在: {project_dir}"])

    # Detect stack
    stack = _detect_stack(project_dir)
    if not stack:
        missing.append("未检测到项目标识文件（package.json / pom.xml / go.mod / Cargo.toml 等）")

    # Count files
    stats = _count_files(project_dir)
    total = sum(stats.values())
    if total == 0:
        missing.append("目录中未发现源代码文件")
    elif total < 5:
        suggestions.append(f"源文件较少（{total} 个），生成的文档可能偏简略")

    # Check helpers
    helper_missing, helper_suggestions = _check_onboarding_helpers(project_dir)
    missing.extend(helper_missing)
    suggestions.extend(helper_suggestions)

    # Extract project name
    project_name = ""
    pkg = project_dir / "package.json"
    if pkg.is_file():
        try:
            data = json.loads(pkg.read_text(encoding="utf-8"))
            project_name = data.get("name", "")
        except (json.JSONDecodeError, OSError):
            pass
    if not project_name:
        project_name = project_dir.name

    # Additional suggestions
    if not (project_dir / ".github").is_dir():
        suggestions.append("未发现 .github/ 目录 — 如有 CI/CD 需求可补充 GitHub Actions 配置")

    test_dirs = list(project_dir.glob("test*")) + list(project_dir.glob("spec*")) + list(project_dir.glob("__tests__"))
    if not test_dirs:
        suggestions.append("未发现测试目录（tests/ test/ spec/ __tests__/）— 文档中的测试章节将偏简略")

    ok = len(missing) == 0
    return CheckResult(
        ok=ok,
        project_name=project_name,
        detected_stack=stack,
        missing=missing,
        suggestions=suggestions,
        stats=stats,
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Check project readiness for codebase-onboarding-skill."
    )
    parser.add_argument(
        "--path",
        "-p",
        default=".",
        help="Project directory path (default: current directory).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print machine-readable JSON.",
    )
    args = parser.parse_args(argv)

    project_dir = Path(args.path).resolve()
    result = analyze(project_dir)

    if args.json:
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
        return 0

    status = "READY" if result.ok else "NEEDS_INPUT"
    print(f"[{status}] codebase-onboarding-skill input check")
    print(f"  Project: {result.project_name}")
    print(f"  Path:    {project_dir}")

    if result.detected_stack:
        print(f"\n  Detected stack:")
        for item in result.detected_stack:
            print(f"    - {item}")

    if result.stats:
        print(f"\n  Source files: {sum(result.stats.values())} total")
        for ext, count in list(result.stats.items())[:8]:
            print(f"    {ext}: {count}")

    if result.missing:
        print(f"\n  Missing / Issues:")
        for item in result.missing:
            print(f"    - {item}")

    if result.suggestions:
        print(f"\n  Suggestions:")
        for item in result.suggestions:
            print(f"    - {item}")

    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
