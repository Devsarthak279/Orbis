import os
import json
import google.generativeai as genai
from pydantic import BaseModel
from typing import Optional
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

class VlcAction(BaseModel):
    action: str
    value: Optional[str] = None

response_schema = {
    "type": "object",
    "properties": {
        "action": {
            "type": "string",
            "enum": ["play", "pause", "seek", "volume", "next", "previous", "stop","fullscreen","unknown"]
        },
        "value": {"type": "string"}
    },
    "required": ["action"]
}

def process_command_with_gemini(command: str):
    model = genai.GenerativeModel("gemini-1.5-flash")

    
    prompt = f"""
    Extract the VLC media player action and parameters from the user's spoken command: '{command}'.
    Possible actions: play, pause, seek (+30 for relative forward, -15 for backward, or 6600 for absolute seconds like 'go to 1 hour 50 minutes' = 1*3600 + 50*60 = 6600 without +/-), volume (+10 or -5 for absolute steps, or +20% / -10% for percentage changes), next, previous, stop, fullscreen (no value needed).
    For time: Convert phrases like 'fast forward 10 seconds' to '+10', 'rewind 2 minutes' to '-120', 'go to 1 hour 50 minutes' to '6600' (absolute seconds).
    For volume: If 'increase/decrease by X percent', output '+X%' or '-X%'; for steps, just '+X' or '-X'.
    Respond in JSON only, e.g. {{"action": "seek", "value": "+30"}} or {{"action": "unknown"}}.
    """

    response = model.generate_content(
        prompt,
        generation_config=genai.types.GenerationConfig(
            response_mime_type="application/json",
            response_schema=response_schema 
        )
    )

    try:
        return response.parsed  
    except Exception:
        try:
            return json.loads(response.text)
        except json.JSONDecodeError:
            return {"action": "unknown"}
            