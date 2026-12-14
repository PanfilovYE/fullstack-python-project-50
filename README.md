# Вычислитель отличий (Python)

[![hexlet-check](https://github.com/PanfilovYE/fullstack-python-project-50/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/PanfilovYE/fullstack-python-project-50/actions)

CLI-утилита `gendiff` сравнивает два файла в форматах JSON или YAML и показывает различия. Вывод можно получить в трёх форматах: `stylish` (по умолчанию, древовидный), `plain` (текстовые описания) и `json` (структурированный). Утилита рекурсивно обходит вложенные структуры и сортирует ключи по алфавиту.

Учебный проект Хекслета: https://ru.hexlet.io/programs/fullstack-python

## Стек

- Python
- uv
- pytest
- ruff

## Установка

```bash
git clone https://github.com/PanfilovYE/fullstack-python-project-50.git
cd fullstack-python-project-50
uv sync
```

## Использование

```bash
uv run gendiff file1.json file2.json
uv run gendiff file1.yml file2.yaml
uv run gendiff --format plain file1.json file2.json
uv run gendiff --format json file1.json file2.json
```

Форматы вывода: `stylish` (по умолчанию), `plain`, `json`.

## Демонстрация

### Плоский JSON

[![asciicast](https://asciinema.org/a/LNPRbCIuBzySlJqW.svg)](https://asciinema.org/a/LNPRbCIuBzySlJqW)

### Плоский YAML

[![asciicast](https://asciinema.org/a/xf9jyAKF0JQqFO83.svg)](https://asciinema.org/a/xf9jyAKF0JQqFO83)

### Формат stylish (вложенные структуры)

[![asciicast](https://asciinema.org/a/ApZvDF6RgiZ0vyNL.svg)](https://asciinema.org/a/ApZvDF6RgiZ0vyNL)

### Формат plain

[![asciicast](https://asciinema.org/a/2fwAd82HOcdFHunN.svg)](https://asciinema.org/a/2fwAd82HOcdFHunN)

### Формат json

[![asciicast](https://asciinema.org/a/5CCxj3BKezDzfyoM.svg)](https://asciinema.org/a/5CCxj3BKezDzfyoM)

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.