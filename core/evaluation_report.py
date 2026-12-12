from pathlib import Path
from html import escape


def save_evaluation_html(report, output_dir):
    metrics = report["metrics"]
    matrix = report["confusion_matrix"]

    cards = [
        ("분류 정확도", metrics["accuracy"], "%"),
        ("오탐률", metrics["fpr"], "%"),
        ("미탐률", metrics["fnr"], "%"),
        ("분석 가능 비율", metrics["coverage"], "%"),
        ("평균 실행 시간", metrics["average_time_ms"], "ms"),
        ("반복 실행", metrics["repeat"], "회")
    ]

    card_html = ""

    for name, value, unit in cards:
        display = "N/A" if value is None else f"{value}{unit}"

        card_html += f"""
        <div class="card">
            <div class="label">{escape(name)}</div>
            <div class="number">{escape(display)}</div>
        </div>
        """

    labels = ["정상", "개선 필요", "판단 보류"]
    matrix_rows = ""

    for actual in labels:
        cells = ""

        for predicted in labels:
            value = matrix[actual][predicted]

            css = "correct" if actual == predicted else ""

            cells += f'<td class="{css}">{value}</td>'

        matrix_rows += (
            f"<tr><th>{actual}</th>{cells}</tr>"
        )

    metric_rows = ""

    for key, value in metrics.items():
        metric_rows += (
            f"<tr><td>{escape(str(key))}</td>"
            f"<td>{escape(str(value))}</td></tr>"
        )

    content = f"""
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RuleCheck 성능 평가 보고서</title>

<style>
body {{
    font-family: sans-serif;
    background: #f1f5f9;
    color: #1e293b;
    margin: 0;
    padding: 35px;
}}

.container {{
    max-width: 1200px;
    margin: auto;
}}

.header {{
    background: #0f172a;
    color: white;
    padding: 30px;
    border-radius: 12px;
}}

.cards {{
    display: grid;
    grid-template-columns:
        repeat(auto-fit, minmax(180px, 1fr));
    gap: 16px;
    margin: 25px 0;
}}

.card {{
    background: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}}

.label {{
    color: #64748b;
    font-size: 15px;
}}

.number {{
    font-size: 30px;
    font-weight: bold;
    color: #2563eb;
    margin-top: 10px;
}}

.section {{
    background: white;
    padding: 25px;
    margin-top: 20px;
    border-radius: 12px;
}}

table {{
    width: 100%;
    border-collapse: collapse;
}}

th, td {{
    padding: 14px;
    border: 1px solid #cbd5e1;
    text-align: center;
}}

th {{
    background: #1e293b;
    color: white;
}}

.correct {{
    background: #dcfce7;
    color: #166534;
    font-weight: bold;
}}

.notice {{
    background: #fffbeb;
    border-left: 5px solid #d97706;
    padding: 20px;
    margin-top: 25px;
    line-height: 1.8;
}}
</style>
</head>

<body>
<div class="container">

<div class="header">
    <h1>RuleCheck v1.0</h1>
    <p>비AI 규칙 기반 분석 도구 성능 평가</p>
</div>

<div class="cards">
    {card_html}
</div>

<div class="section">
<h2>혼동행렬</h2>

<table>
<tr>
<th>실제 정답 / 예측 결과</th>
<th>정상</th>
<th>개선 필요</th>
<th>판단 보류</th>
</tr>

{matrix_rows}
</table>
</div>

<div class="section">
<h2>상세 성능 평가 결과</h2>

<table>
<tr><th>평가 지표</th><th>측정값</th></tr>
{metric_rows}
</table>
</div>

<div class="notice">
<strong>실험 범위 및 한계</strong><br>
본 실험은 사전에 정답을 정의한 가상 보안 설정 데이터를
대상으로 수행하였다.<br>
정밀도, 재현율, 오탐률 및 미탐률은 판단 보류를
제외한 이진 분류 결과를 기준으로 계산하였다.<br>
실제 침투테스트 성공률이나 실제 취약점 탐지 성능을
의미하지 않는다.<br>
프로그램 실행 과정에서 AI 모델과 외부 AI API는
사용하지 않았다.
</div>

</div>
</body>
</html>
"""

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    path = output_dir / "evaluation.html"
    path.write_text(content, encoding="utf-8")

    return path
