from core.analyzer import load_rules


def normalize_value(value):
    # 실제 Boolean 값은 그대로 유지
    if isinstance(value, bool):
        return value

    # 문자열의 대소문자 및 공백 처리
    if isinstance(value, str):
        value = value.strip().lower()

        if value == "true":
            return True

        if value == "false":
            return False

    # 해석할 수 없는 데이터는 판단 보류
    return None


def normalize(data):
    result = data.copy()

    for rule in load_rules():
        key = rule["key"]
        result[key] = normalize_value(data.get(key))

    return result
