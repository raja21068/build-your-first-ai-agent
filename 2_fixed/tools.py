# Two simple tools. The prices are practice data, not live prices.
FLIGHTS = [
    {"airline": "SkyOne",  "from": "Dubai", "to": "Istanbul", "price": 240},
    {"airline": "BlueJet", "from": "Dubai", "to": "Istanbul", "price": 265},
    {"airline": "AirNova", "from": "Dubai", "to": "Istanbul", "price": 310},
]
BAG_FEES = {"SkyOne": 80, "BlueJet": 20, "AirNova": 0}


def search_flights(origin, destination):
    found = [f for f in FLIGHTS
             if f["from"].lower() == origin.lower() and f["to"].lower() == destination.lower()]
    return found or "No flights found."


def check_total(airline, price, limit):
    # Code does the maths, not the AI model.
    if airline not in BAG_FEES:
        return "Unknown airline."
    total = float(price) + BAG_FEES[airline]
    return {"airline": airline, "bag_fee": BAG_FEES[airline], "total": total,
            "under_limit": total < float(limit)}


TOOLS = {"search_flights": search_flights, "check_total": check_total}


def describe(name, text, params):
    return {"type": "function", "function": {
        "name": name, "description": text,
        "parameters": {"type": "object", "required": params,
                       "properties": {p: {"type": "string"} for p in params}}}}


# This is how the model knows which tools it has.
TOOL_LIST = [
    describe("search_flights", "Find flights between two cities. Prices do not include a bag.",
             ["origin", "destination"]),
    describe("check_total", "Add the bag fee to a flight price and check it against the limit.",
             ["airline", "price", "limit"]),
]
