from collections import Counter


def compare_targets(targets):
    comparison = []

    for target in targets:
        counts = Counter(
            item["status"]
            for item in target["results"]
        )

        total = len(target["results"])
        normal = counts["정상"]
        warning = counts["개선 필요"]
        unknown = counts["판단 보류"]

        reviewed = normal + warning

        coverage = round(
            reviewed / total * 100, 2
        ) if total else 0

        comparison.append({
            "name": target["name"],
            "total": total,
            "normal": normal,
            "warning": warning,
            "unknown": unknown,
            "coverage": coverage
        })

    return comparison
