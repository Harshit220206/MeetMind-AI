import re
import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)


# ==========================================
# AI SUMMARIZATION MODEL
# ==========================================

MODEL_NAME = "sshleifer/distilbart-cnn-12-6"

print("Loading AI Summarization Model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

print("AI Summarization Model Loaded Successfully!")


# ==========================================
# 1. MEETING SUMMARY
# ==========================================

def generate_summary(transcript):

    if not transcript or not transcript.strip():
        return "No transcript available."

    try:

        inputs = tokenizer(
            transcript,
            return_tensors="pt",
            max_length=1024,
            truncation=True
        )

        with torch.no_grad():

            summary_ids = model.generate(
                inputs["input_ids"],
                max_new_tokens=120,
                min_length=15,
                num_beams=4,
                early_stopping=True
            )

        summary = tokenizer.decode(
            summary_ids[0],
            skip_special_tokens=True
        )

        return summary.strip()

    except Exception as error:

        print("Summary Error:", error)

        return "Unable to generate meeting summary."


# ==========================================
# 2. ACTION ITEMS EXTRACTION
# ==========================================

def extract_action_items(transcript):

    action_items = []

    patterns = [
        r"[^.!?\n]*\bwill\b[^.!?\n]*",
        r"[^.!?\n]*\bshould\b[^.!?\n]*",
        r"[^.!?\n]*\bassigned to\b[^.!?\n]*",
        r"[^.!?\n]*\bresponsible for\b[^.!?\n]*",
        r"[^.!?\n]*\bhas to\b[^.!?\n]*",
        r"[^.!?\n]*\bneed to\b[^.!?\n]*"
    ]

    for pattern in patterns:

        matches = re.findall(
            pattern,
            transcript,
            re.IGNORECASE
        )

        for match in matches:

            item = match.strip()

            if item and item not in action_items:
                action_items.append(item)

    return action_items


# ==========================================
# 3. DECISIONS EXTRACTION
# ==========================================

def extract_decisions(transcript):

    decisions = []

    patterns = [
        r"[^.!?\n]*\bdecided to\b[^.!?\n]*",
        r"[^.!?\n]*\bdecision was\b[^.!?\n]*",
        r"[^.!?\n]*\bagreed to\b[^.!?\n]*",
        r"[^.!?\n]*\bfinalized\b[^.!?\n]*",
        r"[^.!?\n]*\bselected\b[^.!?\n]*",
        r"[^.!?\n]*\bwe will use\b[^.!?\n]*"
    ]

    for pattern in patterns:

        matches = re.findall(
            pattern,
            transcript,
            re.IGNORECASE
        )

        for match in matches:

            decision = match.strip()

            if decision and decision not in decisions:
                decisions.append(decision)

    return decisions


# ==========================================
# 4. DEADLINE EXTRACTION
# ==========================================

def extract_deadlines(transcript):

    deadlines = []

    patterns = [
        r"[^.!?\n]*\bby\s+(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|tomorrow|today|next week|\d{1,2}(?:st|nd|rd|th)?\s+\w+)[^.!?\n]*",

        r"[^.!?\n]*\bbefore\s+(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|tomorrow|today|next week|\d{1,2}(?:st|nd|rd|th)?\s+\w+)[^.!?\n]*",

        r"[^.!?\n]*\bon\s+(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|tomorrow|today|next week)[^.!?\n]*"
    ]

    for pattern in patterns:

        matches = re.findall(
            pattern,
            transcript,
            re.IGNORECASE
        )

        for match in matches:

            deadline = match.strip()

            if deadline and deadline not in deadlines:
                deadlines.append(deadline)

    return deadlines


# ==========================================
# 5. COMPLETE MEETING ANALYSIS
# ==========================================

def analyze_meeting(transcript):

    if not transcript or not transcript.strip():

        return {
            "summary": "",
            "action_items": [],
            "decisions": [],
            "deadlines": []
        }

    print("Analyzing Meeting Transcript...")

    summary = generate_summary(transcript)

    action_items = extract_action_items(transcript)

    decisions = extract_decisions(transcript)

    deadlines = extract_deadlines(transcript)

    result = {

        "summary": summary,

        "action_items": action_items,

        "decisions": decisions,

        "deadlines": deadlines

    }

    print("Meeting Analysis Completed Successfully!")

    return result


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    sample_transcript = """
    Good morning everyone.

    Today we discussed our MeetMind AI project.

    Rahul will complete the front end by Friday.

    Aman will handle the backend.

    Development we decided to use Python and FastAPI.

    Our next meeting will be on Wednesday.

    Thank you.
    """

    result = analyze_meeting(sample_transcript)

    print("\n========== MEETING ANALYSIS ==========")

    print("\nSUMMARY:")
    print(result["summary"])

    print("\nACTION ITEMS:")

    for item in result["action_items"]:
        print("-", item)

    print("\nDECISIONS:")

    for decision in result["decisions"]:
        print("-", decision)

    print("\nDEADLINES:")

    for deadline in result["deadlines"]:
        print("-", deadline)