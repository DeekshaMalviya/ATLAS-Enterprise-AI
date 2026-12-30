from pathlib import Path

# Project Folders
folders = [
    "app",
    "app/templates",
    "app/static/css",
    "app/static/js",
    "worker",
    "infra",
    "scripts",
    "docs",
]

# Project Files
files = [
    # Root files
    "requirements.txt",
    ".env",
    ".env.example",
    ".gitignore",
    "README.md",

    # Backend
    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/db.py",
    "app/aws.py",
    "app/vector.py",
    "app/rag.py",
    "app/memory.py",
    "app/guardrails.py",
    "app/graph.py",
    "app/observability.py",

    # Frontend
    "app/templates/index.html",
    "app/static/css/styles.css",
    "app/static/js/app.js",

    # Document Ingestion
    "worker/__init__.py",
    "worker/ingest.py",

    # Database
  "scripts/init_db.py"    "scripts/init_db.py",

    # Documentation
    "docs/SETUP.md",
]


def create_project_structure(base_dir="."):
    base_path = Path(base_dir)

    for folder in folders:
        (base_path / folder).mkdir(parents=True, exist_ok=True)

    for file in files:
        file_path = base_path / file
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.touch(exist_ok=True)


if __name__ == "__main__":
    create_project_structure()
