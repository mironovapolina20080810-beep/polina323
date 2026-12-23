import os
import sys
import zipfile
from datetime import datetime


def make_backup(source_dir: str, out_dir: str = ".") -> str:
    if not os.path.isdir(source_dir):
        raise FileNotFoundError(f"Папка не найдена: {source_dir}")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive_name = f"backup_{timestamp}.zip"
    archive_path = os.path.join(out_dir, archive_name)

    exclude_dirs = {".git", ".venv", "__pycache__"}

    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(source_dir):
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            for file in files:
                if file.endswith((".pyc", ".zip")) or file == ".env":
                    continue
                full_path = os.path.join(root, file)
                if os.path.abspath(full_path) == os.path.abspath(archive_path):
                    continue
                rel_path = os.path.relpath(full_path, source_dir)
                zf.write(full_path, rel_path)

    return archive_path


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else "."
    try:
        path = make_backup(source)
        print("Архив успешно создан:", path)
    except FileNotFoundError as e:
        print("Ошибка:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
