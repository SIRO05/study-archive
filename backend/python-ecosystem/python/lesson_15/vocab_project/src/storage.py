import json
import os
import tempfile
from pathlib import Path


def load_json(path, default):
    path = Path(path)

    if not path.exists():
        return default

    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)

    except (json.JSONDecodeError, OSError):
        return default

def save_json(path, data):
    path = Path(path)

    path.parent.mkdir(parents=True, exist_ok=True)

    tmp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            delete=False
        ) as tmp:
            json.dump(data, tmp, ensure_ascii=False, indent=2)
            tmp.flush()
            tmp_path = tmp.name

        os.replace(tmp_path, path)

    except Exception:
        if tmp_path is not None:
            Path(tmp_path).unlink(missing_ok=True)

        raise

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
