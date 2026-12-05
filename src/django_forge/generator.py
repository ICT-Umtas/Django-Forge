"""Render projects and add applications without overwriting existing files."""

from dataclasses import asdict
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import tempfile

from jinja2 import Environment, PackageLoader, StrictUndefined

from .config import ProjectConfig, validate_name

ENV = Environment(
    loader=PackageLoader("django_forge", "templates"),
    undefined=StrictUndefined,
    keep_trailing_newline=True,
    autoescape=False,
)
ENV.filters["pyrepr"] = repr


def render(template: str, context: dict) -> str:
    return ENV.get_template(template).render(**context)


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def make_app(root: Path, name: str, context: dict) -> None:
    app = root / "apps" / name
    app.mkdir(parents=True)
    for directory in ("api", "migrations", "models", "selectors", "serializers", "services", "views"):
        write(app / directory / "__init__.py", "")
    write(app / "__init__.py", "")
    for filename in ("apps.py", "admin.py", "urls.py", "tests.py"):
        write(app / filename, render(f"app/{filename}.j2", {**context, "app_name": name}))
    if name == "core":
        write(app / "api" / "views.py", render("app/health.py.j2", context))
        write(app / "api" / "urls.py", render("app/api_urls.py.j2", context))


def generate(config: ProjectConfig, destination: Path) -> Path:
    config.validate()
    destination = destination.expanduser().absolute()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"Destination already exists: {destination}. Choose another directory.")
    if not destination.parent.is_dir():
        raise ValueError(f"Parent directory does not exist: {destination.parent}")
    context = config.context()
    with tempfile.TemporaryDirectory(prefix=".django-forge-", dir=destination.parent) as temp:
        root = Path(temp) / "project"
        root.mkdir()
        files = {
            "manage.py": "project/manage.py.j2",
            "pyproject.toml": "project/pyproject.toml.j2",
            "requirements.txt": "project/requirements.txt.j2",
            "README.md": "project/README.md.j2",
            ".gitignore": "project/gitignore.j2",
            ".env.example": "project/env.example.j2",
            f"{config.package}/settings/base.py": "project/base.py.j2",
            f"{config.package}/settings/development.py": "project/development.py.j2",
            f"{config.package}/settings/production.py": "project/production.py.j2",
            f"{config.package}/urls.py": "project/urls.py.j2",
            f"{config.package}/wsgi.py": "project/wsgi.py.j2",
            f"{config.package}/asgi.py": "project/asgi.py.j2",
            f"{config.package}/project_apps.py": "project/project_apps.py.j2",
        }
        for target, template in files.items():
            write(root / target, render(template, context))
        for filename in ("apps/__init__.py", "tests/__init__.py",
                         f"{config.package}/__init__.py", f"{config.package}/settings/__init__.py"):
            write(root / filename, "")
        for app in config.apps:
            make_app(root, app, context)
        write(root / ".django-forge.json", json.dumps(asdict(config), indent=2) + "\n")
        if config.env_file:
            env = render("project/env.example.j2", context)
            env = env.replace("DJANGO_SECRET_KEY=change-me", f"DJANGO_SECRET_KEY={secrets.token_urlsafe(48)}")
            write(root / ".env", env)
            os.chmod(root / ".env", 0o600)
        root.rename(destination)
    return destination


def load_config(root: Path) -> ProjectConfig:
    try:
        data = json.loads((root / ".django-forge.json").read_text(encoding="utf-8"))
        config = ProjectConfig(**data)
        config.validate()
        return config
    except (OSError, ValueError, TypeError) as exc:
        raise ValueError(f"Cannot load Django Forge project metadata: {exc}") from exc


def add_app(root: Path, name: str) -> None:
    root = root.resolve()
    config = load_config(root)
    validate_name(name, "Application name")
    if name in config.apps:
        raise ValueError(f"Application {name!r} is already registered.")
    apps_file = root / config.package / "project_apps.py"
    metadata_file = root / ".django-forge.json"
    old_apps = apps_file.read_bytes()
    old_metadata = metadata_file.read_bytes()
    expected = render("project/project_apps.py.j2", config.context()).encode("utf-8")
    if old_apps.replace(b"\r\n", b"\n") != expected:
        raise ValueError("project_apps.py was modified; reconcile it with the metadata before adding an app.")
    config.apps.append(name)
    config.validate()
    target = root / "apps" / name
    if target.exists() or target.is_symlink():
        raise FileExistsError(f"Application path already exists: {target}")
    with tempfile.TemporaryDirectory(prefix=".django-forge-", dir=root) as temp:
        temp_root = Path(temp)
        make_app(temp_root, name, config.context())
        moved = False
        try:
            (temp_root / "apps" / name).rename(target)
            moved = True
            write(apps_file, render("project/project_apps.py.j2", config.context()))
            write(metadata_file, json.dumps(asdict(config), indent=2) + "\n")
        except Exception:
            if moved:
                shutil.rmtree(target)
                apps_file.write_bytes(old_apps)
                metadata_file.write_bytes(old_metadata)
            raise


def install(root: Path, manager: str) -> None:
    if manager == "uv":
        command = ["uv", "sync"]
    else:
        subprocess.run([sys.executable, "-m", "venv", str(root / ".venv")], check=True)
        python = root / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        command = [str(python), "-m", "pip", "install", "-r", "requirements.txt"]
    subprocess.run(command, cwd=root, check=True)
