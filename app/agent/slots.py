import json
from app.agent.schemas import TripSlots
from app.integrations.gemini import ask_gemini


class SlotExtractor:
    def __init__(self):
        with open("prompts/slot_extraction.md", "r", encoding="utf-8") as f:
            self.prompt = f.read()

    def clean_response(self, response_text: str):
        response_text = response_text.strip()
        response_text = response_text.replace("```json", "")
        response_text = response_text.replace("```", "")
        return response_text.strip()

    async def extract(self, message: str, current_slots: dict):
        full_prompt = f"""
{self.prompt}

Current slots:
{json.dumps(current_slots)}

User message:
{message}

Return updated JSON only with keys:
source, destination, start_date, end_date, travelers, budget, trip_type.
"""

        response_text = await ask_gemini(full_prompt)

        print("GEMINI RESPONSE:", repr(response_text))

        clean_text = self.clean_response(response_text)

        data = json.loads(clean_text)

        if "parameters" in data:
            params = data["parameters"]
            data = {
                "source": params.get("origin"),
                "destination": params.get("destination"),
                "start_date": None,
                "end_date": None,
                "travelers": None,
                "budget": None,
                "trip_type": None,
            }

        updated_slots = {**current_slots, **data}

        return TripSlots(**updated_slots)