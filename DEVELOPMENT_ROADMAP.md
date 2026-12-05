# Django Forge — Development Roadmap

> **Build your Django backend, your way.**

Django Forge is an extensible CLI tool for generating structured Django backend projects with configurable databases, application runtimes, Django applications, and development environments.

Dikembangkan oleh **Unit ICT & Laboratorium — Universitas Muhammadiyah Tasikmalaya** sebagai proyek Open Source untuk membantu developer memulai pengembangan Django Backend dengan lebih cepat, konsisten, dan terstruktur.

---

## Status implementasi

Implementasi awal menyediakan generator backend, lima perintah CLI, template
Django dan struktur package aplikasi yang mengikuti Umtas-SI-PKL, serta pengujian
integrasi dasar. Daftar di bawah tetap menjadi roadmap, bukan klaim bahwa semua
butir telah selesai. Fitur lanjutan pada bagian 12 tetap di luar cakupan awal.
Penerbitan PyPI, rilis resmi, pilihan lisensi, dan pengujian database eksternal
masih perlu dikerjakan sebelum seluruh kriteria rilis MVP dapat dipenuhi.

---

# 1. Project Overview

## 1.1. Project Description

Django Forge merupakan CLI-based Django Project Generator yang dirancang untuk mengotomatisasi proses instalasi, konfigurasi, dan pembuatan struktur awal proyek Django.

Tujuan utamanya adalah mengurangi pekerjaan konfigurasi berulang ketika developer memulai proyek Django baru.

Django Forge tidak bertujuan menggantikan Django maupun membuat framework baru. Seluruh hasil generator harus tetap menggunakan standar dan ekosistem resmi Django.

## 1.2. Main Objectives

- [ ] Mempermudah proses inisialisasi proyek Django.
- [ ] Menghasilkan struktur folder dan file yang konsisten.
- [ ] Menyediakan konfigurasi database yang fleksibel.
- [ ] Menyediakan pilihan WSGI dan ASGI.
- [ ] Menyediakan pilihan application server.
- [ ] Menghasilkan Django Applications sesuai kebutuhan developer.
- [ ] Menyediakan konfigurasi environment variables.
- [ ] Menghasilkan proyek Backend API tanpa ketergantungan pada frontend.
- [ ] Memastikan hasil generator dapat dikembangkan secara independen tanpa Django Forge.

## 1.3. Development Philosophy

Django Forge dikembangkan berdasarkan prinsip berikut:

1. **Backend First:** Berfokus pada pengembangan Backend dan REST API.
2. **Simplicity:** Menghasilkan struktur yang sederhana dan mudah dipahami.
3. **Configurability:** Developer memiliki kendali atas konfigurasi proyek.
4. **Django Standard:** Tidak mengubah fundamental maupun cara kerja Django.
5. **Minimal Dependencies:** Hanya memasang dependency yang dibutuhkan.
6. **Maintainability:** Struktur proyek harus mudah dikembangkan dan dipelihara.
7. **Cross Platform:** Mendukung Windows, Linux, dan macOS.
8. **No Vendor Lock-in:** Proyek hasil generator tidak bergantung pada Django Forge.

---

# 2. Technology Stack

## 2.1. Core Technologies

- [ ] Python — Main Programming Language.
- [ ] Typer — CLI Framework.
- [ ] Rich — Terminal UI, formatting, tables, dan progress display.
- [ ] Jinja2 — Template Engine.
- [ ] pytest — Testing Framework.
- [ ] uv — Dependency dan Development Environment Management.

## 2.2. Optional Technologies

- [ ] Questionary — Interactive CLI Prompts jika diperlukan.
- [ ] PyYAML — YAML Configuration Support jika diperlukan.
- [ ] tomllib / tomli — TOML Configuration Reader.
- [ ] Ruff — Linting dan Formatting.
- [ ] Hatchling atau uv_build — Python Package Build Backend.

## 2.3. Generated Project Dependencies

Dependency berikut hanya dipasang berdasarkan pilihan developer.

| Dependency | Function |
|---|---|
| Django | Main Backend Framework |
| djangorestframework | REST API Framework |
| psycopg | PostgreSQL Database Driver |
| mysqlclient | MySQL Database Driver |
| uvicorn | ASGI Server |
| gunicorn | WSGI / Production Server |
| django-cors-headers | CORS Configuration |
| django-filter | API Filtering |
| drf-spectacular | OpenAPI Documentation |
| python-dotenv | Environment Variables |

Catatan: Dependency harus diperiksa kompatibilitas versinya sebelum dimasukkan ke template resmi.

---

# 3. CLI Commands

Django Forge harus memiliki command-line interface yang konsisten.

## 3.1. Main Commands

- [ ] `django-forge create`
  - Membuat proyek Django baru.
  - Menjalankan interactive project configuration.
  - Menghasilkan struktur folder dan file.
  - Memasang dependency yang dipilih.

- [ ] `django-forge add-app`
  - Membuat Django Application baru.
  - Menghasilkan struktur dasar application.
  - Mendaftarkan application ke konfigurasi Django.

- [ ] `django-forge validate`
  - Memeriksa struktur proyek.
  - Memeriksa konfigurasi environment.
  - Memeriksa dependency dan application registration.
  - Menampilkan kesalahan konfigurasi.

- [ ] `django-forge info`
  - Menampilkan informasi proyek.
  - Menampilkan versi Django dan Python.
  - Menampilkan konfigurasi database dan runtime jika tersedia.

- [ ] `django-forge list-templates`
  - Menampilkan template yang tersedia.
  - Menampilkan informasi template dan kompatibilitasnya.

## 3.2. CLI Requirements

- [ ] Memiliki help command.
- [ ] Memiliki version command.
- [ ] Memiliki error handling yang informatif.
- [ ] Mendukung argument dan option CLI.
- [ ] Mendukung interactive dan non-interactive mode.
- [ ] Memiliki confirmation sebelum menimpa file.
- [ ] Memiliki progress indicator ketika membuat proyek.
- [ ] Menampilkan generation summary setelah proses selesai.

---

# 4. Project Creation Wizard

Fitur utama Django Forge adalah interactive project creation wizard.

## 4.1. Basic Project Configuration

- [ ] Project Name.
- [ ] Project Directory.
- [ ] Python Version Compatibility.
- [ ] Django Version Selection.
- [ ] Dependency Manager Selection.
- [ ] Project Description.
- [ ] Project Package Name.

Validasi:

- [ ] Memastikan nama proyek valid.
- [ ] Memastikan direktori tujuan tersedia.
- [ ] Mencegah penimpaan proyek tanpa konfirmasi.
- [ ] Memastikan versi Python kompatibel dengan Django yang dipilih.

## 4.2. Database Configuration

Database yang didukung:

- [ ] SQLite.
- [ ] PostgreSQL.
- [ ] MySQL / MariaDB.

Konfigurasi database:

- [ ] Database Engine.
- [ ] Database Name.
- [ ] Database Host.
- [ ] Database Port.
- [ ] Database Username.
- [ ] Database Password.
- [ ] Environment Variable Configuration.

Additional Features:

- [ ] Generate `.env.example`.
- [ ] Generate `.env` jika diminta.
- [ ] Generate database configuration.
- [ ] Memisahkan database configuration dari business logic.
- [ ] Menyediakan konfigurasi SQLite sebagai default.
- [ ] Memvalidasi kelengkapan konfigurasi database.

Security Requirements:

- [ ] Tidak menampilkan password database pada terminal.
- [ ] Tidak memasukkan credential ke Git.
- [ ] Memastikan `.env` masuk ke `.gitignore`.
- [ ] Tidak menyimpan credential dalam template yang dibagikan.

## 4.3. Application Runtime Configuration

Pilihan interface:

- [ ] WSGI.
- [ ] ASGI.

WSGI Server:

- [ ] Gunicorn.
- [ ] Waitress.
- [ ] Django Development Server.

ASGI Server:

- [ ] Uvicorn.
- [ ] Daphne.
- [ ] Django Development Server untuk kebutuhan development ASGI.

Runtime Requirements:

- [ ] Generate `wsgi.py`.
- [ ] Generate `asgi.py`.
- [ ] Generate runtime configuration.
- [ ] Generate development run commands.
- [ ] Generate production run commands.
- [ ] Memastikan dependency runtime hanya dipasang sesuai pilihan.

Catatan: `runserver` merupakan development server, bukan pilihan production server.

## 4.4. API Framework Configuration

Pilihan:

- [ ] Django REST Framework.
- [ ] Django Ninja.
- [ ] Django Native Views.
- [ ] Skip API Framework.

Requirements:

- [ ] Mengatur dependency berdasarkan pilihan.
- [ ] Menghasilkan konfigurasi API.
- [ ] Menghasilkan URL routing.
- [ ] Menghasilkan API versioning structure jika dipilih.
- [ ] Menyediakan endpoint health check.

## 4.5. Django Applications Configuration

Default Applications:

- [ ] Core.
- [ ] Authentication.
- [ ] Users.

Optional Applications:

- [ ] Organizations.
- [ ] Notifications.
- [ ] Audit Logs.
- [ ] Custom Applications.

Requirements:

- [ ] Memungkinkan developer memilih aplikasi.
- [ ] Memungkinkan developer menambahkan custom application.
- [ ] Memastikan nama application valid.
- [ ] Menghasilkan struktur application.
- [ ] Mendaftarkan application ke `INSTALLED_APPS`.
- [ ] Menghasilkan URL configuration jika diperlukan.
- [ ] Menghindari duplikasi application registration.

---

# 5. Generated Django Project Structure

Django Forge harus menghasilkan struktur proyek yang sederhana dan konsisten.

Contoh struktur hasil generator:

```text
my_backend/
│
├── apps/
│   ├── core/
│   │   ├── migrations/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── views.py
│   │   │       ├── serializers.py
│   │   │       └── urls.py
│   │   ├── models.py
│   │   ├── services.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   └── tests.py
│   │
│   ├── authentication/
│   └── users/
│
├── config/
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   │
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── manage.py
├── pyproject.toml
└── README.md
```

## 5.1. Core Structure

- [ ] Generate root project directory.
- [ ] Generate `manage.py`.
- [ ] Generate `config/`.
- [ ] Generate `apps/`.
- [ ] Generate `tests/`.
- [ ] Generate `pyproject.toml`.
- [ ] Generate `.gitignore`.
- [ ] Generate `.env.example`.
- [ ] Generate `README.md`.

## 5.2. Settings Management

- [ ] Separate Base Settings.
- [ ] Separate Development Settings.
- [ ] Separate Production Settings.
- [ ] Configure `DJANGO_SETTINGS_MODULE`.
- [ ] Configure environment variables.
- [ ] Configure database.
- [ ] Configure installed applications.
- [ ] Configure middleware.
- [ ] Configure allowed hosts.
- [ ] Configure CORS jika dipilih.
- [ ] Configure logging.
- [ ] Configure timezone.
- [ ] Configure static files.
- [ ] Configure security settings.

## 5.3. API Structure

- [ ] Generate API directory.
- [ ] Generate API versioning.
- [ ] Generate URL routing.
- [ ] Generate views.
- [ ] Generate serializers jika menggunakan DRF.
- [ ] Generate API response examples.
- [ ] Generate health check endpoint.
- [ ] Generate API documentation configuration jika dipilih.

## 5.4. Application Structure

Setiap Django Application harus memiliki struktur yang konsisten.

- [ ] `apps.py`.
- [ ] `models.py`.
- [ ] `admin.py`.
- [ ] `services.py` jika dipilih.
- [ ] `selectors.py` jika dipilih.
- [ ] `urls.py`.
- [ ] `tests.py` atau `tests/`.
- [ ] `migrations/`.
- [ ] `api/` jika aplikasi menyediakan API.

Catatan: Services dan Selectors merupakan pola organisasi kode opsional, bukan kewajiban Django.

---

# 6. Generator Engine

Generator Engine merupakan komponen utama yang bertanggung jawab menghasilkan file dan folder proyek.

## 6.1. Template Management

- [ ] Menggunakan Jinja2 sebagai template engine.
- [ ] Memisahkan template berdasarkan kategori.
- [ ] Memisahkan template berdasarkan versi.
- [ ] Memiliki template untuk konfigurasi Django.
- [ ] Memiliki template untuk Django Applications.
- [ ] Memiliki template untuk environment configuration.
- [ ] Memiliki template untuk dependency configuration.
- [ ] Memiliki template untuk README.
- [ ] Memiliki template metadata.

## 6.2. File Generation

- [ ] Generate directory.
- [ ] Generate file.
- [ ] Render Jinja2 templates.
- [ ] Replace template variables.
- [ ] Handle existing files.
- [ ] Handle invalid paths.
- [ ] Handle permission errors.
- [ ] Support cross-platform paths.
- [ ] Provide generation summary.

## 6.3. Generation Safety

- [ ] Tidak menimpa file tanpa konfirmasi.
- [ ] Memvalidasi destination path.
- [ ] Memastikan tidak ada path traversal.
- [ ] Membersihkan temporary files jika generation gagal.
- [ ] Menghindari proyek dalam kondisi setengah jadi.
- [ ] Memberikan informasi kesalahan yang jelas.

---

# 7. Dependency Management

## 7.1. Dependency Selection

- [ ] Menentukan dependency berdasarkan konfigurasi pengguna.
- [ ] Memisahkan dependency utama dan optional.
- [ ] Menghindari instalasi dependency yang tidak diperlukan.
- [ ] Memeriksa kompatibilitas dependency.
- [ ] Menentukan versi dependency yang kompatibel.
- [ ] Menghasilkan dependency configuration.

## 7.2. Package Manager

- [ ] Support uv.
- [ ] Support pip + venv.
- [ ] Generate `pyproject.toml`.
- [ ] Generate `requirements.txt` jika diperlukan.
- [ ] Menjalankan instalasi dependency berdasarkan pilihan pengguna.
- [ ] Memberikan opsi skip dependency installation.
- [ ] Menangani kegagalan instalasi.

---

# 8. Project Validation

Django Forge harus memiliki mekanisme untuk memvalidasi hasil proyek.

## 8.1. Configuration Validation

- [ ] Memeriksa keberadaan file konfigurasi.
- [ ] Memeriksa environment variables.
- [ ] Memeriksa database configuration.
- [ ] Memeriksa runtime configuration.
- [ ] Memeriksa installed applications.
- [ ] Memeriksa URL configuration.

## 8.2. Django Validation

- [ ] Menjalankan `manage.py check`.
- [ ] Menjalankan `manage.py check --deploy` untuk konfigurasi production.
- [ ] Memeriksa dependency installation.
- [ ] Memeriksa migration configuration.
- [ ] Menampilkan warning dan error.

## 8.3. Validation Output

- [ ] Menampilkan validation summary.
- [ ] Menampilkan status setiap pemeriksaan.
- [ ] Menampilkan solusi untuk kesalahan umum.
- [ ] Menghasilkan exit code yang sesuai.

---

# 9. Testing

## 9.1. Unit Testing

- [ ] Test CLI commands.
- [ ] Test project configuration.
- [ ] Test application configuration.
- [ ] Test database configuration.
- [ ] Test runtime configuration.
- [ ] Test template rendering.
- [ ] Test file generation.
- [ ] Test input validation.

## 9.2. Integration Testing

- [ ] Generate Minimal API project.
- [ ] Generate project menggunakan SQLite.
- [ ] Generate project menggunakan PostgreSQL.
- [ ] Generate project menggunakan MySQL.
- [ ] Generate project menggunakan WSGI.
- [ ] Generate project menggunakan ASGI.
- [ ] Generate project menggunakan DRF.
- [ ] Generate project menggunakan Django Ninja.
- [ ] Generate project menggunakan Native Views.
- [ ] Test migration.
- [ ] Test Django system check.
- [ ] Test API health check.

## 9.3. Cross Platform Testing

- [ ] Test Windows.
- [ ] Test Linux.
- [ ] Test macOS.
- [ ] Test Python compatibility.
- [ ] Test dependency installation.

---

# 10. Documentation

## 10.1. User Documentation

- [ ] Installation Guide.
- [ ] Getting Started.
- [ ] CLI Commands.
- [ ] Project Creation Guide.
- [ ] Database Configuration Guide.
- [ ] Runtime Configuration Guide.
- [ ] Django Applications Guide.
- [ ] Generated Project Structure.
- [ ] Troubleshooting.

## 10.2. Developer Documentation

- [ ] Project Architecture.
- [ ] Generator Engine Documentation.
- [ ] Template Development Guide.
- [ ] Contribution Guide.
- [ ] Testing Guide.
- [ ] Release Guide.
- [ ] Versioning Policy.

## 10.3. Repository Files

- [ ] `README.md`.
- [ ] `LICENSE`.
- [ ] `CONTRIBUTING.md`.
- [ ] `CODE_OF_CONDUCT.md`.
- [ ] `SECURITY.md`.
- [ ] `CHANGELOG.md`.
- [ ] `DEVELOPMENT_ROADMAP.md`.

---

# 11. Open Source & Distribution

## 11.1. Python Package

- [ ] Configure Python package metadata.
- [ ] Configure CLI entry point.
- [ ] Configure package build.
- [ ] Configure package version.
- [ ] Build distribution package.
- [ ] Test installation locally.
- [ ] Publish package to PyPI.
- [ ] Verify installation melalui pip dan uv.

## 11.2. GitHub Repository

- [ ] Create GitHub repository.
- [ ] Configure repository description.
- [ ] Configure topics.
- [ ] Configure issue templates.
- [ ] Configure pull request template.
- [ ] Configure GitHub Actions.
- [ ] Configure automated tests.
- [ ] Configure release workflow.
- [ ] Create initial release.

## 11.3. Community

- [ ] Define contribution guidelines.
- [ ] Define issue reporting process.
- [ ] Define feature request process.
- [ ] Define pull request review process.
- [ ] Document supported versions.
- [ ] Establish release policy.

---

# 12. Future Development

Fitur berikut tidak termasuk MVP dan hanya dikembangkan setelah generator dasar stabil.

## 12.1. Advanced Project Templates

- [ ] Modular Backend Template.
- [ ] Clean Architecture Template.
- [ ] Domain-Oriented Template.
- [ ] SaaS Backend Template.
- [ ] Microservice Project Template.

## 12.2. Advanced CLI Features

- [ ] `django-forge remove-app`.
- [ ] `django-forge update`.
- [ ] `django-forge upgrade`.
- [ ] `django-forge doctor`.
- [ ] `django-forge config`.

## 12.3. Template Ecosystem

- [ ] Community Template Registry.
- [ ] Custom Template Repository.
- [ ] Template Versioning.
- [ ] Template Compatibility Validation.
- [ ] Third-party Template Support.

## 12.4. Deployment Integration

- [ ] Dockerfile Generator.
- [ ] Docker Compose Generator.
- [ ] Gunicorn Configuration.
- [ ] Uvicorn Configuration.
- [ ] Nginx Configuration.
- [ ] Vercel Deployment Configuration.
- [ ] Production Environment Generator.

---

# 13. MVP Release Criteria

Django Forge versi pertama dapat dinyatakan siap dirilis ketika seluruh kriteria berikut terpenuhi.

- [ ] Developer dapat menginstal Django Forge.
- [ ] Developer dapat membuat proyek Django baru.
- [ ] Developer dapat memilih database.
- [ ] Developer dapat memilih WSGI atau ASGI.
- [ ] Developer dapat memilih application server yang sesuai.
- [ ] Developer dapat memilih API Framework.
- [ ] Developer dapat menentukan Django Applications.
- [ ] Developer mendapatkan struktur proyek yang konsisten.
- [ ] Developer mendapatkan environment configuration.
- [ ] Dependency terpasang sesuai pilihan.
- [ ] Proyek hasil generator berhasil menjalankan migration.
- [ ] Proyek hasil generator berhasil melewati Django system check.
- [ ] Proyek hasil generator dapat menjalankan API.
- [ ] Dokumentasi instalasi dan penggunaan tersedia.
- [ ] Automated tests berhasil dijalankan.
- [ ] Package dapat didistribusikan melalui PyPI.

---

# 14. Development Notes

## Scope Management

Prioritas pengembangan Django Forge:

1. Minimal API Generator.
2. Project Configuration.
3. Database Configuration.
4. Runtime Configuration.
5. Django Applications Generator.
6. Generator Engine.
7. Validation.
8. Testing.
9. Documentation.
10. Distribution.

Jangan mengembangkan Microservices Generator, Template Registry, atau Deployment Automation sebelum fitur utama stabil.

## Development Principles

- Utamakan fungsi daripada kompleksitas.
- Hindari abstraksi yang tidak diperlukan.
- Gunakan standar resmi Django.
- Jangan memaksakan pola arsitektur tertentu.
- Pastikan setiap konfigurasi dapat dijelaskan.
- Utamakan kompatibilitas dan maintainability.
- Pastikan hasil generator tetap dapat digunakan tanpa Django Forge.

---

**Project:** Django Forge  
**Organization:** Unit ICT & Laboratorium — Universitas Muhammadiyah Tasikmalaya  
**Category:** Open Source / Developer Tools  
**Primary Language:** Python  
**Target:** Django Backend Developers  
**Initial Scope:** Minimal API Project Generator  
**License:** To be determined
