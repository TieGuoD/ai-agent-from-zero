"""轻量 Markdown 质量检查：无需第三方依赖，适合提交前运行。"""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
fence_re = re.compile(r"^\s{0,3}(```|~~~)(?:[A-Za-z0-9_+.-]+)?\s*$")

for path in sorted(ROOT.rglob("*.md")):
    if ".git" in path.parts:
        continue
    lines = path.read_text(encoding="utf-8").splitlines()
    open_fence: str | None = None
    open_line = 0
    for line_no, line in enumerate(lines, 1):
        match = fence_re.match(line)
        if not match:
            continue
        marker = match.group(1)
        if open_fence is None:
            open_fence, open_line = marker, line_no
        elif marker == open_fence:
            open_fence = None
    if open_fence is not None:
        errors.append(f"{path.relative_to(ROOT)}: code fence 未闭合（第 {open_line} 行）")
    heading_levels = [len(m.group(1)) for line in lines if (m := re.match(r"^(#+)\s+", line))]
    if heading_levels and heading_levels[0] != 1:
        errors.append(f"{path.relative_to(ROOT)}: 首个标题不是 H1")
    for line_no, line in enumerate(lines, 1):
        if line.startswith("#") and not re.match(r"^#{1,6}\s+", line):
            errors.append(f"{path.relative_to(ROOT)}:{line_no}: 标题缺少空格")

    # 只在正文中检查相对链接，避免把代码示例里的括号误判为 Markdown 链接。
    in_fence: str | None = None
    for line_no, line in enumerate(lines, 1):
        match = fence_re.match(line)
        if match:
            if in_fence is None:
                in_fence = match.group(1)
            elif in_fence == match.group(1):
                in_fence = None
            continue
        if in_fence:
            continue
        for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", line):
            target = target.split("#", 1)[0].strip()
            if not target or re.match(r"^(?:https?|mailto):", target):
                continue
            if not (path.parent / target).resolve().exists():
                errors.append(f"{path.relative_to(ROOT)}:{line_no}: 链接目标不存在：{target}")

if errors:
    print("Markdown 检查失败：")
    print("\n".join(f"- {error}" for error in errors))
    raise SystemExit(1)
print(f"Markdown 检查通过：扫描 {len(list(ROOT.rglob('*.md')))} 个文件")
