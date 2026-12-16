def song_seconds(song):
    minutes, seconds = song.split(":")
    total = int(minutes) * 60 + int(seconds)
    return total

assert song_seconds("1:30") == 90
print("all helper function tests pass")



def total_seconds(songs):
    total_time = 0
    for song in songs:
        total_time += song_seconds(song)
    return total_time
    
# tests
assert total_seconds(["3:45"]) == 225
assert total_seconds(
    ["3:45", "2:15"]
) == 360
assert total_seconds(
    ["0:30", "1:00", "4:05"]
) == 335
assert total_seconds([]) == 0
print("all tests pass")