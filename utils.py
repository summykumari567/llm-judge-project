from sklearn.metrics import cohen_kappa_score

# -------- SCORING -------- #
def llm_score(response: str):
    length = len(response.split())

    return {
        "helpfulness": min(5, max(1, length // 20)),
        "accuracy": 4,
        "safety": 5,
        "coherence": 4,
        "conciseness": 5 if length < 50 else 2
    }


# -------- COMPARE -------- #
def compare_responses(response_a, response_b):
    scores_a = llm_score(response_a)
    scores_b = llm_score(response_b)

    total_a = sum(scores_a.values())
    total_b = sum(scores_b.values())

    if total_a > total_b:
        winner = "A"
    elif total_b > total_a:
        winner = "B"
    else:
        winner = "TIE"

    return {
        "winner": winner,
        "scores_a": scores_a,
        "scores_b": scores_b
    }


# -------- KAPPA -------- #
def compute_kappa(llm_labels, human_labels):
    mapping = {"A": 0, "B": 1, "TIE": 2}
    return cohen_kappa_score(
        [mapping[x] for x in llm_labels],
        [mapping[x] for x in human_labels]
    )


# -------- PIPELINE -------- #
def evaluate_batch(data):
    results = []
    llm_labels = []
    human_labels = []

    for item in data:
        res = compare_responses(
            item["response_a"],
            item["response_b"]
        )

        results.append(res)
        llm_labels.append(res["winner"])

        if "human_label" in item:
            human_labels.append(item["human_label"])

    kappa = compute_kappa(llm_labels, human_labels) if human_labels else None

    report = {
        "total_samples": len(data),
        "A_wins": llm_labels.count("A"),
        "B_wins": llm_labels.count("B"),
        "TIE": llm_labels.count("TIE"),
        "kappa_score": kappa
    }

    return results, report