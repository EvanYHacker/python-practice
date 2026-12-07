def active_satellites(satellites):
    return[sat["name"]
           for sat in satellites
           if sat["status"] == "active"
    ]

sats = [
    {"name": "Hubble", "status": "active"},
    {"name": "Kepler", "status": "retired"},
    {"name": "TESS", "status": "active"},
]

assert active_satellites(sats) == [
    "Hubble",
    "TESS",
]
assert active_satellites([]) == []
print("all tests pass")