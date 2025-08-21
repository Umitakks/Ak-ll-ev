class SmartAI:
    def __init__(self, config):
        self.config = config

    def decide(self, inputs):
        """
        inputs = {"time": "22:00", "temperature": 19, "presence": True}
        """
        hour = int(inputs["time"].split(":")[0])
        temp = inputs["temperature"]
        presence = inputs["presence"]

        if presence and 20 <= hour <= 23:
            return "light_on"
        elif not presence:
            return "light_off"
        elif temp < self.config["comfort_temperature"]:
            return "heat_on"
        else:
            return "idle"
