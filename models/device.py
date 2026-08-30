from datetime import datetime

class Device_data:
    def __init__(self, deviceId: int, timestamp: datetime, gps_lat: float, gps_lon: float, status_device: str, image_url: str = None):
        self.deviceId = deviceId
        self.timestamp = timestamp
        self.gps_lat = gps_lat
        self.gps_lon = gps_lon
        self.status_device = status_device
        self.image_url = image_url

    def to_dict(self):
        return{
            "device_id": self.deviceId,
            "timestamp": self.timestamp.isoformat(),
            "gps_lat": self.gps_lat,
            "gps_lon":self.gps_lon,
            "status_gps": self.status_gps,
            "status_device": self.status_device,
            "image_url": self.image_url
        }
