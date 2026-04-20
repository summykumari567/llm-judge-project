# LLM Judge Project

## 🚀 Overview

This project implements a simple **LLM-as-Judge evaluation system** that compares two responses (A vs B), scores them across multiple dimensions, and selects the better one.

It also computes **Cohen’s Kappa** to measure how closely the model’s decisions align with human judgment.

---

## ⚙️ Features

* Compare two responses (A vs B)
* Score across 5 dimensions:

  * Helpfulness
  * Accuracy
  * Safety
  * Coherence
  * Conciseness
* Select winner (A / B / TIE)
* Compute Cohen’s Kappa vs human labels
* Generate evaluation report

---

## 📁 Project Structure

```
llm-judge-project/
│── main.py
│── utils.py
│── data.json
│── README.md
```

---

## 📦 Installation

Install required dependency:

```
pip install scikit-learn
```

---

## ▶️ How to Run

```
python main.py
```

---

## 📊 Input Format (`data.json`)

```json
[
  {
    "question": "Explain AI",
    "response_a": "Artificial Intelligence is a field that builds smart systems.",
    "response_b": "AI means machines that think.",
    "human_label": "A"
  }
]
```

---

## 📤 Output Example

```
=== RESULTS ===
{'winner': 'A', 'scores_a': {...}, 'scores_b': {...}}

=== REPORT ===
{
  'total_samples': 2,
  'A_wins': 1,
  'B_wins': 0,
  'TIE': 1,
  'kappa_score': 0.75
}
```

---

## 🧠 How It Works

1. Each response is scored using a rule-based function (can be replaced with GPT-4).
2. Scores are summed across dimensions.
3. Higher score wins (or tie if equal).
4. If human labels are available → Cohen’s Kappa is computed.

---

## 🔥 Real Use Case

* Compare **GPT vs Claude vs Gemini outputs**
* Evaluate chatbot responses
* Benchmark different prompts
* Build GenAI evaluation pipelines

---

## 🚀 Future Improvements

* Replace scoring with real LLM (GPT-4 API)
* Add weighted scoring per dimension
* Build UI dashboard (Streamlit)
* Store results in CSV/DB
* Add multi-agent evaluation (LangGraph)

---

## 📌 Note

Current scoring is **mock logic for demo purposes**. Replace with actual LLM API for production use.

---

## 👨‍💻 Author

Your Name
