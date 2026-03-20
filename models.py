from datetime import datetime

class Patient:
    def __init__(self, name, age, complaint):
        self.name = name
        self.age = age
        self.complaint = complaint
        self.time_registered = datetime.now()

    # Behavior method
    def get_details(self):
        return f"{self.name} ({self.age}) - {self.complaint}"

