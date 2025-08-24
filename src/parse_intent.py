import re, argparse, json, sys, os
from typing import Dict, Optional

KNOWN_LINES = {"1","2","3","4","5","6","7","A","B","C","D","E","F","G","J","L","M","N","Q","R","S","W","Z"}

def extract_train(text: str) -> Optional[str]:
    t = text.upper()
    # Look for explicit "<LINE> train" first
    m = re.search(r"\b([A-Z1-7])\s*(?:train)\b", t)
    if m and m.group(1) in KNOWN_LINES:
        return m.group(1)
    # Otherwise look for standalone line token
    tokens = re.findall(r"\b[A-Z1-7]\b", t)
    for tok in tokens:
        if tok in KNOWN_LINES:
            return tok
    return None

def extract_direction(text: str) -> Optional[str]:
    t = text.lower()
    if "downtown" in t:
        return "downtown"
    if "uptown" in t:
        return "uptown"
    m = re.search(r"\b([a-z]+)-bound\b", t)
    if m:
        return m.group(1) + "-bound"
    return None

def extract_reason(text: str) -> Optional[str]:
    t = text.lower()
    m = re.search(r"due to (.*?)(?:[.,;!]|$)", t)
    if m:
        return m.group(1).strip()
    # fallback phrase
    m = re.search(r"because of (.*?)(?:[.,;!]|$)", t)
    if m:
        return m.group(1).strip()
    return None

def classify_status(text: str) -> str:
    t = text.lower()
    if re.search(r"\b(running via|rerout|skipping|over the)\b", t):
        return "reroute"
    if re.search(r"\b(terminate|last stop|no further service|short turn)\b", t):
        return "termination"
    if re.search(r"\b(delay|held momentarily|traffic ahead|signal|congestion|slow speed)\b", t):
        return "delay"
    # default to "info" if unclear
    return "info"

def suggest_next_step(status: str, text: str) -> Optional[str]:
    t = text.lower()
    if status == "delay":
        if "held momentarily" in t or "traffic ahead" in t:
            return "Stay on the train; expect movement shortly."
        return "Consider waiting or transferring at the next major station."
    if status == "reroute":
        return "Follow onboard directions or check the MTA app for the rerouted path."
    if status == "termination":
        return "Exit the train and follow signs for continuing service or alternate lines."
    return None

def parse_transcript(text: str) -> Dict[str, Optional[str]]:
    status = classify_status(text)
    train = extract_train(text)
    direction = extract_direction(text)
    reason = extract_reason(text)
    suggestion = suggest_next_step(status, text)
    return {
        "status": status,
        "train": train,
        "direction": direction,
        "reason": reason,
        "suggestion": suggestion,
        "raw_transcript": text.strip()
    }

def main():
    parser = argparse.ArgumentParser(description="Parse a subway announcement transcript into a structured alert.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", help="Transcript text")
    src.add_argument("--file", help="Path to transcript .txt file")
    args = parser.parse_args()

    if args.file:
        if not os.path.exists(args.file):
            print(f"File not found: {args.file}", file=sys.stderr)
            sys.exit(1)
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = args.text

    result = parse_transcript(text)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
