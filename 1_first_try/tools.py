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


def get_bag_fee(airline):
    return BAG_FEES.get(airline, "Unknown airline.")


TOOLS = {"search_flights": search_flights, "get_bag_fee": get_bag_fee}


def describe(name, text, params):
    return {"type": "function", "function": {
        "name": name, "description": text,
        "parameters": {"type": "object", "required": params,
                       "properties": {p: {"type": "string"} for p in params}}}}


# This is how the model knows which tools it has.
TOOL_LIST = [
    describe("search_flights", "Find flights between two cities. Prices do not include a bag.",
             ["origin", "destination"]),
    describe("get_bag_fee", "Get the bag fee in dollars for one airline.", ["airline"]),
]
