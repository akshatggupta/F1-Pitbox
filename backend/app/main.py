from fastapi import FastAPI
import threading 
from app.poller.poller import start_poller
from app.state.race_state import race_state


app = FastAPI()

@app.get()