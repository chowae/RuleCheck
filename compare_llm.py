import json
from pathlib import Path
from collections import Counter
from html import escape

from core.analyzer import analyze
from core.normalizer import normalize

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "reports/llm_comparison"

RULES = {
    "RC-001": "audit_logging",
    "RC-002": "backup_enabled",
    "RC-003": "log_retention_reviewed",
    "RC-004": "restore_test_completed",
    "RC-005": "access_review_completed",
    "RC-006": "update_policy_defined"
}

STATUSES = ["정상", "개선 필요", "판단 보류"]


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def index_results(rows):
    result = {}

    for row in rows:
        key = (row["case_id"], row["rule_id"])
        status = row["status"]

        if key in result:
            raise ValueError(f"중복 항목: {key}")

        if status not in STATUSES:
            raise ValueError(f"잘못된 분류: {status}")

        result[key] = status

    return result


def evaluate(name, expected, predicted):
    if expected.keys() != predicted.keys():
        raise ValueError(f"{name}: 평가 항목 불일치")

    total = len(expected)
    correct = sum(
        expected[k] == predicted[k] for k in expected
    )

    counts = Counter(predicted.values())

    tp = fp = tn = fn = 0

    for key in expected:
        actual = expected[key]
        pred = predicted[key]

        if "판단 보류" in (actual, pred):
            continue

        if actual == "개선 필요":
            if pred == "개선 필요":
                tp += 1
            else:
                fn += 1
        else:
            if pred == "개선 필요":
                fp += 1
            else:
                tn += 1

    def ratio(a, b):
        return round(a / b * 100, 2) if b else None

    return {
        "도구": name,
        "전체 점검": total,
        "정상": counts["정상"],
        "개선 필요": counts["개선 필요"],
        "판단 보류": counts["판단 보류"],
        "정확한 분류": correct,
        "잘못된 분류": total - correct,
        "정확도(%)": ratio(correct, total),
        "정밀도(%)": ratio(tp, tp + fp),
        "재현율(%)": ratio(tp, tp + fn),
        "F1-Score(%)": ratio(2 * tp, 2 * tp + fp + fn),
        "오탐률(%)": ratio(fp, fp + tn),
        "미탐률(%)": ratio(fn, fn + tp),
        "확정 항목의 판단 보류": sum(
            expected[k] != "판단 보류"
            and predicted[k] == "판단 보류"
            for k in expected
        ),
        "분석 가능 비율(%)": ratio(
            total - counts["판단 보류"], total
        )
    }


def main():
    inputs = load_json(
        BASE / "samples/comparison_input.json"
    )

    evaluation = load_json(
        BASE / "samples/evaluation.json"
    )

    if len(inputs) != len(evaluation):
        raise ValueError("평가 데이터 개수 불일치")

    expected = {}
    rulecheck = {}

    for case, reference in zip(inputs, evaluation):
        case_id = case["name"]

        if case["data"] != reference["data"]:
            raise ValueError("입력 데이터 불일치")

        labels = reference["expected"]

        for i, (rule_id, field) in enumerate(RULES.items()):
            if isinstance(labels, list):
                label = labels[i]
            else:
                label = labels.get(rule_id, labels.get(field))

            if label not in STATUSES:
                raise ValueError(f"정답 형식 확인 필요: {label}")

            expected[(case_id, rule_id)] = label

        results = analyze(normalize(case["data"]))

        for row in results:
            rulecheck[(case_id, row["rule_id"])] = row["status"]

    summaries = [
        evaluate("RuleCheck", expected, rulecheck)
    ]

    llm_runs = []

    for i in range(1, 4):
        path = BASE / f"samples/llm_results/chatgpt_{i:02d}.json"

        rows = load_json(path)
        predicted = index_results(rows)

        llm_runs.append(predicted)

        summaries.append(
            evaluate(f"ChatGPT {i}차", expected, predicted)
        )

    consistent = all(
        run == llm_runs[0] for run in llm_runs
    )

    agreement = all(
        run == rulecheck for run in llm_runs
    )

    report = {
        "results": summaries,
        "llm_consistency": consistent,
        "rulecheck_llm_agreement": agreement
    }

    OUTPUT.mkdir(parents=True, exist_ok=True)

    (OUTPUT / "comparison.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )

    headers = list(summaries[0].keys())

    table_head = "".join(
        f"<th>{escape(row['도구'])}</th>"
        for row in summaries
    )

    table_rows = ""

    for key in headers[1:]:
        table_rows += f"<tr><th>{escape(key)}</th>"

        for row in summaries:
            value = row[key]
            table_rows += f"<td>{escape(str(value))}</td>"

        table_rows += "</tr>"

    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>RuleCheck AI 비교 분석</title>
<style>
body {{
    font-family: sans-serif;
    background: #eef2f7;
    color: #172033;
    padding: 35px;
}}
section {{
    background: white;
    padding: 25px;
    border-radius: 10px;
    margin-bottom: 20px;
}}
table {{
    width: 100%;
    border-collapse: collapse;
}}
th, td {{
    padding: 14px;
    border: 1px solid #d1d5db;
    text-align: center;
}}
thead th {{
    background: #1e293b;
    color: white;
}}
tbody th {{
    background: #f1f5f9;
    text-align: left;
}}
.success {{
    color: #15803d;
    font-weight: bold;
}}
</style>
</head>
<body>
<h1>RuleCheck AI / 비AI 비교 분석 보고서</h1>
<p>동일한 가상 보안 점검 데이터 기반 성능 평가</p>

<section>
<h2>실험 개요</h2>
<p>분석 환경: 5개</p>
<p>평가 항목: 30개</p>
<p>LLM 반복 실험: 3회</p>
<p>RuleCheck 실행 시 AI API 사용: 없음</p>
</section>

<section>
<h2>정량적 성능 비교</h2>
<table>
<thead>
<tr><th>평가 항목</th>{table_head}</tr>
</thead>
<tbody>{table_rows}</tbody>
</table>
</section>

<section>
<h2>결과 일관성 및 일치 여부</h2>
<p>ChatGPT 3회 분류 일관성:
<span class="success">{"일치" if consistent else "불일치"}</span></p>
<p>RuleCheck와 ChatGPT의 분류 결과:
<span class="success">{"일치" if agreement else "불일치"}</span></p>
</section>

<section>
<h2>실험 범위 및 한계</h2>
<p>본 실험은 가상 보안 점검 기록을 대상으로 수행했습니다.</p>
<p>정밀도 및 재현율 등의 이진 분류 지표는
정답과 예측이 모두 확정된 항목을 기준으로 계산했습니다.</p>
<p>실제 취약점 탐지 및 침투테스트 성능을 의미하지 않습니다.</p>
<p>SecLab Taskflow Agent는 구조 분석 대상으로만 활용했습니다.</p>
<p>ChatGPT 응답 시간은 측정하지 않았습니다.</p>
</section>
</body>
</html>"""

    (OUTPUT / "comparison.html").write_text(
        html, encoding="utf-8"
    )

    print("=" * 60)
    print("RuleCheck AI / 비AI 비교 평가")
    print("=" * 60)

    for row in summaries:
        print(
            f'{row["도구"]}: '
            f'정확도 {row["정확도(%)"]}% / '
            f'오탐률 {row["오탐률(%)"]}% / '
            f'미탐률 {row["미탐률(%)"]}%'
        )

    print("-" * 60)
    print("ChatGPT 3회 분류 일관성:", consistent)
    print("RuleCheck와 ChatGPT 일치:", agreement)
    print("JSON:", OUTPUT / "comparison.json")
    print("HTML:", OUTPUT / "comparison.html")


if __name__ == "__main__":
    main()
