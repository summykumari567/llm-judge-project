from src.evaluator import evaluate_batch
import json

if __name__ == "__main__":
    with open("data/sample.json") as f:
        data = json.load(f)

    results, report = evaluate_batch(data)

    print("\n=== RESULTS ===")
    for r in results:
        print(r)

    print("\n=== REPORT ===")
    print(report)