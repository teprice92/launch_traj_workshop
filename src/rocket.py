

class Rocket:

    def __init__(self, name, pos_y, pos_x):
        self.x = pos_x
        self.y = pos_y
        self.name = name

        self.terminated = False
        self.fuel_level = 0
        self.is_powered = False
        self.batt_power = False
        
        # Payload parameters
        self.deployed_payload = False
        self.payload_x = 0
        self.payload_y = 0