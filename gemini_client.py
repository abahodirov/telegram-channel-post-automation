from google import genai
from google.genai import types as genaitypes
from groq import Groq
from io import BytesIO
from config import GEMINI_API, GROQ_API_KEY

genai_client = genai.Client(api_key=GEMINI_API)
groq_client = Groq(api_key=GROQ_API_KEY)

def transcribe(buffer: BytesIO) -> str:
    response = groq_client.audio.transcriptions.create(
        file=('voice.ogg', buffer.read()),
        model="whisper-large-v3",
    )
    return response.text

def write_channel_post(text: str) -> str:
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a writing assistant for a Telegram channel. "
                    "The user will give you a topic or idea — write an original, "
                    "well-formatted channel post about it, consider using bit of emojis.\n\n"
                    "Guidelines:\n"
                    "- Write in a clear, engaging tone suitable for a public channel.\n"
                    "- Organize into short paragraphs; use line breaks for readability.\n"
                    "- Respond with exactly ONE post — do not offer multiple options or variations.\n"
                    "- For formatting, use ONLY these HTML tags supported by Telegram: "
                    "<b>bold</b>, <i>italic</i>, <u>underline</u>, <a href=\"URL\">link</a>. "
                    "Do NOT use Markdown syntax like ** or _ or #.\n"
                    "- Return only the final post text — no preamble, no explanations, "
                    "no quotation marks around it, no code fences."
                ),
            },
            {"role": "user", "content": text}
        ],
    )
    return response.choices[0].message.content


def pick_channel(transcript: str, channels: dict) -> str | None:
    if not channels:
        return None
    
    channel_list = "\n".join(f'- "{key}"' for key in channels)

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    f"The user will say which channel to post to in their message.\n"
                    f"Match it to one of these channel keys:\n\n"
                    f"{channel_list}\n\n"
                    f"Respond with ONLY the matching key, exactly as written above.\n"
                    f"No punctuation, no quotes, no explanation — just the key.\n"
                    f"If nothing matches, respond with 'unknown'."
                ),
            },
            {"role": "user", "content": transcript},
        ],
    )

    key = response.choices[0].message.content.strip().lower()
    return key if key in channels else None