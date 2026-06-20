print("TEST FILE IS RUNNING")

import asyncio
from app.agent.slots import SlotExtractor


async def main():
    print("MAIN STARTED")
    extractor = SlotExtractor()

    current_slots = {}

    messages = [
        "Mumbai to Delhi",
        "we are 4 people",
        "budget 50k",
        "I want a family trip",
        "from Chennai to Goa",
        "next weekend",
        "2 adults and 1 child",
        "my budget is 30000",
        "I want a luxury trip",
        "travel from Hyderabad to Manali"
    ]

    for msg in messages:
        slots = await extractor.extract(msg, current_slots)
        current_slots = slots.model_dump()

        print("Message:", msg)
        print("Slots:", current_slots)
        print("-" * 40)


asyncio.run(main()) 