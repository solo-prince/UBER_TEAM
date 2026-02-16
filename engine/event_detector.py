from config.settings import (
    HARSH_ACCEL_THRESHOLD,
    HARSH_BRAKE_THRESHOLD,
    OVERSPEED_LIMIT
)

def detect_events(state, current_speed):
    delta = current_speed - state.prev_speed

    if delta > HARSH_ACCEL_THRESHOLD:
        state.harsh_accel += 1

    if delta < HARSH_BRAKE_THRESHOLD:
        state.harsh_brake += 1

    if current_speed > OVERSPEED_LIMIT:
        state.overspeed += 1
