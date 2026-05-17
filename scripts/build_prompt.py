#!/usr/bin/env python3
"""
Build a consolidated prompt for generating onboarding documentation.

Reads fields from CLI flags or a JSON file and prints UTF-8 Markdown
for agent consumption.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ILLEGAL_NAME_CHARS = {"/", "\\", ":", "*", "?", '"', "<", ">", "|"}


def _escape_md(text: str) -> str:
    """Avoid accidental markdown break when embedding user text."""
    return text.replace("```", "``​`")


def _validate_project_name(name: str) -> str:
    """
    Validate filename-safe project name used in output filenames.
    """
    cleaned = name.strip()
    if not cleaned:
        return ""
    if cleaned in {".", ".."}:
        raise ValueError("project name cannot be '.' or '..'.")
    if any(ch in cleaned for ch in ILLEGAL_NAME_CHARS):
        chars = "".join(sorted(ILLEGAL_NAME_CHARS))
        raise ValueError(f"project name contains illegal path chars. disallowed: {chars}")
    if len(cleaned) > 24:
        raise ValueError("project name is too long (max 24 characters).")
    return cleaned


def build_prompt(
    project_name: str | None,
    project_path: str,
    background: str | None,
    focus: str | None,
    exclude_dirs: list[str] | None,
    extra: str | None,
) -> str:
    """
    Compose the master prompt for the onboarding agent.

    Args:
        project_name: Optional short name for output filenames.
        project_path: Path to the project root.
        background: Optional project background info.
        focus: Optional focus area (frontend/backend/fullstack/AI).
        exclude_dirs: Optional directories to skip.
        extra: Optional free-form notes.

    Returns:
        Markdown string to paste into a chat or pipe to an LLM.
    """
    lines: list[str] = [
        "请严格按 `codebase-onboarding-skill` 执行：在**项目根目录**写入两个文件：",
        "`快速上手-{项目名}.md` 与 `架构详解-{项目名}.md`。",
        "",
        "## 已确认输入",
        "",
        "### 项目名称（用于文件名）",
        "",
    ]
    if project_name and project_name.strip():
        lines.append(project_name.strip())
    else:
        lines.append("_（未提供，请从项目配置文件或目录名自动提取）_")
    lines.append("")

    lines.extend([
        "### 项目路径",
        "",
        f"`{project_path}`",
        "",
        "### 项目背景（可选）",
        "",
    ])
    if background and background.strip():
        lines.append("```text")
        lines.append(_escape_md(background.strip()))
        lines.append("```")
    else:
        lines.append("_（未提供，请从代码库自动推断）_")
    lines.append("")

    lines.extend([
        "### 关注方向（可选）",
        "",
    ])
    if focus and focus.strip():
        lines.append(focus.strip())
    else:
        lines.append("_（未指定，默认全栈扫描）_")
    lines.append("")

    if exclude_dirs:
        lines.extend([
            "### 排除目录",
            "",
            ", ".join(f"`{d}`" for d in exclude_dirs),
            "",
        ])

    if extra and extra.strip():
        lines.extend([
            "### 补充说明",
            "",
            extra.strip(),
            "",
        ])

    lines.extend([
        "## 输出要求（摘要）",
        "",
        "- 快速上手：项目一句话介绍、技术栈速览、5 分钟跑起来、目录结构（带职责注释）、核心模块、开发流程速查、常见坑点 FAQ、下一步指引。",
        "- 架构详解：Mermaid 架构全景图、分层说明、核心模块深度分析（≥3 个）、数据流与状态管理、关键设计决策（≥3 个）、代码阅读路径（3 条）、外部依赖清单、测试架构、部署运维、已知技术债务。",
        "- 所有文件路径使用**仓库相对路径**。",
        "- 不含空话，每个结论需有代码证据。",
        "",
    ])
    return "\n".join(lines)


def _load_json(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("JSON root must be an object")
    return data


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Build consolidated prompt for codebase-onboarding-skill."
    )
    parser.add_argument(
        "--project-name",
        "-n",
        default="",
        help="Short name for output filenames.",
    )
    parser.add_argument(
        "--path",
        "-p",
        default=".",
        help="Project directory path (default: current directory).",
    )
    parser.add_argument(
        "--background",
        "-b",
        default="",
        help="Project background info.",
    )
    parser.add_argument(
        "--focus",
        "-f",
        default="",
        help="Focus area: frontend / backend / fullstack / AI.",
    )
    parser.add_argument(
        "--exclude",
        default="",
        help="Comma-separated directories to exclude.",
    )
    parser.add_argument(
        "--extra",
        default="",
        help="Additional notes.",
    )
    parser.add_argument(
        "--json-file",
        help="Path to JSON with keys: project_name?, path?, background?, focus?, exclude_dirs?, extra?.",
    )
    args = parser.parse_args(argv)

    project_name = args.project_name or ""
    project_path = args.path or "."
    background = args.background or ""
    focus = args.focus or ""
    exclude_str = args.exclude or ""
    extra = args.extra or ""

    if args.json_file:
        try:
            payload = _load_json(Path(args.json_file))
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            print(f"Error loading JSON: {exc}", file=sys.stderr)
            return 1
        project_name = str(payload.get("project_name", payload.get("name", ""))).strip()
        project_path = str(payload.get("path", payload.get("project_path", "."))).strip()
        background = str(payload.get("background", "")).strip()
        focus = str(payload.get("focus", payload.get("role", ""))).strip()
        exclude_val = payload.get("exclude_dirs", payload.get("exclude", ""))
        if isinstance(exclude_val, list):
            exclude_str = ",".join(str(d) for d in exclude_val)
        else:
            exclude_str = str(exclude_val).strip()
        extra = str(payload.get("extra", "")).strip()

    try:
        project_name = _validate_project_name(project_name)
    except ValueError as exc:
        print(f"Error: invalid --project-name: {exc}", file=sys.stderr)
        return 1

    exclude_dirs = [d.strip() for d in exclude_str.split(",") if d.strip()] if exclude_str else None

    prompt = build_prompt(
        project_name or None,
        project_path,
        background or None,
        focus or None,
        exclude_dirs,
        extra or None,
    )
    sys.stdout.write(prompt)
    if not prompt.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
