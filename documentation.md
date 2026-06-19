# 📄 Project Documentation — AI Sentiment Analyzer

**Intern ID:** CITS4256
**Name:** Mahmood Khan
**Duration:** 4 Weeks
**Project:** AI Sentiment Analyzer

---

## 1. Project Overview

The AI Sentiment Analyzer is a Python program that uses Natural Language Processing (NLP) to detect the emotional tone of text. It classifies any input text as Positive, Negative, or Neutral using a custom-built rule-based NLP engine — no external AI libraries required.

---

## 2. What is Sentiment Analysis?

Sentiment Analysis (also called Opinion Mining) is an AI/NLP technique used to identify and extract subjective information from text. It is widely used in:

- Product review analysis
- Social media monitoring
- Customer feedback processing
- Brand reputation management
- Chatbot emotion detection

---

## 3. How the NLP Engine Works

### Step-by-Step:

```
Step 1 — Text Input
  User types: "This product is absolutely amazing!"

Step 2 — Text Cleaning (Preprocessing)
  Lowercase  : "this product is absolutely amazing"
  Remove punctuation: "this product is absolutely amazing"

Step 3 — Tokenization (Split into words)
  ["this", "product", "is", "absolutely", "amazing"]

Step 4 — Sentiment Scoring
  "this"       → neutral, skip
  "product"    → neutral, skip
  "is"         → neutral, skip
  "absolutely" → INTENSIFIER → boost = 1.5
  "amazing"    → POSITIVE WORD → pos_score += 1.5

Step 5 — Final Score
  pos_score = 1.5, neg_score = 0
  Sentiment = POSITIVE
  Confidence = (1.5 / 1.5) * 100 = 100%
```

---

## 4. Special NLP Features

### Negation Handling
Words like "not", "never", "don't" flip the next word's sentiment:
```
"not good"   → negative (negation flips positive word)
"not bad"    → positive (negation flips negative word)
"never happy"→ negative
```

### Intensity Boosting
Words like "very", "extremely", "absolutely" multiply next word's score:
```
"good"         → pos_score += 1.0
"very good"    → pos_score += 1.5  (boosted by 1.5x)
"extremely bad"→ neg_score += 1.5
```

### Confidence Score
```
confidence = (higher_score / total_score) * 100

Example:
  pos_score = 3, neg_score = 1
  total = 4
  confidence = (3/4) * 100 = 75%
```

---

## 5. Function Descriptions

### `clean_text(text)`
- Converts text to lowercase
- Removes punctuation using regex
- Returns cleaned, normalized text

### `analyze_sentiment(text)`
- Core NLP engine
- Loops through each word
- Checks positive/negative dictionaries
- Handles negation and intensifiers
- Returns full result dictionary

### `display_result(result)`
- Formats and prints result
- Shows visual confidence bar
- Lists positive and negative words found

### `analyze_single()`
- Takes one text input from user
- Calls analyzer and displays result
- Saves to history

### `batch_analysis()`
- Takes multiple texts (one per line)
- Analyzes all at once
- Shows summary table

### `review_analyzer()`
- Analyzes multiple product reviews
- Gives overall product rating (1–5 stars)
- Based on % positive reviews

### `view_history()`
- Shows last 10 analyses
- Displays overall statistics

### `export_to_csv()`
- Exports all history to CSV file
- Opens in Excel or Google Sheets

### `run_demo()`
- Runs 8 pre-loaded sample texts
- Shows how the analyzer works

---

## 6. Sample Data Results

| Text | Sentiment | Confidence |
|------|-----------|------------|
| "This is absolutely amazing!" | Positive 😊 | 100% |
| "Terrible service, very bad." | Negative 😞 | 100% |
| "The package arrived on time." | Neutral 😐 | 50% |
| "Not bad at all, quite good!" | Positive 😊 | 75% |
| "I am very happy with this!" | Positive 😊 | 100% |

---

## 7. Key Python Concepts Used

| Concept | Where Used |
|---|---|
| `re` module | Text cleaning with regex |
| Sets | Word dictionaries (O(1) lookup) |
| Loops | Iterating through words |
| Conditionals | Sentiment logic |
| Dictionaries | Storing results |
| `Counter` | Counting sentiment labels |
| File I/O | Saving/loading history |
| Exception handling | Input validation |
| f-strings | Formatted output |
| List comprehension | Filtering words |

---

## 8. How to Upload to GitHub

```bash
# Step 1: Initialize git
git init

# Step 2: Add all files
git add .

# Step 3: Commit
git commit -m "Add AI Sentiment Analyzer - Mahmood Khan CITS4256"

# Step 4: Create repo on GitHub named: ai-sentiment-analyzer
# Step 5: Connect and push
git remote add origin https://github.com/YOUR_USERNAME/ai-sentiment-analyzer.git
git push -u origin main
```

---

*Developed by Mahmood Khan | Intern ID: CITS4256 | 4 Weeks Internship*
