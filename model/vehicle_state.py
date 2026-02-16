class VehicleState:
    def __init__(self):
        self.trip_active = False
        self.trip_id = None
        self.start_time = None

        self.prev_speed = 0
        self.prev_time = None

        self.distance = 0
        self.harsh_accel = 0
        self.harsh_brake = 0
        self.overspeed = 0
