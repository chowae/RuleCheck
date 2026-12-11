import json
from core.analyzer import analyze

with open("samples/demo.json", encoding="utf-8") as f:
    samples = json.load(f)

print("=" * 50)
print("RuleCheck v0.1")
print("비AI 규칙 기반 보안 분석 도구")
print("=" * 50)

for sample in samples:
    print("\n분석 대상:", sample["name"])

    for result in analyze(sample):
        print(
            result["check"],
            "|", result["status"],
            "|", result["reason"]
        )
