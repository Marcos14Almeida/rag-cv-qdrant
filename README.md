# Project Title

## 🌐 URL

```bash
https://example.com
```

## 📖 Project Description

Project Description

## 🖥️ Tech Stack

- 📦 Conda
- ⚙️ Make
- 🐍 Python
- 🧪 Pytest
- 🧹 Ruff

## 🗂️ Folder Structure

```bash
project_template/
├── data/
│   └── sample.csv
│
├── assets/
│   └── emojis.md
│
├── src/
│   └── project_template/
│       ├── core/
│       │   └── business_logic.py
│       ├── utils/
│       │   ├── logger.py
│       ├── config.py
│       └── main.py
│
├── tests/
│   └── test_main.py
│
├── pyproject.toml
├── README.md
├── Makefile
└── TODO
```

## ⚙️ Installation

Clone this repository

```bash
git clone git@github.com:username/project_template.git
cd project_template
```

Create a environment:

Use Conda or uv

```bash
conda create -n project_template python=3.12
conda activate project_template
or
uv venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -e .
or
uv pip install -e .
uv pip install -e .[dev]
```

Install make for makefile:

```bash
conda install -c conda-forge make
or
uv pip install make
```

## ▶️ Run the Project

Activate your environment:

```bash
conda activate project_template
or
.venv\Scripts\activate
```

Run the main scraper:

```bash
python src/project_template/main.py
```

## ✅ Tests

Run tests:

```bash
pytest
```

## ✅ Linter

Apply Ruff linter:

```bash
ruff check .
```

## ✅ Mypy

Apply mypy linter:

```bash
uv run mypy src
```

## ✅ Full Debug

```bash
pytest && ruff check . && uv run mypy src
```
