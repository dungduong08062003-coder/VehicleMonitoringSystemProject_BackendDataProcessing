from connectSupabase import supabase
from datetime import datetime, timedelta, timezone
from models.device import Device_data
vietnam_tz = timezone(timedelta(hours=7))
# =====================================================
# GPS ON
# =====================================================
def UpdateDevice_gps_on(
    device_id: int,
    gps_lat: float,
    gps_lon: float
):

    command = (
        supabase
        .table("device_data")
        .update({
            "gps_lat": gps_lat,
            "gps_lon": gps_lon,
            "status_gps": "ON_GPS",
            "timestamp": datetime.now(vietnam_tz).isoformat()

        })
        .eq("device_id", device_id)
        .execute()
    )

    return 201

# =====================================================
# GPS OFF
# =====================================================
def UpdateDevice_gps_off(
    device_id: int
):

    command = (
        supabase
        .table("device_data")
        .update({
            "status_gps": "NO_GPS",
            "timestamp": datetime.now(vietnam_tz).isoformat()

        })
        .eq("device_id", device_id)
        .execute()
    )

    return 201

# =====================================================
# AI STATUS
# =====================================================
def UpdateDevice_ai_status(
    device_id: int,
    status_device: str
):

    command = (
        supabase
        .table("device_data")
        .update({
            "status_device": status_device,
            "timestamp": datetime.now(vietnam_tz).isoformat()

        })
        .eq("device_id", device_id)
        .execute()
    )

    return 201
# =====================================================
# DEVICE ONLINE/OFFLINE
# =====================================================
def UpdateDevice_status(
    device_id: int,
    status_device: str
):

    command = (
        supabase
        .table("devices")
        .update({
            "status": status_device,
            "last_seen": datetime.now(vietnam_tz).isoformat()
        })
        .eq("device_id", device_id)
        .execute()
    )

    return 201