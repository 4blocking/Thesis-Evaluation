import json
import requests
import time
from sklearn.metrics import precision_score, recall_score, f1_score

API_URL = "http://localhost:8000/api/chat"
GROUND_TRUTH_FILE = "ground_truth_100_sources_llm.json"

with open(GROUND_TRUTH_FILE) as f:
    ground_truth = json.load(f)

results = []
global_y_true = []
global_y_pred = []
total_time = 0.0

for query_id, entry in ground_truth.items():
    query_text = entry["query"]
    expected = set(entry["datasets"])

    print(f"\n[{query_id}] Query: {query_text}")
    try:
        start_time = time.time()
        response = requests.post(API_URL, json={"query": query_text}, timeout=60)
        duration = time.time() - start_time

        response.raise_for_status()
        response_json = response.json()
        print(f"[{query_id}] LLM Response:\n{json.dumps(response_json, indent=2)}")
        predicted = set([src["path"].split("/")[-1] for src in response_json["response"]["sources"]])

    except Exception as e:
        print(f"[{query_id}] Error: {e}")
        predicted = set()
        duration = 0.0

    all_keys = sorted(expected | predicted)
    y_true = [1 if k in expected else 0 for k in all_keys]
    y_pred = [1 if k in predicted else 0 for k in all_keys]

    global_y_true.extend(y_true)
    global_y_pred.extend(y_pred)
    total_time += duration

    results.append({
        "query_id": query_id,
        "query": query_text,
        "expected": list(expected),
        "predicted": list(predicted),
        "precision": round(precision_score(y_true, y_pred, zero_division=0), 2),
        "recall": round(recall_score(y_true, y_pred, zero_division=0), 2),
        "f1": round(f1_score(y_true, y_pred, zero_division=0), 2),
        "time_sec": round(duration, 2),
    })
    print(f"[{query_id}] Sleeping for 25 seconds to respect TPM limits...")
    time.sleep(25)

final_precision = precision_score(global_y_true, global_y_pred, zero_division=0)
final_recall = recall_score(global_y_true, global_y_pred, zero_division=0)
final_f1 = f1_score(global_y_true, global_y_pred, zero_division=0)
average_time = total_time / len(results) if results else 0

with open("llm_eval_results_phase2.3_o3.json", "w") as f:
    json.dump({
        "system_metrics": {
            "precision": round(final_precision, 2),
            "recall": round(final_recall, 2),
            "f1": round(final_f1, 2),
            "avg_response_time": round(average_time, 2)
        },
        "queries": results
    }, f, indent=2)

print("\nEvaluation complete. Results saved to eval_results_phase1.json")
