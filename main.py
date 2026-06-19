# ============================================================
#  PROJECT 3 : AI SENTIMENT ANALYZER
#  Intern ID  : CITS4256
#  Name       : Mahmood Khan
#  Duration   : 4 Weeks
#  Domain     : Python Development / AI & NLP
# ============================================================

# ---- IMPORTING REQUIRED LIBRARIES ----
import json                          # For saving results
import csv                           # For exporting data
import os                            # For file operations
import re                            # For text cleaning (Regular Expressions)
from datetime import datetime        # For timestamps
from collections import Counter      # For word frequency counting

# ============================================================
#  SENTIMENT WORD DICTIONARIES
#  These are lists of words that help us determine if a
#  sentence is Positive, Negative, or Neutral.
#  This is the core of our AI/NLP logic.
# ============================================================

POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "wonderful", "fantastic",
    "awesome", "love", "happy", "best", "brilliant", "superb", "perfect",
    "beautiful", "nice", "pleasant", "enjoy", "enjoyed", "like", "liked",
    "impressive", "outstanding", "positive", "recommend", "satisfied",
    "delightful", "exciting", "helpful", "kind", "friendly", "polite",
    "clean", "fast", "quick", "easy", "smooth", "comfortable", "fresh",
    "delicious", "tasty", "yummy", "incredible", "magnificent", "splendid",
    "joyful", "cheerful", "thankful", "grateful", "proud", "glad", "win",
    "winner", "success", "successful", "correct", "right", "cool", "fun"
}

NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "horrible", "worst", "hate", "disgusting",
    "poor", "disappointing", "disappointed", "disappointed", "annoying",
    "annoyed", "frustrated", "frustrating", "boring", "bored", "useless",
    "waste", "ugly", "dirty", "slow", "difficult", "hard", "broken",
    "damaged", "defective", "wrong", "incorrect", "rude", "unfriendly",
    "expensive", "overpriced", "fake", "fraud", "scam", "problem", "issue",
    "fail", "failed", "failure", "error", "bug", "crash", "sad", "unhappy",
    "angry", "upset", "regret", "terrible", "dreadful", "pathetic", "lousy",
    "inferior", "unacceptable", "ridiculous", "never", "horrible", "mess"
}

# Negation words — flip the sentiment
NEGATION_WORDS = {"not", "no", "never", "neither", "nor", "cannot", "can't",
                  "don't", "doesn't", "didn't", "won't", "wasn't", "isn't",
                  "aren't", "weren't", "shouldn't", "wouldn't", "couldn't"}

# Intensifier words — boost the sentiment score
INTENSIFIERS = {"very", "really", "extremely", "absolutely", "totally",
                "completely", "highly", "so", "too", "quite", "super"}

# File to save analysis history
HISTORY_FILE = "sentiment_history.json"


# ============================================================
#  FUNCTION 1 : CLEAN TEXT
#  Removes punctuation, converts to lowercase.
#  This is called "Text Preprocessing" in NLP.
# ============================================================
def clean_text(text):
    text = text.lower()                          # Convert to lowercase
    text = re.sub(r"[^\w\s']", " ", text)        # Remove punctuation except apostrophes
    text = re.sub(r"\s+", " ", text).strip()     # Remove extra spaces
    return text


# ============================================================
#  FUNCTION 2 : ANALYZE SENTIMENT
#  Core NLP logic — analyzes text and returns:
#  - Sentiment label (Positive / Negative / Neutral)
#  - Confidence score (0–100%)
#  - Positive/Negative word counts
#  - Key words found
# ============================================================
def analyze_sentiment(text):
    if not text.strip():
        return None

    cleaned = clean_text(text)
    words   = cleaned.split()

    pos_score   = 0    # Positive word count
    neg_score   = 0    # Negative word count
    pos_words   = []   # List of positive words found
    neg_words   = []   # List of negative words found
    negated     = False
    boost       = 1.0  # Multiplier for intensifiers

    for i, word in enumerate(words):
        # Check for negation words — they flip next word's sentiment
        if word in NEGATION_WORDS:
            negated = True
            continue

        # Check for intensifiers — they boost the score
        if word in INTENSIFIERS:
            boost = 1.5
            continue

        # Check if word is positive
        if word in POSITIVE_WORDS:
            if negated:
                neg_score += 1 * boost   # "not good" = negative
                neg_words.append(f"not {word}")
            else:
                pos_score += 1 * boost
                pos_words.append(word)
            negated = False
            boost = 1.0

        # Check if word is negative
        elif word in NEGATIVE_WORDS:
            if negated:
                pos_score += 1 * boost   # "not bad" = positive
                pos_words.append(f"not {word}")
            else:
                neg_score += 1 * boost
                neg_words.append(word)
            negated = False
            boost = 1.0

        else:
            negated = False   # Reset negation after non-sentiment word

    # Calculate total score and confidence
    total = pos_score + neg_score

    if total == 0:
        sentiment   = "Neutral 😐"
        confidence  = 50.0
        label       = "NEUTRAL"
    else:
        confidence = (max(pos_score, neg_score) / total) * 100

        if pos_score > neg_score:
            sentiment  = "Positive 😊"
            label      = "POSITIVE"
        elif neg_score > pos_score:
            sentiment  = "Negative 😞"
            label      = "NEGATIVE"
        else:
            sentiment  = "Neutral 😐"
            label      = "NEUTRAL"
            confidence = 50.0

    # Count total words and sentiment words
    word_count  = len(words)
    sent_ratio  = round((total / word_count) * 100, 1) if word_count > 0 else 0

    return {
        "text":         text,
        "cleaned_text": cleaned,
        "sentiment":    sentiment,
        "label":        label,
        "confidence":   round(confidence, 1),
        "pos_score":    round(pos_score, 2),
        "neg_score":    round(neg_score, 2),
        "pos_words":    pos_words,
        "neg_words":    neg_words,
        "word_count":   word_count,
        "sent_ratio":   sent_ratio,
        "timestamp":    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


# ============================================================
#  FUNCTION 3 : DISPLAY RESULT
#  Prints analysis result in a nicely formatted way.
# ============================================================
def display_result(result):
    if not result:
        print("  [Error] Empty text provided.")
        return

    print("\n" + "="*55)
    print("           SENTIMENT ANALYSIS RESULT")
    print("="*55)
    print(f"  Text       : {result['text'][:60]}{'...' if len(result['text'])>60 else ''}")
    print(f"  Sentiment  : {result['sentiment']}")
    print(f"  Confidence : {result['confidence']}%")
    print(f"  Words      : {result['word_count']} total | {result['sent_ratio']}% sentiment words")

    # Visual confidence bar
    bar_len  = int(result['confidence'] / 5)
    bar      = "█" * bar_len + "░" * (20 - bar_len)
    print(f"  Score Bar  : [{bar}] {result['confidence']}%")

    if result['pos_words']:
        print(f"\n  ✅ Positive words : {', '.join(result['pos_words'][:8])}")
    if result['neg_words']:
        print(f"  ❌ Negative words : {', '.join(result['neg_words'][:8])}")

    print("="*55)


# ============================================================
#  FUNCTION 4 : LOAD & SAVE HISTORY
#  Saves each analysis to a JSON file for history.
# ============================================================
def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)

def save_to_history(result):
    history = load_history()
    history.append(result)
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)


# ============================================================
#  FUNCTION 5 : ANALYZE SINGLE TEXT
#  Main feature — user types a sentence and gets result.
# ============================================================
def analyze_single():
    print("\n" + "="*50)
    print("         ANALYZE SINGLE TEXT")
    print("="*50)
    text = input("  Enter text to analyze:\n  > ").strip()

    if not text:
        print("  [Error] Please enter some text.")
        return

    result = analyze_sentiment(text)
    display_result(result)
    save_to_history(result)
    print("  [Saved] Result added to history.")


# ============================================================
#  FUNCTION 6 : BATCH ANALYSIS
#  Analyze multiple sentences at once.
#  User enters one sentence per line.
# ============================================================
def batch_analysis():
    print("\n" + "="*50)
    print("          BATCH ANALYSIS")
    print("="*50)
    print("  Enter multiple sentences (one per line).")
    print("  Type 'DONE' on a new line when finished.\n")

    texts   = []
    results = []

    while True:
        line = input("  > ").strip()
        if line.upper() == "DONE":
            break
        if line:
            texts.append(line)

    if not texts:
        print("  No texts entered.")
        return

    print(f"\n  Analyzing {len(texts)} texts...\n")

    pos_count = neg_count = neu_count = 0

    print(f"  {'#':<4} {'Sentiment':<14} {'Confidence':>11}  Text")
    print("  " + "-"*65)

    for i, text in enumerate(texts, 1):
        result = analyze_sentiment(text)
        if result:
            results.append(result)
            save_to_history(result)
            short = text[:35] + "..." if len(text) > 35 else text
            print(f"  {i:<4} {result['sentiment']:<14} {result['confidence']:>10}%  {short}")

            if result["label"] == "POSITIVE":
                pos_count += 1
            elif result["label"] == "NEGATIVE":
                neg_count += 1
            else:
                neu_count += 1

    print("  " + "-"*65)
    print(f"\n  Summary: {pos_count} Positive | {neg_count} Negative | {neu_count} Neutral")
    print(f"  Total analyzed: {len(results)}")


# ============================================================
#  FUNCTION 7 : VIEW HISTORY
#  Shows all previously analyzed texts.
# ============================================================
def view_history():
    print("\n" + "="*50)
    print("          ANALYSIS HISTORY")
    print("="*50)

    history = load_history()

    if not history:
        print("  No history found. Analyze some text first!")
        return

    # Show last 10 results
    recent = history[-10:]

    print(f"  Showing last {len(recent)} of {len(history)} total analyses.\n")
    print(f"  {'#':<4} {'Sentiment':<14} {'Conf':>6}  {'Timestamp':<20}  Text")
    print("  " + "-"*75)

    for i, r in enumerate(recent, 1):
        short = r['text'][:30] + "..." if len(r['text']) > 30 else r['text']
        print(f"  {i:<4} {r['sentiment']:<14} {r['confidence']:>5}%  {r['timestamp']:<20}  {short}")

    # Overall stats
    labels = [r["label"] for r in history]
    count  = Counter(labels)
    print("\n  " + "-"*40)
    print(f"  Overall Stats ({len(history)} total):")
    print(f"    Positive : {count.get('POSITIVE',0)}")
    print(f"    Negative : {count.get('NEGATIVE',0)}")
    print(f"    Neutral  : {count.get('NEUTRAL',0)}")


# ============================================================
#  FUNCTION 8 : PRODUCT REVIEW ANALYZER
#  Simulates analyzing customer reviews — a real use case.
# ============================================================
def review_analyzer():
    print("\n" + "="*50)
    print("       PRODUCT REVIEW ANALYZER")
    print("="*50)
    print("  Analyze multiple product reviews and get")
    print("  an overall rating summary.\n")

    reviews = []
    print("  Enter product reviews (type 'DONE' to finish):\n")

    while True:
        line = input(f"  Review {len(reviews)+1}: ").strip()
        if line.upper() == "DONE":
            break
        if line:
            reviews.append(line)

    if not reviews:
        print("  No reviews entered.")
        return

    print(f"\n  Analyzing {len(reviews)} reviews...")

    pos = neg = neu = 0
    total_conf = 0

    for review in reviews:
        result = analyze_sentiment(review)
        if result:
            save_to_history(result)
            total_conf += result["confidence"]
            if result["label"] == "POSITIVE":
                pos += 1
            elif result["label"] == "NEGATIVE":
                neg += 1
            else:
                neu += 1

    total     = pos + neg + neu
    avg_conf  = total_conf / total if total > 0 else 0
    pos_pct   = (pos / total * 100) if total > 0 else 0

    print("\n" + "="*50)
    print("         REVIEW ANALYSIS SUMMARY")
    print("="*50)
    print(f"  Total Reviews    : {total}")
    print(f"  Positive         : {pos} ({pos_pct:.1f}%)")
    print(f"  Negative         : {neg} ({(neg/total*100):.1f}%)")
    print(f"  Neutral          : {neu} ({(neu/total*100):.1f}%)")
    print(f"  Avg Confidence   : {avg_conf:.1f}%")
    print()

    # Overall product rating
    if pos_pct >= 70:
        print("  Overall Rating   : ⭐⭐⭐⭐⭐  Excellent Product!")
    elif pos_pct >= 50:
        print("  Overall Rating   : ⭐⭐⭐⭐    Good Product")
    elif pos_pct >= 30:
        print("  Overall Rating   : ⭐⭐⭐      Average Product")
    else:
        print("  Overall Rating   : ⭐⭐        Poor Product")
    print("="*50)


# ============================================================
#  FUNCTION 9 : EXPORT HISTORY TO CSV
#  Save all analysis history to a CSV file.
# ============================================================
def export_to_csv():
    print("\n" + "="*50)
    print("          EXPORT TO CSV")
    print("="*50)

    history = load_history()
    if not history:
        print("  No history to export.")
        return

    filename = f"sentiment_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    fieldnames = ["timestamp", "text", "label", "sentiment",
                  "confidence", "pos_score", "neg_score", "word_count"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(history)

    print(f"\n  [Exported] {len(history)} records saved to '{filename}'")
    print(f"  Open '{filename}' in Excel or Google Sheets!")


# ============================================================
#  FUNCTION 10 : DEMO — SAMPLE TEXTS
#  Shows pre-loaded examples to demonstrate the analyzer.
# ============================================================
def run_demo():
    print("\n" + "="*55)
    print("          DEMO — SAMPLE ANALYSIS")
    print("="*55)

    demo_texts = [
        "This product is absolutely amazing! I love it so much.",
        "Terrible experience. Very bad quality and poor service.",
        "The package arrived on time.",
        "Not bad at all, quite good actually!",
        "I am very happy with this purchase. Excellent quality!",
        "This is the worst thing I have ever bought. Total waste.",
        "It is okay, nothing special but nothing terrible either.",
        "Extremely fast delivery and very friendly customer support.",
    ]

    print(f"\n  Analyzing {len(demo_texts)} sample texts...\n")
    print(f"  {'Sentiment':<14} {'Conf':>6}  Text")
    print("  " + "-"*65)

    for text in demo_texts:
        result = analyze_sentiment(text)
        if result:
            short = text[:42] + "..." if len(text) > 42 else text
            print(f"  {result['sentiment']:<14} {result['confidence']:>5}%  {short}")

    print("\n  Demo complete! Try analyzing your own text.")


# ============================================================
#  MAIN FUNCTION — Program Entry Point
# ============================================================
def main():
    print("\n" + "="*55)
    print("    AI SENTIMENT ANALYZER — Python Project 3")
    print("    Intern: Mahmood Khan | ID: CITS4256")
    print("="*55)
    print("  Analyzes text and detects: Positive / Negative / Neutral")

    while True:
        print("\n" + "="*55)
        print("                 MAIN MENU")
        print("="*55)
        print("  1. Analyze Single Text")
        print("  2. Batch Analysis (Multiple Texts)")
        print("  3. Product Review Analyzer")
        print("  4. View Analysis History")
        print("  5. Export History to CSV")
        print("  6. Run Demo")
        print("  7. Exit")
        print("="*55)

        choice = input("  Enter your choice (1-7): ").strip()

        if choice == "1":
            analyze_single()
        elif choice == "2":
            batch_analysis()
        elif choice == "3":
            review_analyzer()
        elif choice == "4":
            view_history()
        elif choice == "5":
            export_to_csv()
        elif choice == "6":
            run_demo()
        elif choice == "7":
            print("\n  Thank you for using AI Sentiment Analyzer!")
            print("  — Mahmood Khan | CITS4256\n")
            break
        else:
            print("  [Error] Invalid choice! Please enter 1 to 7.")


# ---- Run the program ----
if __name__ == "__main__":
    main()
