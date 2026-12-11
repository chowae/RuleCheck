def evaluate_impact(rule, status):
    if status == "정상":
        return {
            "priority": "NONE",
            "impact": "해당 점검 항목에서 문제 확인되지 않음",
            "recommendation": "현재 설정 유지 및 정기 점검"
        }

    if status == "판단 보류":
        return {
            "priority": "UNKNOWN",
            "impact": "증거 부족으로 영향도 평가 불가",
            "recommendation": "추가 점검 자료 확보"
        }

    return {
        "priority": rule.get("priority", "UNKNOWN"),
        "impact": rule.get("impact", "영향 정보 없음"),
        "recommendation": rule.get(
            "recommendation", "추가 검토 필요"
        )
    }
