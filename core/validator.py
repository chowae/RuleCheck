import json
from pathlib import Path


def load_input(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise ValueError("입력 파일이 존재하지 않습니다.")

    try:
        with path.open(encoding="utf-8") as f:
            data = json.load(f)

    except json.JSONDecodeError:
        raise ValueError("올바른 JSON 형식이 아닙니다.")

    except (OSError, UnicodeError):
        raise ValueError("입력 파일을 읽을 수 없습니다.")

    if isinstance(data, dict):
        data = [data]

    if not isinstance(data, list) or not data:
        raise ValueError("유효한 분석 데이터가 없습니다.")

    for item in data:
        if not isinstance(item, dict):
            raise ValueError("각 분석 데이터는 객체 형식이어야 합니다.")

    return data
