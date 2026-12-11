import argparse
from pathlib import Path
from core.analyzer import analyze
from core.validator import load_input


def main():
    parser = argparse.ArgumentParser(
        description="RuleCheck 비AI 규칙 기반 보안 분석 도구"
    )

    parser.add_argument(
        "-i", "--input",
        default=str(Path(__file__).resolve().parent / "samples/demo.json"),
        help="분석할 JSON 파일 경로"
    )

    args = parser.parse_args()

    try:
        samples = load_input(args.input)

    except ValueError as error:
        parser.exit(1, f"[오류] {error}\n")

    print("=" * 60)
    print("RuleCheck v0.3")
    print("비AI 규칙 기반 보안 분석 및 영향도 평가 도구")
    print("=" * 60)

    print("입력 파일:", args.input)

    for index, sample in enumerate(samples, start=1):
        print("\n분석 대상:", sample.get("name", f"대상 {index}"))

        for result in analyze(sample):
            print("-" * 60)
            print("규칙 번호:", result["rule_id"])
            print("점검 항목:", result["check"])
            print("분석 상태:", result["status"])
            print("판단 근거:", result["reason"])
            print("입력 증거:", result["evidence"])
            print("개선 우선순위:", result["priority"])
            print("잠재적 영향:", result["impact"])
            print("대응 방안:", result["recommendation"])


if __name__ == "__main__":
    main()
