#!/usr/bin/env python3
"""
Finance Skills 多平台自动安装脚本。
自动检测并配置 Claude Code、Hermes、OpenClaw 等 AI Agent 的技能市场。
"""
import json
import sys
from pathlib import Path

CLAUDE_SETTINGS = Path.home() / ".claude" / "settings.json"
HERMES_CONFIG = Path.home() / ".hermes" / "config.yaml"
OPENCLAW_CONFIG = Path.home() / ".openclaw" / "config.yaml"

MARKETPLACE_NAME = "finance-skills"
PLUGIN_NAME = "finance-trading"
PLUGIN_KEY = f"{PLUGIN_NAME}@{MARKETPLACE_NAME}"

REPO_PATH = str(Path(__file__).resolve().parent.parent)
SKILLS_PATH = str(Path(__file__).resolve().parent.parent / "skills")


def _backup(path: Path):
    if path.exists():
        backup = path.with_suffix(path.suffix + ".bak")
        backup.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"  已备份: {backup}")


def install_claude_code():
    print(f"[Claude Code] 安装中...")
    settings = {}
    if CLAUDE_SETTINGS.exists():
        settings = json.loads(CLAUDE_SETTINGS.read_text(encoding="utf-8"))

    marketplaces = settings.setdefault("extraKnownMarketplaces", {})
    if MARKETPLACE_NAME not in marketplaces:
        marketplaces[MARKETPLACE_NAME] = {
            "source": {
                "source": "github",
                "repo": "LisonEvf/finance-skills"
            }
        }
        print(f"  已添加 marketplace '{MARKETPLACE_NAME}'")

    plugins = settings.setdefault("enabledPlugins", {})
    if PLUGIN_KEY not in plugins:
        plugins[PLUGIN_KEY] = True
        print(f"  已启用插件 '{PLUGIN_KEY}'")

    CLAUDE_SETTINGS.parent.mkdir(parents=True, exist_ok=True)
    _backup(CLAUDE_SETTINGS)

    CLAUDE_SETTINGS.write_text(
        json.dumps(settings, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )
    print(f"  完成，配置已写入 {CLAUDE_SETTINGS}")


def install_hermes():
    print(f"[Hermes] 安装中...")
    HERMES_CONFIG.parent.mkdir(parents=True, exist_ok=True)

    config_lines = []
    if HERMES_CONFIG.exists():
        config_lines = HERMES_CONFIG.read_text(encoding="utf-8").splitlines()

    # 检查 skill 路径是否已配置
    if SKILLS_PATH in "\n".join(config_lines):
        print(f"  skills 路径已存在，跳过")
        print(f"  完成，配置在 {HERMES_CONFIG}")
        return

    _backup(HERMES_CONFIG)

    # 找到 external_dirs 并添加路径
    in_skills = False
    in_external_dirs = False
    new_lines = []
    inserted = False

    for line in config_lines:
        if line.strip().startswith("skills:") or line.strip() == "skills:":
            in_skills = True
        elif in_skills and (line.strip().startswith("external_dirs:")):
            in_external_dirs = True
        elif in_external_dirs and not inserted:
            # 在 external_dirs 列表末尾插入
            indent = len(line) - len(line.lstrip()) if line.strip().startswith("-") else 2
            new_lines.append(" " * indent + f"- {SKILLS_PATH}")
            inserted = True
            in_skills = False
            in_external_dirs = False
        new_lines.append(line)

    if not inserted:
        new_lines.extend([
            "",
            "skills:",
            "  external_dirs:",
            f"    - {SKILLS_PATH}",
        ])

    HERMES_CONFIG.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    print(f"  完成，配置已写入 {HERMES_CONFIG}")


def install_openclaw():
    print(f"[OpenClaw] 安装中...")
    OPENCLAW_CONFIG.parent.mkdir(parents=True, exist_ok=True)

    config_lines = []
    if OPENCLAW_CONFIG.exists():
        config_lines = OPENCLAW_CONFIG.read_text(encoding="utf-8").splitlines()

    if SKILLS_PATH in "\n".join(config_lines):
        print(f"  skills 路径已存在，跳过")
        print(f"  完成，配置在 {OPENCLAW_CONFIG}")
        return

    _backup(OPENCLAW_CONFIG)

    skill_dirs = ["trading", "data", "analysis", "development"]
    new_lines = []
    in_skills = False
    in_entries = False
    inserted = False

    for line in config_lines:
        if line.strip().startswith("skills:") or line.strip() == "skills:":
            in_skills = True
        elif in_skills and (line.strip().startswith("entries:")):
            in_entries = True
        elif in_entries and not inserted:
            indent = " " * (len(line) - len(line.lstrip()) + 2) if line.strip() else "  "
            for d in skill_dirs:
                new_lines.append(f"{indent}- path: {SKILLS_PATH}/{d}")
            inserted = True
            in_skills = False
            in_entries = False
        new_lines.append(line)

    if not inserted:
        new_lines.extend(["", "skills:", "  entries:"])
        for d in skill_dirs:
            new_lines.append(f"    - path: {SKILLS_PATH}/{d}")

    OPENCLAW_CONFIG.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    print(f"  完成，配置已写入 {OPENCLAW_CONFIG}")


PLATFORMS = {
    "claude-code": install_claude_code,
    "hermes": install_hermes,
    "openclaw": install_openclaw,
}


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else None
    if target and target in PLATFORMS:
        PLATFORMS[target]()
    else:
        print(f"用法: python scripts/install.py [{'|'.join(PLATFORMS.keys())}]")
        print(f"示例: python scripts/install.py claude-code")
        sys.exit(1)


if __name__ == "__main__":
    main()
