import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
RULE_FILE = BASE_DIR / "rules" / "security_rules.json"


def load_rules():
    # 외부 JSON 규칙 파일 불러오기
    with open(RULE_FILE, encoding="utf-8") as f:
        return json.load(f)


def analyze(data):
    results = []
    rules = load_rules()

    for rule in rules:
        key = rule["key"]
        value = data.get(key)

        if value is True:
            status = "정상"
            reason = "설정 활성화 확인"

        elif value is False:
            status = "개선 필요"
            reason = "설정 비활성화 확인"

        else:
            status = "판단 보류"
            reason = "유효한 증거 부족"

        results.append({
            "rule_id": rule["id"],
            "check": rule["name"],
            "status": status,
            "reason": reason
        })

    return results
