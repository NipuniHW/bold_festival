"""
Generate WAV files for Pepper's BOLD festival yoga session using the OpenAI TTS API.

Setup:
    pip install openai
    export OPENAI_API_KEY="your-key-here"

Run:
    python generate_pepper_audio.py
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # loads OPENAI_API_KEY from .env in the current folder
key = os.environ.get("OPENAI_API_KEY")
if not key:
    raise SystemExit("OPENAI_API_KEY not found. Check your .env file.")
# Output folder for the WAV files
OUTPUT_DIR = Path("pepper_audio")

# Model and voice settings
MODEL = "gpt-4o-mini-tts"   # supports the 'instructions' field for tone control
VOICE = "nova"              # other female options: "shimmer", "coral", "sage"
INSTRUCTIONS = (
    "Speak as a warm, friendly, upbeat female robot host leading a gentle yoga "
    "session at a festival. Calm and clear pacing, encouraging tone."
)
client = OpenAI(api_key=key)

PROMPTS = {
    # "yoga_1": "Thank you, Niiipuniii. Hello, my name is Pepper. Hope you guys are enjoying the BOLD festival.",
    # "yoga_2": "Let's start with some yoga. Please follow my lead.",
    # "yoga_3": "Please stand up.",
    # "yoga_4": "Please take a deep breath and relax your body. Let's begin with some gentle stretches.",
    "yoga_5": "Please follow along with me. I'll be starting now.",
#     "yoga_6": "Thank you so much for following along. Now let's wrap up with a simple warm down dance.",
#     "dance": "",
#     "yoga_7": "You all are awesome. I hope you feel more relaxed and energized. thank you, Have a great day!",
}


def main():
    client = OpenAI(api_key=key) # reads OPENAI_API_KEY from the environment
    OUTPUT_DIR.mkdir(exist_ok=True)

    for name, text in PROMPTS.items():
        if not text.strip():
            print(f"Skipping '{name}' (no text)")
            continue

        out_path = OUTPUT_DIR / f"{name}.wav"
        print(f"Generating {out_path} ...")

        with client.audio.speech.with_streaming_response.create(
            model=MODEL,
            voice=VOICE,
            input=text,
            instructions=INSTRUCTIONS,
            response_format="wav",
        ) as response:
            response.stream_to_file(out_path)

    print(f"Done. Files saved in '{OUTPUT_DIR.resolve()}'")


if __name__ == "__main__":
    main()