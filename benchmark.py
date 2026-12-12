import json
from pathlib import Path
from time import perf_counter

from core.analyzer import analyze
from core.normalizer import normalize
from core.evaluator import evaluate
from core.evaluator import confusion_matrix
from core.evaluation_report import save_evaluation_html


BASE_DIR = Path(__file__).resolve().parent


def run_cases(cases):
    predicted = []

    for case in cases:
        results = analyze(normalize(case["data"]))

        predicted.extend(
            item["status"] for item in results
        )

    return predicted


def main():
    path = BASE_DIR / "samples/evaluation.json"

    with path.open(encoding="utf-8") as f:
        cases = json.load(f)

    expected = []

    for case in cases:
        expected.extend(case["expected"])

    predicted = run_cases(cases)

    metrics = evaluate(expected, predicted)

    repeat = 100
    consistent = True

    start = perf_counter()

    for _ in range(repeat):
        if run_cases(cases) != predicted:
            consistent = False

    elapsed = perf_counter() - start

    metrics["repeat"] = repeat
    metrics["average_time_ms"] = round(
        elapsed / repeat * 1000, 4
    )
    metrics["consistent"] = consistent

    print("=" * 55)
    print("RuleCheck 성능 평가 결과")
    print("=" * 55)

    labels = {
        "total": "전체 평가 건수",
        "correct": "정확한 분류 건수",
        "accuracy": "전체 분류 정확도(%)",
        "precision": "정밀도(%)",
        "recall": "재현율(%)",
        "fpr": "오탐률(%)",
        "fnr": "미탐률(%)",
        "f1_score": "F1-Score(%)",
        "coverage": "분석 가능 비율(%)",
        "deferred": "판단 보류 건수",
        "known_deferred": "정답이 확정된 사례의 판단 보류",
        "unknown_accuracy": "판단 보류 분류 정확도(%)",
        "repeat": "반복 횟수",
        "average_time_ms": "평균 실행 시간(ms)",
        "consistent": "결과 일관성"
    }

    for key, value in metrics.items():
        print(f"{labels.get(key, key)}: {value}")

    output = BASE_DIR / "reports/benchmark"
    output.mkdir(parents=True, exist_ok=True)

    report = {
        "dataset": "가상 평가 데이터",
        "scope": "보안 설정 기록 분류 성능",
        "confusion_matrix": confusion_matrix(expected, predicted),
        "metrics": metrics
    }

    path = output / "evaluation.json"

    path.write_text(
        json.dumps(report, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )

    print("\n성능 평가 보고서:", path)
    html_path = save_evaluation_html(report, output)
    print("HTML 성능 평가 보고서:", html_path)


if __name__ == "__main__":
    main()
