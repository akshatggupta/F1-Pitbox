def build_leaderboard(drivers,positions,laps,intervals):
    driver_maps = [
        d["driver_numbers"]: d for d in drivers
    ]

    latest_position={}
    for p in positions:
        latest_position[p["driver_number"]] = p
    
    latest_interval={}
    for i in intervals:
        latest_interval[i["driver_number"]] = i

    latest_laps={}
    for l in laps:
        latest_laps[l["driver_number"]] = l

    leaderboard = []

    for dnum, pos in latest_interval.items():
        driver = driver_maps.get(dnum,{})
        interval = latest_interval.get(dnum,{})
        lap = latest_laps.get(dnum,{})

        leaderboard.append({
            "position":pos.get("position"),
            "driver": driver.get("name_acronym",dnum),
            "gap": interval.get("gap_to_leader","0"),
            "last_lap": lap.get("lap_time", "NA")

        })
    leaderboard.sort(key=lambda x: x["position"] or 99)
    return leaderboard