import uuid

def check_trip_start(payload):
    # ICE example
    return payload.get("engine_rpm", 0) > 0

def check_trip_end(payload):
    return payload.get("engine_rpm", 0) == 0

def start_trip(state, timestamp):
    state.trip_active = True
    state.trip_id = str(uuid.uuid4())
    state.start_time = timestamp

def end_trip(state):
    state.trip_active = False
