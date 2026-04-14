from fastapi import FastAPI
import threading 
from app.poller.poller import start_poller
from app.state.race_state import race_state


app = FastAPI()

@app.on_event("startup")
def startup():
    thread = threading.Thread(target=start_poller, daemon = True)
    thread.start()

@app.get("/live")
def live():
    return race_state.get()

    