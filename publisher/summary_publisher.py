def publish_summary(client, device_id, state, end_time):
    summary = {
        "device_id": device_id,
        "trip_id": state.trip_id,
        "start_time": state.start_time,
        "end_time": end_time,
        "distance": round(state.distance, 2),
        "harsh_accel": state.harsh_accel,
        "harsh_brake": state.harsh_brake,
        "overspeed": state.overspeed,
    }

    topic = f"fleet/trip/{device_id}/summary"
    client.publish(topic, str(summary))
    print("Trip Summary:", summary)
