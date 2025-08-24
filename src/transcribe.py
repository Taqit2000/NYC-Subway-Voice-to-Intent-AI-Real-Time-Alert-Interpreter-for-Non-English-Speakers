import argparse, json, os, sys
import whisper

def transcribe(audio_path: str, model_size: str = "base") -> str:
    """
    Transcribe an audio file using OpenAI Whisper (local).
    Returns the raw transcript string.
    """
    model = whisper.load_model(model_size)
    # fp16=False ensures CPU compatibility
    result = model.transcribe(audio_path, fp16=False)
    return result.get("text", "").strip()

def main():
    parser = argparse.ArgumentParser(description="Transcribe an audio file with Whisper.")
    parser.add_argument("audio_path", help="Path to audio file (wav/mp3/m4a/etc.)")
    parser.add_argument("--model", default="base", help="Whisper model size: tiny | base | small | medium | large")
    args = parser.parse_args()

    if not os.path.exists(args.audio_path):
        print(f"File not found: {args.audio_path}", file=sys.stderr)
        sys.exit(1)

    text = transcribe(args.audio_path, args.model)
    print(text)

    # Also write next to the audio file for convenience
    out_txt = os.path.splitext(args.audio_path)[0] + "_transcript.txt"
    with open(out_txt, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"\nTranscript saved to: {out_txt}", file=sys.stderr)

if __name__ == "__main__":
    main()
