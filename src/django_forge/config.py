"""Configuration and validation for generated projects."""

from dataclasses import asdict, dataclass, field
import keyword
import re
import sys


def validate_name(name: str, kind: str) -> None:
    if not name.isidentifier() or keyword.iskeyword(name) or not name.isascii():
        raise ValueError(f"{kind} must be an ASCII Python identifier and not a keyword: {name!r}")


@dataclass
class ProjectConfig:
    name: str
    package: str = "config"
    description: str = "A Django backend project."
    django: str = "5.2"
    database: str = "sqlite"
    interface: str = "wsgi"
    server: str = "development"
    api: str = "drf"
    versioned: bool = True
    apps: list[str] = field(default_factory=lambda: ["core", "authentication", "users"])
    manager: str = "pip"
    cors: bool = False
    docs: bool = False
    env_file: bool = False

    def validate(self) -> None:
        validate_name(self.name, "Project name")
        validate_name(self.package, "Project package")
        if self.package in sys.stdlib_module_names or self.package in {
            "apps", "tests", "django", "dotenv", "rest_framework", "ninja", "corsheaders",
            "drf_spectacular",
        }:
            raise ValueError(f"Project package {self.package!r} conflicts with a project dependency.")
        if self.django not in {"5.2", "6.0"}:
            raise ValueError("Django version must be 5.2 or 6.0.")
        if self.django == "6.0" and sys.version_info < (3, 12):
            raise ValueError("Django 6.0 requires Python 3.12 or newer.")
        if self.database not in {"sqlite", "postgresql", "mysql"}:
            raise ValueError("Database must be sqlite, postgresql, or mysql.")
        if self.interface not in {"wsgi", "asgi"}:
            raise ValueError("Interface must be wsgi or asgi.")
        allowed_servers = {
            "wsgi": {"development", "gunicorn", "waitress"},
            "asgi": {"development", "uvicorn", "daphne"},
        }
        if self.server not in allowed_servers[self.interface]:
            raise ValueError(f"Server {self.server!r} is incompatible with {self.interface}.")
        if self.api not in {"drf", "ninja", "native", "none"}:
            raise ValueError("API must be drf, ninja, native, or none.")
        if self.manager not in {"pip", "uv"}:
            raise ValueError("Dependency manager must be pip or uv.")
        if self.docs and self.api != "drf":
            raise ValueError("OpenAPI documentation option requires DRF.")
        if len(set(self.apps)) != len(self.apps):
            raise ValueError("Application names must be unique.")
        for name in self.apps:
            validate_name(name, "Application name")
            if name in {"admin", "auth", "contenttypes", "sessions", "messages", "staticfiles"}:
                raise ValueError(f"Application name {name!r} conflicts with a Django app label.")

    def dependencies(self) -> list[str]:
        django_upper = "5.3" if self.django == "5.2" else "6.1"
        deps = [f"Django>={self.django},<{django_upper}", "python-dotenv>=1,<2"]
        if self.database == "postgresql":
            deps.append("psycopg[binary]>=3.1,<4")
        elif self.database == "mysql":
            deps.append("mysqlclient>=2.2,<3")
        if self.api == "drf":
            deps.append("djangorestframework>=3.16,<4")
        elif self.api == "ninja":
            deps.append("django-ninja>=1.4,<2")
        server_packages = {
            "gunicorn": "gunicorn>=23,<24",
            "waitress": "waitress>=3,<4",
            "uvicorn": "uvicorn>=0.34,<1",
            "daphne": "daphne>=4.1,<5",
        }
        if self.server in server_packages:
            deps.append(server_packages[self.server])
        if self.cors:
            deps.append("django-cors-headers>=4.7,<5")
        if self.docs:
            deps.append("drf-spectacular>=0.28,<1")
        return deps

    def context(self) -> dict:
        data = asdict(self)
        data["dependencies"] = self.dependencies()
        data["python_required"] = ">=3.12" if self.django == "6.0" else ">=3.11"
        data["distribution_name"] = re.sub(r"[-_.]+", "-", self.name).lower()
        return data
