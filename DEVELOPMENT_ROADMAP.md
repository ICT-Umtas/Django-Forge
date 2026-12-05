# Django Forge — Development Roadmap

> **Build your Django backend, your way.**

Django Forge is an extensible CLI tool for generating structured Django backend projects with configurable databases, application runtimes, Django applications, and development environments.

Dikembangkan oleh **Unit ICT & Laboratorium — Universitas Muhammadiyah Tasikmalaya** sebagai proyek Open Source untuk membantu developer memulai pengembangan Django Backend dengan lebih cepat, konsisten, dan terstruktur.

---

## Status implementasi

Implementasi awal menyediakan generator backend, lima perintah CLI, template
Django dan struktur package aplikasi yang mengikuti Umtas-SI-PKL, serta pengujian
integrasi dasar. Checklist yang dicentang menunjukkan komponen yang sudah
diimplementasikan atau diuji pada PR pertama; checklist kosong mencakup fitur
yang belum selesai maupun yang baru sebagian. Fitur lanjutan pada bagian 12
tetap di luar cakupan awal.
Penerbitan PyPI, rilis resmi, pilihan lisensi, dan pengujian database eksternal
masih perlu dikerjakan sebelum seluruh kriteria rilis MVP dapat dipenuhi.
Perbaikan newline untuk CI Windows dan workflow publikasi PyPI sedang
dipersiapkan; hasil CI dan publikasi pertama masih perlu diverifikasi.

---

# 1. Project Overview

## 1.1. Project Description

Django Forge merupakan CLI-based Django Project Generator yang dirancang untuk mengotomatisasi proses instalasi, konfigurasi, dan pembuatan struktur awal proyek Django.

Tujuan utamanya adalah mengurangi pekerjaan konfigurasi berulang ketika developer memulai proyek Django baru.

Django Forge tidak bertujuan menggantikan Django maupun membuat framework baru. Seluruh hasil generator harus tetap menggunakan standar dan ekosistem resmi Django.

## 1.2. Main Objectives

- [x] Mempermudah proses inisialisasi proyek Django.
- [x] Menghasilkan struktur folder dan file yang konsisten.
- [x] Menyediakan konfigurasi database yang fleksibel.
- [x] Menyediakan pilihan WSGI dan ASGI.
- [x] Menyediakan pilihan application server.
- [x] Menghasilkan Django Applications sesuai kebutuhan developer.
- [x] Menyediakan konfigurasi environment variables.
- [x] Menghasilkan proyek Backend API tanpa ketergantungan pada frontend.
- [x] Memastikan hasil generator dapat dikembangkan secara independen tanpa Django Forge.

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

- [x] Python — Main Programming Language.
- [x] Typer — CLI Framework.
- [x] Rich — Terminal UI, formatting, tables, dan progress display.
- [x] Jinja2 — Template Engine.
- [x] pytest — Testing Framework.
- [ ] uv — Dependency dan Development Environment Management.

## 2.2. Optional Technologies

- [ ] Questionary — Interactive CLI Prompts jika diperlukan.
- [ ] PyYAML — YAML Configuration Support jika diperlukan.
- [ ] tomllib / tomli — TOML Configuration Reader.
- [ ] Ruff — Linting dan Formatting.
- [x] Hatchling atau uv_build — Python Package Build Backend.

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

- [x] `django-forge create`
  - Membuat proyek Django baru.
  - Menjalankan interactive project configuration.
  - Menghasilkan struktur folder dan file.
  - Memasang dependency yang dipilih.

- [x] `django-forge add-app`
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

- [x] `django-forge list-templates`
  - Menampilkan template yang tersedia.
  - Menampilkan informasi template dan kompatibilitasnya.

## 3.2. CLI Requirements

- [x] Memiliki help command.
- [x] Memiliki version command.
- [x] Memiliki error handling yang informatif.
- [x] Mendukung argument dan option CLI.
- [x] Mendukung interactive dan non-interactive mode.
- [ ] Memiliki confirmation sebelum menimpa file.
- [x] Memiliki progress indicator ketika membuat proyek.
- [x] Menampilkan generation summary setelah proses selesai.

---

# 4. Project Creation Wizard

Fitur utama Django Forge adalah interactive project creation wizard.

## 4.1. Basic Project Configuration

- [x] Project Name.
- [x] Project Directory.
- [x] Python Version Compatibility.
- [x] Django Version Selection.
- [x] Dependency Manager Selection.
- [x] Project Description.
- [x] Project Package Name.

Validasi:

- [x] Memastikan nama proyek valid.
- [x] Memastikan direktori tujuan tersedia.
- [x] Mencegah penimpaan proyek tanpa konfirmasi.
- [x] Memastikan versi Python kompatibel dengan Django yang dipilih.

## 4.2. Database Configuration

Database yang didukung:

- [x] SQLite.
- [x] PostgreSQL.
- [x] MySQL / MariaDB.

Konfigurasi database:

- [x] Database Engine.
- [x] Database Name.
- [x] Database Host.
- [x] Database Port.
- [x] Database Username.
- [x] Database Password.
- [x] Environment Variable Configuration.

Additional Features:

- [x] Generate `.env.example`.
- [x] Generate `.env` jika diminta.
- [x] Generate database configuration.
- [x] Memisahkan database configuration dari business logic.
- [x] Menyediakan konfigurasi SQLite sebagai default.
- [ ] Memvalidasi kelengkapan konfigurasi database.

Security Requirements:

- [x] Tidak menampilkan password database pada terminal.
- [x] Tidak memasukkan credential ke Git.
- [x] Memastikan `.env` masuk ke `.gitignore`.
- [x] Tidak menyimpan credential dalam template yang dibagikan.

## 4.3. Application Runtime Configuration

Pilihan interface:

- [x] WSGI.
- [x] ASGI.

WSGI Server:

- [x] Gunicorn.
- [x] Waitress.
- [x] Django Development Server.

ASGI Server:

- [x] Uvicorn.
- [x] Daphne.
- [ ] Django Development Server untuk kebutuhan development ASGI.

Runtime Requirements:

- [x] Generate `wsgi.py`.
- [x] Generate `asgi.py`.
- [x] Generate runtime configuration.
- [x] Generate development run commands.
- [x] Generate production run commands.
- [x] Memastikan dependency runtime hanya dipasang sesuai pilihan.

Catatan: `runserver` merupakan development server, bukan pilihan production server.

## 4.4. API Framework Configuration

Pilihan:

- [x] Django REST Framework.
- [x] Django Ninja.
- [x] Django Native Views.
- [x] Skip API Framework.

Requirements:

- [x] Mengatur dependency berdasarkan pilihan.
- [x] Menghasilkan konfigurasi API.
- [x] Menghasilkan URL routing.
- [x] Menghasilkan API versioning structure jika dipilih.
- [x] Menyediakan endpoint health check.

Versioning saat ini berupa prefix URL, bukan direktori `api/v1/`.

## 4.5. Django Applications Configuration

Default Applications:

- [x] Core.
- [x] Authentication.
- [x] Users.

Optional Applications:

- [ ] Organizations.
- [ ] Notifications.
- [ ] Audit Logs.
- [x] Custom Applications.

Requirements:

- [x] Memungkinkan developer memilih aplikasi.
- [x] Memungkinkan developer menambahkan custom application.
- [x] Memastikan nama application valid.
- [x] Menghasilkan struktur application.
- [x] Mendaftarkan application ke `INSTALLED_APPS`.
- [x] Menghasilkan URL configuration jika diperlukan.
- [x] Menghindari duplikasi application registration.

Aplikasi bawaan dan custom yang dihasilkan berupa kerangka, bukan implementasi
fitur autentikasi, pengguna, atau domain lainnya.

---

# 5. Generated Django Project Structure

Django Forge harus menghasilkan struktur proyek yang sederhana dan konsisten.

Contoh struktur hasil generator:

```text
my_backend/
│
├── apps/
│   ├── core/
│   │   ├── api/
│   │   │   ├── views.py
│   │   │   └── urls.py
│   │   ├── migrations/
│   │   ├── models/
│   │   ├── selectors/
│   │   ├── serializers/
│   │   ├── services/
│   │   ├── views/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── tests.py
│   │   └── urls.py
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

- [x] Generate root project directory.
- [x] Generate `manage.py`.
- [x] Generate `config/`.
- [x] Generate `apps/`.
- [x] Generate `tests/`.
- [x] Generate `pyproject.toml`.
- [x] Generate `.gitignore`.
- [x] Generate `.env.example`.
- [x] Generate `README.md`.

## 5.2. Settings Management

- [x] Separate Base Settings.
- [x] Separate Development Settings.
- [x] Separate Production Settings.
- [x] Configure `DJANGO_SETTINGS_MODULE`.
- [x] Configure environment variables.
- [x] Configure database.
- [x] Configure installed applications.
- [x] Configure middleware.
- [x] Configure allowed hosts.
- [x] Configure CORS jika dipilih.
- [ ] Configure logging.
- [x] Configure timezone.
- [x] Configure static files.
- [x] Configure security settings.

## 5.3. API Structure

- [x] Generate API directory.
- [x] Generate API versioning.
- [x] Generate URL routing.
- [x] Generate views.
- [ ] Generate serializers jika menggunakan DRF.
- [ ] Generate API response examples.
- [x] Generate health check endpoint.
- [x] Generate API documentation configuration jika dipilih.

## 5.4. Application Structure

Setiap Django Application harus memiliki struktur yang konsisten.

- [x] `apps.py`.
- [x] `models/`.
- [x] `admin.py`.
- [x] `services/`.
- [x] `selectors/`.
- [x] `serializers/`.
- [x] `views/`.
- [x] `urls.py`.
- [x] `tests.py` atau `tests/`.
- [x] `migrations/`.
- [x] `api/`.

Catatan: Services dan Selectors merupakan pola organisasi kode, bukan kewajiban
Django. Generator saat ini selalu membuat package kosong untuk keduanya.

---

# 6. Generator Engine

Generator Engine merupakan komponen utama yang bertanggung jawab menghasilkan file dan folder proyek.

## 6.1. Template Management

- [x] Menggunakan Jinja2 sebagai template engine.
- [x] Memisahkan template berdasarkan kategori.
- [ ] Memisahkan template berdasarkan versi.
- [x] Memiliki template untuk konfigurasi Django.
- [x] Memiliki template untuk Django Applications.
- [x] Memiliki template untuk environment configuration.
- [x] Memiliki template untuk dependency configuration.
- [x] Memiliki template untuk README.
- [ ] Memiliki template metadata.

## 6.2. File Generation

- [x] Generate directory.
- [x] Generate file.
- [x] Render Jinja2 templates.
- [x] Replace template variables.
- [x] Handle existing files.
- [x] Handle invalid paths.
- [x] Handle permission errors.
- [ ] Support cross-platform paths.
- [x] Provide generation summary.

## 6.3. Generation Safety

- [x] Tidak menimpa file tanpa konfirmasi.
- [x] Memvalidasi destination path.
- [ ] Memastikan tidak ada path traversal.
- [x] Membersihkan temporary files jika generation gagal.
- [ ] Menghindari proyek dalam kondisi setengah jadi.
- [x] Memberikan informasi kesalahan yang jelas.

Direktori tujuan yang sudah ada ditolak, bukan ditimpa setelah konfirmasi.
Kegagalan instalasi dependency meninggalkan proyek hasil generator untuk
diperbaiki atau diinstal ulang secara manual.

---

# 7. Dependency Management

## 7.1. Dependency Selection

- [x] Menentukan dependency berdasarkan konfigurasi pengguna.
- [x] Memisahkan dependency utama dan optional.
- [x] Menghindari instalasi dependency yang tidak diperlukan.
- [ ] Memeriksa kompatibilitas dependency.
- [ ] Menentukan versi dependency yang kompatibel.
- [x] Menghasilkan dependency configuration.

## 7.2. Package Manager

- [x] Support uv.
- [x] Support pip + venv.
- [x] Generate `pyproject.toml`.
- [x] Generate `requirements.txt` jika diperlukan.
- [x] Menjalankan instalasi dependency berdasarkan pilihan pengguna.
- [x] Memberikan opsi skip dependency installation.
- [x] Menangani kegagalan instalasi.

---

# 8. Project Validation

Django Forge harus memiliki mekanisme untuk memvalidasi hasil proyek.

## 8.1. Configuration Validation

- [x] Memeriksa keberadaan file konfigurasi.
- [ ] Memeriksa environment variables.
- [ ] Memeriksa database configuration.
- [ ] Memeriksa runtime configuration.
- [x] Memeriksa installed applications.
- [ ] Memeriksa URL configuration.

## 8.2. Django Validation

- [x] Menjalankan `manage.py check`.
- [x] Menjalankan `manage.py check --deploy` untuk konfigurasi production.
- [ ] Memeriksa dependency installation.
- [ ] Memeriksa migration configuration.
- [x] Menampilkan warning dan error.

## 8.3. Validation Output

- [x] Menampilkan validation summary.
- [ ] Menampilkan status setiap pemeriksaan.
- [ ] Menampilkan solusi untuk kesalahan umum.
- [x] Menghasilkan exit code yang sesuai.

Validasi memeriksa sebagian struktur, registrasi aplikasi, dan konfigurasi
database, lalu menjalankan Django system check; belum mencakup seluruh
pemeriksaan environment, runtime, dependency, URL, dan migrasi secara terpisah.

---

# 9. Testing

## 9.1. Unit Testing

- [x] Test CLI commands.
- [x] Test project configuration.
- [x] Test application configuration.
- [x] Test database configuration.
- [x] Test runtime configuration.
- [x] Test template rendering.
- [x] Test file generation.
- [x] Test input validation.

## 9.2. Integration Testing

- [x] Generate Minimal API project.
- [x] Generate project menggunakan SQLite.
- [x] Generate project menggunakan PostgreSQL.
- [x] Generate project menggunakan MySQL.
- [x] Generate project menggunakan WSGI.
- [x] Generate project menggunakan ASGI.
- [x] Generate project menggunakan DRF.
- [x] Generate project menggunakan Django Ninja.
- [x] Generate project menggunakan Native Views.
- [x] Test migration.
- [x] Test Django system check.
- [x] Test API health check.

Pengujian PostgreSQL dan MySQL baru mencakup hasil generasi konfigurasi, belum
koneksi atau migrasi menggunakan server database. Pengujian migrasi dan
system check menggunakan SQLite.

## 9.3. Cross Platform Testing

- [ ] Test Windows.
- [x] Test Linux.
- [x] Test macOS.
- [ ] Test Python compatibility.
- [x] Test dependency installation.

Instalasi dependency diuji dengan pip; jalur uv masih perlu diverifikasi.

---

# 10. Documentation

## 10.1. User Documentation

- [x] Installation Guide.
- [x] Getting Started.
- [x] CLI Commands.
- [x] Project Creation Guide.
- [x] Database Configuration Guide.
- [x] Runtime Configuration Guide.
- [x] Django Applications Guide.
- [x] Generated Project Structure.
- [x] Troubleshooting.

## 10.2. Developer Documentation

- [ ] Project Architecture.
- [ ] Generator Engine Documentation.
- [ ] Template Development Guide.
- [ ] Contribution Guide.
- [x] Testing Guide.
- [ ] Release Guide.
- [ ] Versioning Policy.

## 10.3. Repository Files

- [x] `README.md`.
- [ ] `LICENSE`.
- [ ] `CONTRIBUTING.md`.
- [ ] `CODE_OF_CONDUCT.md`.
- [ ] `SECURITY.md`.
- [ ] `CHANGELOG.md`.
- [x] `DEVELOPMENT_ROADMAP.md`.

---

# 11. Open Source & Distribution

## 11.1. Python Package

- [x] Configure Python package metadata.
- [x] Configure CLI entry point.
- [x] Configure package build.
- [x] Configure package version.
- [x] Build distribution package.
- [x] Test installation locally.
- [ ] Publish package to PyPI.
- [ ] Verify installation melalui pip dan uv.

## 11.2. GitHub Repository

- [x] Create GitHub repository.
- [ ] Configure repository description.
- [ ] Configure topics.
- [ ] Configure issue templates.
- [ ] Configure pull request template.
- [x] Configure GitHub Actions.
- [x] Configure automated tests.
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

- [x] Developer dapat menginstal Django Forge.
- [x] Developer dapat membuat proyek Django baru.
- [x] Developer dapat memilih database.
- [x] Developer dapat memilih WSGI atau ASGI.
- [x] Developer dapat memilih application server yang sesuai.
- [x] Developer dapat memilih API Framework.
- [x] Developer dapat menentukan Django Applications.
- [x] Developer mendapatkan struktur proyek yang konsisten.
- [x] Developer mendapatkan environment configuration.
- [x] Dependency terpasang sesuai pilihan.
- [x] Proyek hasil generator berhasil menjalankan migration.
- [x] Proyek hasil generator berhasil melewati Django system check.
- [x] Proyek hasil generator dapat menjalankan API.
- [x] Dokumentasi instalasi dan penggunaan tersedia.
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
