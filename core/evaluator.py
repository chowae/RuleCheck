def percentage(numerator, denominator):
    if denominator == 0:
        return None

    return round(numerator / denominator * 100, 2)


def evaluate(expected, predicted):
    valid = {"정상", "개선 필요", "판단 보류"}

    if len(expected) != len(predicted) or not expected:
        raise ValueError("평가 데이터의 개수가 올바르지 않습니다.")

    if any(value not in valid for value in expected + predicted):
        raise ValueError("지원하지 않는 분류 결과입니다.")

    tp = fp = tn = fn = 0
    correct = 0
    deferred = 0
    unknown_expected = 0
    unknown_correct = 0
    known_deferred = 0

    for actual, result in zip(expected, predicted):

        if actual == result:
            correct += 1

        if result == "판단 보류":
            deferred += 1

        if actual == "판단 보류":
            unknown_expected += 1

            if result == "판단 보류":
                unknown_correct += 1

            continue

        if result == "판단 보류":
            known_deferred += 1
            continue

        if actual == "개선 필요" and result == "개선 필요":
            tp += 1

        elif actual == "정상" and result == "개선 필요":
            fp += 1

        elif actual == "정상" and result == "정상":
            tn += 1

        elif actual == "개선 필요" and result == "정상":
            fn += 1

    return {
        "total": len(expected),
        "correct": correct,
        "TP": tp,
        "FP": fp,
        "TN": tn,
        "FN": fn,
        "accuracy": percentage(correct, len(expected)),
        "precision": percentage(tp, tp + fp),
        "recall": percentage(tp, tp + fn),
        "fpr": percentage(fp, fp + tn),
        "fnr": percentage(fn, fn + tp),
        "f1_score": percentage(2 * tp, 2 * tp + fp + fn),
        "coverage": percentage(len(expected) - deferred, len(expected)),
        "deferred": deferred,
        "known_deferred": known_deferred,
        "unknown_accuracy": percentage(
            unknown_correct, unknown_expected
        )
    }


def confusion_matrix(expected, predicted):
    if len(expected) != len(predicted):
        raise ValueError("평가 데이터 개수가 일치하지 않습니다.")

    labels = ["정상", "개선 필요", "판단 보류"]

    matrix = {
        actual: {result: 0 for result in labels}
        for actual in labels
    }

    for actual, result in zip(expected, predicted):
        if actual not in labels or result not in labels:
            raise ValueError("지원하지 않는 분류 결과입니다.")

        matrix[actual][result] += 1

    return matrix
