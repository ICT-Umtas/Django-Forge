"""Command-line interface."""

import ast
import os
from pathlib import Path
import subprocess
import sys
from typing import Optional

import typer
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from . import __version__
from .config import ProjectConfig
from .generator import add_app as generate_app
from .generator import generate, install, load_config

app = typer.Typer(no_args_is_help=True, help="Generate structured Django backend projects.")
console = Console()


def version_callback(value: bool) -> None:
    if value:
        console.print(f"django-forge {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(False, "--version", callback=version_callback, is_eager=True),
) -> None:
    pass


def fail(exc: Exception) -> None:
    console.print(f"[red]Error:[/red] {exc}")
    raise typer.Exit(1)


@app.command()
def create(
    name: Optional[str] = typer.Argument(None, help="Python-compatible project name."),
    directory: Optional[Path] = typer.Option(None, "--directory", "-d", help="Destination directory."),
    package: str = typer.Option("config", help="Django settings package."),
    description: str = typer.Option("A Django backend project."),
    django: str = typer.Option("5.2", help="Django series: 5.2 or 6.0."),
    database: str = typer.Option("sqlite", help="sqlite, postgresql, or mysql."),
    interface: str = typer.Option("wsgi", help="wsgi or asgi."),
    server: str = typer.Option("development", help="development, gunicorn, waitress, uvicorn, or daphne."),
    api: str = typer.Option("drf", help="drf, ninja, native, or none."),
    apps: str = typer.Option("core,authentication,users", help="Comma-separated app names; empty for none."),
    manager: str = typer.Option("pip", help="pip or uv."),
    versioned: bool = typer.Option(True, "--versioned/--unversioned"),
    cors: bool = typer.Option(False, help="Enable django-cors-headers."),
    docs: bool = typer.Option(False, help="Enable DRF OpenAPI documentation."),
    env_file: bool = typer.Option(False, "--env-file", help="Create a local .env with a random secret."),
    skip_install: bool = typer.Option(False, help="Do not install generated project dependencies."),
    no_input: bool = typer.Option(False, help="Use supplied options and defaults without prompting."),
) -> None:
    try:
        if not name:
            if no_input:
                raise ValueError("Provide a project name in non-interactive mode.")
            name = typer.prompt("Project name")
        if not no_input:
            database = typer.prompt("Database (sqlite/postgresql/mysql)", default=database)
            interface = typer.prompt("Interface (wsgi/asgi)", default=interface)
            server = typer.prompt("Server (development/gunicorn/waitress/uvicorn/daphne)", default=server)
            api = typer.prompt("API (drf/ninja/native/none)", default=api)
            apps = typer.prompt("Applications (comma-separated)", default=apps)
            manager = typer.prompt("Dependency manager (pip/uv)", default=manager)
        config = ProjectConfig(
            name=name, package=package, description=description, django=django, database=database,
            interface=interface, server=server, api=api, apps=[a.strip() for a in apps.split(",") if a.strip()],
            manager=manager, versioned=versioned, cors=cors, docs=docs, env_file=env_file,
        )
        destination = directory or Path(name)
        with Progress(SpinnerColumn(), TextColumn("{task.description}"), transient=True) as progress:
            progress.add_task("Generating project...", total=None)
            root = generate(config, destination)
        console.print(f"[green]Generated:[/green] {root}")
        if not skip_install:
            console.print(f"Installing dependencies with {manager}...")
            try:
                install(root, manager)
            except (OSError, subprocess.CalledProcessError) as exc:
                raise RuntimeError(
                    f"Installation failed: {exc}. The generated project remains at {root}; "
                    "see its README to install dependencies and retry."
                ) from exc
        console.print(f"Applications: {', '.join(config.apps) or '(none)'}")
        console.print(f"Database: {database}; interface: {interface}; server: {server}; API: {api}")
        console.print(f"Next: cd {root} and follow README.md")
    except (ValueError, OSError, RuntimeError) as exc:
        fail(exc)


@app.command("add-app")
def add_app(name: str, directory: Path = typer.Option(Path("."), "--directory", "-d")) -> None:
    try:
        generate_app(directory, name)
        console.print(f"[green]Added and registered:[/green] {name}")
    except (ValueError, OSError) as exc:
        fail(exc)


@app.command()
def info(directory: Path = typer.Option(Path("."), "--directory", "-d")) -> None:
    try:
        config = load_config(directory)
    except ValueError as exc:
        fail(exc)
    table = Table(title="Django Forge project")
    table.add_column("Setting")
    table.add_column("Value")
    for key, value in {
        "Project": config.name, "Package": config.package, "Python": sys.version.split()[0],
        "Django series": config.django, "Database": config.database, "Interface": config.interface,
        "Server": config.server, "API": config.api, "Applications": ", ".join(config.apps),
    }.items():
        table.add_row(key, value)
    console.print(table)


@app.command("list-templates")
def list_templates() -> None:
    console.print("backend (v1): Django 5.2 / 6.0, Python 3.11+ (6.0: 3.12+)")


@app.command()
def validate(
    directory: Path = typer.Option(Path("."), "--directory", "-d"),
    deploy: bool = typer.Option(False, help="Also run Django's production deployment checks."),
) -> None:
    root = directory.resolve()
    try:
        config = load_config(root)
        required = [
            "manage.py", "pyproject.toml", ".env.example", f"{config.package}/urls.py",
            f"{config.package}/settings/base.py", f"{config.package}/settings/development.py",
            f"{config.package}/settings/production.py", f"{config.package}/{config.interface}.py",
        ]
        required += [
            f"apps/{name}/{folder}/__init__.py"
            for name in config.apps
            for folder in ("api", "migrations", "models", "selectors", "serializers", "services", "views")
        ]
        missing = [path for path in required if not (root / path).is_file()]
        if missing:
            raise ValueError("Missing files: " + ", ".join(missing))
        tree = ast.parse((root / config.package / "project_apps.py").read_text(encoding="utf-8"))
        registered = next(
            ast.literal_eval(node.value)
            for node in tree.body
            if isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "PROJECT_APPS" for target in node.targets)
        )
        if registered != [f"apps.{name}" for name in config.apps]:
            raise ValueError("Application registration differs from .django-forge.json.")
        if config.database != "sqlite" and not (root / ".env").exists():
            console.print("[yellow]Warning:[/yellow] Configure database variables in .env or the environment.")
        python = root / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        if not python.is_file():
            raise ValueError("Project environment not found. Install dependencies as described in README.md.")
        env = os.environ.copy()
        env["DJANGO_SETTINGS_MODULE"] = (
            f"{config.package}.settings.production" if deploy else f"{config.package}.settings.development"
        )
        if config.database != "sqlite":
            script = (
                "from django.conf import settings; "
                "db = settings.DATABASES['default']; "
                "missing = [key for key in ('NAME', 'USER', 'HOST', 'PORT') if not db.get(key)]; "
                "port = str(db.get('PORT', '')); "
                "invalid = bool(port) and (not port.isdigit() or not 1 <= int(port) <= 65535); "
                "print('Database configuration: ' + "
                "(', '.join('missing ' + key for key in missing) or 'complete') + "
                "('; invalid PORT' if invalid else '')); "
                "raise SystemExit(1 if missing or invalid else 0)"
            )
            result = subprocess.run([str(python), "-c", script], cwd=root, env=env)
            if result.returncode:
                raise ValueError("Database configuration is incomplete or invalid; check the output above.")
        command = [str(python), "manage.py", "check"]
        if deploy:
            command.append("--deploy")
        result = subprocess.run(command, cwd=root, env=env)
        if result.returncode:
            raise ValueError("Django checks failed; check the output above.")
        console.print("[green]Project structure and Django checks passed.[/green]")
    except (ValueError, OSError, SyntaxError, StopIteration) as exc:
        fail(exc)
