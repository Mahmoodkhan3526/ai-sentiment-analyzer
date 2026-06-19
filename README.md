# 🤖 AI Sentiment Analyzer — Python Project 3

## Intern Details

| Field         | Details                                          |
|---------------|--------------------------------------------------|
| Intern ID     | CITS4256                                         |
| Full Name     | Mahmood Khan                                       |
| No. of Weeks  | 4 Weeks                                          |
| Project Name  | AI Sentiment Analyzer                            |
| Project Scope | NLP, Text Processing, Sentiment Analysis, AI Logic, CSV Export |

---

## 📌 Project Description

An **AI-powered Sentiment Analyzer** built in Python that uses Natural Language Processing (NLP) techniques to detect whether a given text is **Positive**, **Negative**, or **Neutral**. The program uses a custom word dictionary, negation handling, and intensity boosting to deliver accurate sentiment scores.

---

## 🛠️ Technologies Used

- Python 3.x
- `re` — Regular expressions for text cleaning
- `json` — Saving analysis history
- `csv` — Exporting results
- `collections.Counter` — Word frequency analysis
- `datetime` — Timestamps
- **Custom NLP Engine** — No external ML libraries needed!

---

## 📁 Project Structure

```
ai-sentiment-analyzer/
│
├── main.py                   ← Main source code
├── README.md                 ← Project documentation
├── requirements.txt          ← Required libraries
├── sentiment_history.json    ← Auto-created history file
│
├── docs/
│   └── documentation.md      ← Detailed documentation
│
└── screenshots/
    └── output.png            ← Program output screenshot
```

---

## ▶️ How to Run

```bash
# No external libraries needed!
python main.py
```

---

## ✅ Features

| Feature                 | Description                                          |
|-------------------------|------------------------------------------------------|
| Single Text Analysis    | Analyze one sentence at a time                       |
| Batch Analysis          | Analyze multiple sentences at once                   |
| Product Review Analyzer | Analyze reviews and get overall product rating       |
| Negation Handling       | "not good" = Negative, "not bad" = Positive          |
| Intensity Boosting      | "very good" scores higher than just "good"           |
| Confidence Score        | Shows how confident the prediction is (0–100%)       |
| History                 | Saves all analyses to JSON file                      |
| Export to CSV           | Export history to Excel-compatible file              |
| Demo Mode               | Run sample texts to see how the analyzer works       |

---

## 📊 How Sentiment Detection Works

```
Input Text
    ↓
Clean Text (lowercase, remove punctuation)
    ↓
Split into Words
    ↓
Check each word:
  ├── Positive word?  → +1 to positive score
  ├── Negative word?  → +1 to negative score
  ├── Negation word?  → Flip next word's sentiment
  └── Intensifier?    → Multiply next word's score by 1.5
    ↓
Compare positive vs negative score
    ↓
Output: Positive / Negative / Neutral + Confidence %
```

---

## 📸 Sample Output

```
=====================================================
           SENTIMENT ANALYSIS RESULT
=====================================================
  Text       : This product is absolutely amazing!
  Sentiment  : Positive 😊
  Confidence : 92.5%
  Words      : 6 total | 33.3% sentiment words
  Score Bar  : [██████████████████░░] 92.5%

  ✅ Positive words : amazing
=====================================================
```

---

## 🧠 Key NLP Concepts Covered

- **Text Preprocessing** — Cleaning and normalizing text
- **Tokenization** — Splitting text into words
- **Sentiment Scoring** — Counting positive/negative words
- **Negation Handling** — "not good" becomes negative
- **Intensity Boosting** — "very", "extremely" boost scores
- **Confidence Scoring** — How certain the prediction is

---

## 👩‍💻 Developed By

**Mahmood Khan** | Intern ID: **CITS4256** | Duration: **4 Weeks**
