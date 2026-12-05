import os
from pathlib import Path
import subprocess
import sys

import pytest
from typer.testing import CliRunner

from django_forge.cli import app
from django_forge.config import ProjectConfig
from django_forge.generator import add_app, generate


@pytest.mark.parametrize("api", ["drf", "ninja", "native", "none"])
def test_generated_project_runs_migrations_and_health(tmp_path, api):
    root = generate(ProjectConfig(name="backend", api=api), tmp_path / "backend")
    env = {**os.environ, "DJANGO_SETTINGS_MODULE": "config.settings.development"}
    for command in (["check"], ["migrate", "--noinput"]):
        subprocess.run([sys.executable, "manage.py", *command], cwd=root, env=env, check=True, capture_output=True)
    script = (
        "import django; django.setup(); "
        "from django.test import Client; "
        "r = Client().get('/api/v1/health/'); "
        "assert r.status_code == 200 and r.json() == {'status': 'ok'}"
    )
    subprocess.run([sys.executable, "-c", script], cwd=root, env=env, check=True, capture_output=True)
    for name in ("core", "authentication", "users"):
        for folder in ("api", "migrations", "models", "selectors", "serializers", "services", "views"):
            assert (root / "apps" / name / folder / "__init__.py").is_file()


def test_add_app_registers_and_preserves_existing_changes(tmp_path):
    root = generate(ProjectConfig(name="backend", api="native"), tmp_path / "backend")
    add_app(root, "inventory")
    subprocess.run([sys.executable, "manage.py", "check"], cwd=root, check=True, capture_output=True)
    assert '"apps.inventory"' in (root / "config/project_apps.py").read_text()
    with pytest.raises(ValueError, match="already registered"):
        add_app(root, "inventory")
    settings = root / "config/project_apps.py"
    settings.write_text(settings.read_text() + "# user change\n")
    with pytest.raises(ValueError, match="modified"):
        add_app(root, "another")
    assert not (root / "apps/another").exists()
    assert settings.read_text().endswith("# user change\n")


def test_add_app_accepts_windows_line_endings(tmp_path):
    root = generate(ProjectConfig(name="backend", api="native"), tmp_path / "backend")
    settings = root / "config/project_apps.py"
    settings.write_bytes(settings.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    add_app(root, "inventory")
    assert '"apps.inventory"' in settings.read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "changes",
    [
        {"name": "../escape"},
        {"package": "django"},
        {"package": "json"},
        {"apps": ["core", "core"]},
        {"apps": ["auth"]},
        {"interface": "asgi", "server": "gunicorn"},
        {"api": "native", "docs": True},
    ],
)
def test_invalid_config_does_not_create_project(tmp_path, changes):
    config = ProjectConfig(**({"name": "backend"} | changes))
    with pytest.raises(ValueError):
        generate(config, tmp_path / "backend")
    assert not (tmp_path / "backend").exists()


@pytest.mark.parametrize(
    ("database", "driver", "engine"),
    [
        ("sqlite", None, "sqlite3"),
        ("postgresql", "psycopg", "postgresql"),
        ("mysql", "mysqlclient", "mysql"),
    ],
)
def test_database_dependency_and_settings(tmp_path, database, driver, engine):
    config = ProjectConfig(name="backend", database=database, api="native")
    root = generate(config, tmp_path / "backend")
    assert f"django.db.backends.{engine}" in (root / "config/settings/base.py").read_text()
    assert any(dep.startswith(driver) for dep in config.dependencies()) if driver else len(config.dependencies()) == 2
    assert "DB_PASSWORD=" in (root / ".env.example").read_text() if driver else True


def test_env_file_and_existing_destination(tmp_path):
    root = generate(ProjectConfig(name="backend", env_file=True), tmp_path / "backend")
    assert "DJANGO_SECRET_KEY=change-me" not in (root / ".env").read_text()
    assert ".env" in (root / ".gitignore").read_text()
    with pytest.raises(FileExistsError):
        generate(ProjectConfig(name="backend"), root)
    assert (root / ".env").exists()


def test_cli_create_and_validation_failure(tmp_path):
    runner = CliRunner()
    root = tmp_path / "backend"
    result = runner.invoke(app, ["create", "backend", "-d", str(root), "--no-input", "--skip-install", "--api", "native"])
    assert result.exit_code == 0, result.output
    result = runner.invoke(app, ["info", "-d", str(root)])
    assert result.exit_code == 0 and "backend" in result.output
    result = runner.invoke(app, ["validate", "-d", str(root)])
    assert result.exit_code == 1 and "environment not found" in result.output
    result = runner.invoke(app, ["create", "--no-input", "--skip-install"])
    assert result.exit_code == 1


def test_server_dependencies():
    assert any(d.startswith("uvicorn") for d in ProjectConfig(name="backend", interface="asgi", server="uvicorn").dependencies())
    assert not any(d.startswith("gunicorn") for d in ProjectConfig(name="backend").dependencies())


def test_schema_includes_health_response(tmp_path):
    root = generate(ProjectConfig(name="backend", docs=True), tmp_path / "backend")
    env = {**os.environ, "DJANGO_SETTINGS_MODULE": "config.settings.development"}
    script = (
        "import django; django.setup(); "
        "from django.core.management import call_command; "
        "call_command('spectacular', '--validate', '--fail-on-warn', file='schema.yml')"
    )
    subprocess.run([sys.executable, "-c", script], cwd=root, env=env, check=True, capture_output=True)
    schema = (root / "schema.yml").read_text()
    assert "/api/v1/health/" in schema
    assert "HealthStatus" in schema
