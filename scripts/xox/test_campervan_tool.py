import asyncio

async def search_campervans(destination=None, travelers=None, budget=None):
    return [
        {
            "id": 1,
            "name": "Family Cruiser",
            "location": "Goa",
            "capacity": 4,
            "price_per_day": 4500
        }
    ]

async def main():
    result = await search_campervans(
        destination="Goa",
        travelers=4,
        budget=5000
    )
    print(result)

asyncio.run(main())