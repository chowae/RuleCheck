import json
from pathlib import Path
from html import escape
from collections import Counter
from core.comparator import compare_targets


def build_report(results):
    counts = Counter(
        item["status"]
        for target in results
        for item in target["results"]
    )

    return {
        "product": "RuleCheck",
        "version": "0.7",
        "ai_enabled": False,
        "notice": "입력된 점검 기록에 대한 분석이며 실제 취약점 확인을 의미하지 않습니다.",
        "summary": {
            "targets": len(results),
            "total": sum(counts.values()),
            "normal": counts["정상"],
            "warning": counts["개선 필요"],
            "unknown": counts["판단 보류"]
        },
        "comparison": compare_targets(results),
        "targets": results
    }


def save_json(report, output_dir):
    path = Path(output_dir) / "report.json"

    path.write_text(
        json.dumps(report, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )

    return path


def save_html(report, output_dir):
    path = Path(output_dir) / "report.html"
    summary = report["summary"]
    rows = []

    for target in report["targets"]:
        for result in target["results"]:
            status = result["status"]

            color = {
                "정상": "#15803d",
                "개선 필요": "#b91c1c",
                "판단 보류": "#a16207"
            }.get(status, "#64748b")

            values = [
                target["name"],
                result["rule_id"],
                result["check"],
                result["reason"],
                result["evidence"],
                result["priority"],
                result["impact"],
                result["recommendation"]
            ]

            cells = [
                f"<td>{escape(str(value))}</td>"
                for value in values
            ]

            cells.insert(
                3,
                f'<td style="color:{color};font-weight:bold">'
                f'{escape(status)}</td>'
            )

            rows.append("<tr>" + "".join(cells) + "</tr>")

    comparison_rows = []

    for item in report["comparison"]:
        values = [
            item["name"],
            item["total"],
            item["normal"],
            item["warning"],
            item["unknown"],
            str(item["coverage"]) + "%"
        ]

        cells = [
            f"<td>{escape(str(value))}</td>"
            for value in values
        ]

        comparison_rows.append(
            "<tr>" + "".join(cells) + "</tr>"
        )

    content = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>RuleCheck 분석 보고서</title>
<style>
body {{
    font-family: sans-serif;
    background: #f1f5f9;
    padding: 30px;
    color: #1e293b;
}}
h1 {{ color: #0f172a; }}
.cards {{
    display: flex;
    flex-wrap: wrap;
    gap: 15px;
    margin: 25px 0;
}}
.card {{
    background: white;
    padding: 20px;
    border-radius: 10px;
    flex: 1;
    text-align: center;
}}
.number {{
    font-size: 30px;
    font-weight: bold;
}}
table {{
    width: 100%;
    border-collapse: collapse;
    background: white;
}}
th, td {{
    border: 1px solid #cbd5e1;
    padding: 12px;
    text-align: left;
}}
th {{
    background: #1e293b;
    color: white;
}}
.notice {{
    margin-top: 20px;
    color: #64748b;
}}
</style>
</head>
<body>

<h1>RuleCheck v0.7</h1>
<p>비AI 규칙 기반 보안 분석 보고서</p>

<div class="cards">
<div class="card">
분석 대상
<div class="number">{summary["targets"]}</div>
</div>

<div class="card">
전체 점검
<div class="number">{summary["total"]}</div>
</div>

<div class="card">
정상
<div class="number" style="color:green">
{summary["normal"]}
</div>
</div>

<div class="card">
개선 필요
<div class="number" style="color:red">
{summary["warning"]}
</div>
</div>

<div class="card">
판단 보류
<div class="number" style="color:#a16207">
{summary["unknown"]}
</div>
</div>
</div>


<h2>대상별 비교 분석</h2>

<table>
<tr>
<th>분석 대상</th>
<th>전체 점검</th>
<th>정상</th>
<th>개선 필요</th>
<th>판단 보류</th>
<th>분석 가능 비율</th>
</tr>
{"".join(comparison_rows)}
</table>

<h2>상세 분석 결과</h2>


<table>
<tr>
<th>분석 대상</th>
<th>규칙 번호</th>
<th>점검 항목</th>
<th>분석 상태</th>
<th>판단 근거</th>
<th>입력 증거</th>
<th>개선 우선순위</th>
<th>잠재적 영향</th>
<th>대응 방안</th>
</tr>
{"".join(rows)}
</table>

<p class="notice">{escape(report["notice"])}</p>
<p>AI 모델 및 외부 AI API 미사용</p>

</body>
</html>
"""

    path.write_text(content, encoding="utf-8")
    return path


def generate_reports(results, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    report = build_report(results)

    json_path = save_json(report, output_dir)
    html_path = save_html(report, output_dir)

    return json_path, html_path
