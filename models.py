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

class ClinicQueue:
    def __init__(self):
        self.queue = []
        self.served_today = 0

    def add_patient(self, patient):
        self.queue.append(patient)

    def serve_patient(self):
        if self.queue:
            served = self.queue.pop(0)
            self.served_today += 1
            return served
        return None

    def get_queue(self):
        return self.queue

    def total_served(self):
        return self.served_today