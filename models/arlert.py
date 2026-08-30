from datetime import datetime

class Alert_data:
    def __init__(self, alert_id, message, timestamp=None):
        self.alert_id = alert_id
        self.message = message
        self.timestamp = timestamp or datetime.now()