from google import genai
from google.genai import types as genaitypes
from groq import Groq
from io import BytesIO
from config import GEMINI_API, GROQ_API_KEY

genai_client = genai.Client(api_key=GEMINI_API)

def transcribe(buffer: BytesIO) -> str:
    file = genai_client.files.upload(
        file=buffer,
        config=genaitypes.UploadFileConfig(mime_type='audio/ogg'),
    )
    response = genai_client.models.generate_content(
        model = 'gemini-3.5-flash',
        contents = [file, "Transcribe this audio exactly. Return only the transcript, no commentary"]
    )
    return response.text

def write_channel_post(text: str) -> str:
    response = genai_client.models.generate_content(
        model='gemini-3.5-flash',
        config=genaitypes.GenerateContentConfig(
            system_instruction=(
                "You are a writing assistant for a Telegram channel. "
                "The user will give you a topic or idea — write an original, "
                "well-formatted channel post about it.\n\n"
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
        ),
        contents=text
    )
    return response.text


def pick_channel(transcript: str, channels: dict) -> str | None:
    if not channels:
        return None
    
    channel_list = "\n".join(f'- "{key}"' for key in channels)

    response = genai_client.models.generate_content(
        model='gemini-2.5-flash',
        config=genaitypes.GenerateContentConfig(
            system_instruction=(
                f"The user will say which channel to post to in their message.\n"
                f"Match it to one of these channel keys:\n\n"
                f"{channel_list}\n\n"
                f"Respond with ONLY the matching key, exactly as written above.\n"
                f"No punctuation, no quotes, no explanation — just the key.\n"
                f"If nothing matches, respond with 'unknown'."
            ),
        ),
        contents=transcript
    )

    key = response.text.strip().lower()
    return key if key in channels else None