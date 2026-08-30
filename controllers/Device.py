from flask import Blueprint, request, jsonify
from models.device import Device_data
from services.device import insertDevice_data, UpdateDevice_data


bp = Blueprint("device", __name__, url_prefix="/device")

@bp.route("/newdata", methods=["POST"])
def PostDevice_data():
    payload = request.json
    result = insertDevice_data(Device_data(**payload), device_id=payload.get("device_id"))
    return jsonify({"status": "ok", "received": payload, "result": result})

@bp.route("/updatedata", methods=["PUT"])
def PutDevice_data():
    payload = request.json
    result = UpdateDevice_data(Device_data(**payload), device_id=payload.get("device_id"))
    return jsonify({"status": "ok", "received": payload, "result": result})
