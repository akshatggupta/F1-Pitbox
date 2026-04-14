import time 
from app.services.race_state import (
    get_session,
    get_drivers,
    get_intervals,
    get_laps,
    get_positions
)

from app.aggregator.aggregator import build_leaderboard
from app.state.race_state import race_state


def start_poller():
    print("Starting poller...")

    session_key = get_session()
    print("Session:", session_key)

    drivers = get_drivers()

    while True:
        try:
            positions = get_positions()
            intervals = get_intervals()
            laps = get_laps()

            leaderboard = build_leaderboard(
                drivers,
                positions,
                intervals,
                laps
            )

            race_state.update({
                "lap": len(laps),
                "leaderboard": leaderboard[:10]
            })

        except Exception as e:
            print("Error:", e)

        time.sleep(2)