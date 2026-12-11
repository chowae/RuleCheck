def analyze(data):
    results = []

    rules = {
        "audit_logging": "감사 로그 설정",
        "backup_enabled": "백업 설정"
    }

    for key, name in rules.items():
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
            "check": name,
            "status": status,
            "reason": reason
        })

    return results
