# Helpdesk SLA Module

Модуль расчёта времени SLA и формирования заявок службы поддержки.

## Установка и запуск тестов
```bash
pip install -r requirements.txt
pytest -v
Нажми **Commit changes**.

3. Создай или обнови **`.github/workflows/ci.yml`** (если уже создал, просто отредактируй его):
```yaml
name: CI Integration Pipeline

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  ci-pipeline:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Environment setup
        uses: actions/setup-python@v5
        with:
          python-version: "3.13"

      - name: Install dependencies
        run: python -m pip install -r requirements.txt

      - name: Quality Gate (Ruff & Pytest with Coverage)
        run: |
          ruff check .
          python -m pytest -v --junitxml=test-report.xml --cov=helpdesk --cov-report=term-missing --cov-report=html --cov-fail-under=80

      - name: Package ZIP artifact
        run: |
          VERSION=$(cat VERSION | tr -d '[:space:]')
          python -m zipfile -c "helpdesk-${VERSION}-build-${{ github.run_number }}.zip" helpdesk.py requirements.txt README.md VERSION CHANGELOG.md

      - name: Upload reports and package
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: helpdesk-release-package
          path: |
            test-report.xml
            htmlcov/
            helpdesk-*.zip
          if-no-files-found: warn
