# Django Forge

CLI untuk membuat proyek backend Django yang mandiri, dengan struktur aplikasi
seperti Umtas-SI-PKL. Lihat [roadmap](DEVELOPMENT_ROADMAP.md) untuk rencana
pengembangan dan fitur yang belum selesai.

## Instalasi

Python 3.11 atau lebih baru diperlukan. Dari checkout repository:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install .
django-forge --help
```

Nama distribusi untuk publikasi adalah `ict-umtas-django-forge`; perintah CLI
tetap `django-forge`. Nama `django-forge` di PyPI sudah digunakan proyek lain.

## Membuat proyek

```bash
django-forge create my_backend
# Tanpa pertanyaan dan tanpa instalasi dependency:
django-forge create my_backend --no-input --skip-install --api native
django-forge create my_backend --no-input --database postgresql --interface asgi --server uvicorn --api drf --apps core,users,inventory
```

`create --help` menjelaskan seluruh opsi: Django 5.2/6.0 (6.0 memerlukan
Python 3.12+), SQLite/PostgreSQL/MySQL, WSGI/ASGI dan server yang kompatibel,
DRF/Ninja/native/tanpa framework, daftar aplikasi, pip/uv, CORS dan dokumentasi
DRF. Secara default dependency dipasang dalam `.venv`; gunakan `--skip-install`
untuk melewatinya. Instalasi uv memerlukan executable `uv`. Direktori tujuan
yang sudah ada tidak pernah ditimpa.

Secara default aplikasi `core`, `authentication`, dan `users` adalah kerangka
kosong, bukan implementasi autentikasi atau manajemen pengguna. Setiap aplikasi
memiliki direktori `api`, `migrations`, `models`, `selectors`, `serializers`,
`services`, dan `views`, masing-masing berupa package Python. URL aplikasi
terdaftar pada `/<nama-aplikasi>/`. Endpoint health tersedia pada
`/api/v1/health/` (atau `/api/health/` dengan `--unversioned`).

```bash
django-forge add-app inventory --directory my_backend
django-forge info --directory my_backend
django-forge validate --directory my_backend
django-forge validate --directory my_backend --deploy
django-forge list-templates
```

`add-app` menolak menimpa file, aplikasi terdaftar, atau konfigurasi registrasi
yang telah diubah secara manual. `validate` memerlukan dependency yang telah
terpasang di `.venv`; `--deploy` memakai production settings. Proyek hasil
generator tidak memerlukan Django Forge untuk dijalankan.

## Konfigurasi dan keamanan

Salin `.env.example` menjadi `.env` dan isi `DB_NAME`, `DB_USER`,
`DB_PASSWORD`, `DB_HOST`, dan `DB_PORT` untuk database eksternal. Gunakan
`--env-file` untuk membuat `.env` dengan secret acak; file tersebut diabaikan
Git. Jangan gunakan contoh secret di production. Atur `DJANGO_SECRET_KEY` yang
unik, `DJANGO_ALLOWED_HOSTS`, dan `DJANGO_SETTINGS_MODULE=config.settings.production`
sebelum menjalankan server production. SQLite adalah default development.
`runserver` bukan server production. Perintah server sesuai pilihan tersedia
pada README proyek hasil generator.

Kegagalan instalasi meninggalkan proyek hasil generator agar instalasi dapat
diulang secara manual. Jika `mysqlclient` gagal dibangun, pasang dependency
system MySQL/MariaDB dan compiler yang sesuai. Untuk masalah konfigurasi Django,
gunakan `python manage.py check` dari environment proyek.

## Pengembangan

```bash
python -m pip install -e ".[test]"
python -m pytest
```

Generator berada di `src/django_forge`, template Jinja2 di `templates/`, dan
pengujian di `tests/`. Django settings dan file aplikasi di-render dari template;
dependency dipilih melalui `ProjectConfig`. Jalankan pengujian setelah mengubah
template, termasuk migrasi dan pemeriksaan endpoint proyek hasil generator.

## Publikasi PyPI

Workflow `.github/workflows/publish.yml` menggunakan PyPI Trusted Publishing
(OIDC), tanpa API token. Sebelum rilis pertama:

1. Di GitHub, buat environment `django-forge` pada pengaturan repository;
   tambahkan protection rules atau reviewer sesuai kebijakan tim.
2. Di PyPI, buat **pending publisher** untuk project
   `ict-umtas-django-forge` dengan owner `ICT-Umtas`, repository
   `Django-Forge`, **Workflow name** `publish.yml` (hanya nama berkas,
   bukan `.github/workflows/`), dan **Environment name** `django-forge`.
   Untuk proyek yang sudah ada dan dikelola akun Anda, tambahkan trusted
   publisher pada pengaturan proyek tersebut.
3. Setelah PR ini di-merge, pastikan nama proyek masih tersedia dan samakan versi
   di `pyproject.toml` dan `src/django_forge/__init__.py`. Buat tag `v<versi>`
   pada commit yang sudah ada di `main`, lalu publikasikan GitHub Release untuk
   tag tersebut, misalnya `v0.1.0`.

Rilis memicu pengujian lintas platform, pemeriksaan tag dan sumber, build wheel
dan sdist, serta pemeriksaan metadata sebelum mengirim artefak ke PyPI.
Publikasi gagal jika tes gagal, tag tidak cocok dengan versi package, commit
tag tidak termasuk dalam `main`, atau konfigurasi Trusted Publisher/environment
tidak cocok. PyPI tidak mengizinkan versi yang sudah dipublikasikan diunggah
ulang: naikkan versi dan buat tag serta release baru untuk rilis berikutnya.
Workflow ini tidak memublikasikan package saat PR dibuat atau di-merge.
