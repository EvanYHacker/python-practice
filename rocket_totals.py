our_launches = [
    {"rocket": "falcon", "payload_kg": 100},
    {"rocket": "electron", "payload_kg": 20},
    {"rocket": "falcon", "payload_kg": 50},
]


def rocket_totals(launches):
    totals = {}
    for launch in launches:
        rocket = launch["rocket"]
        payload = launch["payload_kg"] 
        if rocket in totals:
            totals[rocket] += payload
        else:
           totals[rocket] = payload
    return totals


assert rocket_totals(our_launches) == {"falcon":150, "electron": 20}

assert rocket_totals([]) == {}

print("all tests pass")