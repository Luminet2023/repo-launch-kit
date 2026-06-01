"""发布前仓库骨架生成器。"""
from __future__ import annotations

import argparse
from pathlib import Path

TEMPLATES = {
    "python-cli": {
        "README.md": "# {name}\n\n{description}\n\n```bash\npython3 -m {module}.cli --help\n```\n",
        "LICENSE": "MIT License\n",
        ".gitignore": "__pycache__/\n*.pyc\n",
        "src/{module}/__init__.py": "__version__ = '0.1.0'\n",
        "src/{module}/cli.py": "def main():\n    print('hello from {name}')\n\nif __name__ == '__main__':\n    main()\n",
    },
    "static-web": {
        "README.md": "# {name}\n\n{description}\n\nOpen index.html in a browser.\n",
        "LICENSE": "MIT License\n",
        "index.html": "<!doctype html><title>{name}</title><main>{description}</main>\n",
        "styles.css": "body{font-family:system-ui;margin:2rem;}\n",
        "app.js": "console.log('{name}');\n",
    },
}

def module_name(name: str) -> str:
    return name.replace("-", "_")

def render_project(name: str, preset: str, target: Path, description: str, dry_run: bool) -> list[str]:
    if preset not in TEMPLATES:
        raise SystemExit(f"未知 preset: {preset}")
    module = module_name(name)
    written = []
    for raw_path, raw_body in TEMPLATES[preset].items():
        rel = raw_path.format(name=name, module=module)
        body = raw_body.format(name=name, module=module, description=description)
        path = target / rel
        written.append(str(path))
        if dry_run:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            raise SystemExit(f"文件已存在，停止覆盖: {path}")
        path.write_text(body, encoding="utf-8")
    return written

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="生成发布友好的仓库骨架")
    parser.add_argument("name")
    parser.add_argument("--preset", choices=sorted(TEMPLATES), default="python-cli")
    parser.add_argument("--target", default=".")
    parser.add_argument("--description", default="A useful tiny project.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    target = Path(args.target).expanduser().resolve() / args.name
    files = render_project(args.name, args.preset, target, args.description, args.dry_run)
    print("\n".join(files))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
