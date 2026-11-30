# Tugas Pertemuan 12 - Automasi CI/CD

## Menjalankan secara lokal

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pre-commit install
pre-commit run --all-files
ruff check .
black --check .
pytest
```

## Quality gate

Pipeline GitHub Actions berjalan saat ada push ke `main` atau Pull Request menuju `main`. Pipeline menjalankan Ruff, Black, pytest, dan coverage gate minimal 80 persen.

## Bukti yang perlu dikumpulkan

1. Screenshot commit yang ditolak pre-commit lalu berhasil setelah kode diperbaiki.
2. Screenshot workflow Actions berstatus hijau.
3. Screenshot branch protection `main` dengan required status check `quality`.
4. Link Pull Request yang pernah gagal lalu diperbaiki.
