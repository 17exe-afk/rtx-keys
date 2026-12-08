from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

# Base de datos de keys
KEYS_DB = {
    # --- Prueba (Mensual) ---
    "RTX-TEST-1234": {"expiry": "2027-12-15", "plan": "Mensual", "hwid": None},

    # --- Semanales (Vencen 15 de Diciembre) ---
    "RTX-A1B2-C3D4": {"expiry": "2026-12-15", "plan": "Semanal", "hwid": None},
    "RTX-E5F6-G7H8": {"expiry": "2026-12-15", "plan": "Semanal", "hwid": None},
    "RTX-I9J0-K1L2": {"expiry": "2026-12-15", "plan": "Semanal", "hwid": None},
    "RTX-M3N4-O5P6": {"expiry": "2026-12-15", "plan": "Semanal", "hwid": None},
    "RTX-Q7R8-S9T0": {"expiry": "2026-12-15", "plan": "Semanal", "hwid": None},

    # --- Mensuales (Vencen 7 de Enero de 2027) ---
    "RTX-U1V2-W3X4": {"expiry": "2027-01-07", "plan": "Mensual", "hwid": None},
    "RTX-Y5Z6-A7B8": {"expiry": "2027-01-07", "plan": "Mensual", "hwid": None},
    "RTX-C9D0-E1F2": {"expiry": "2027-01-07", "plan": "Mensual", "hwid": None},
    "RTX-G3H4-I5J6": {"expiry": "2027-01-07", "plan": "Mensual", "hwid": None},
    "RTX-K7L8-M9N0": {"expiry": "2027-01-07", "plan": "Mensual", "hwid": None}
}

@app.route('/check')
def check_key():
    key = request.args.get('key')
    user_id = request.args.get('userid') # El ID de Roblox que manda el script
    
    if not key or not user_id:
        return jsonify({"valid": False, "reason": "Faltan datos"})
    
    if key in KEYS_DB:
        data = KEYS_DB[key]
        # 1. Verificar si está vencida
        expiry_date = datetime.datetime.strptime(data["expiry"], "%Y-%m-%d").date()
        if datetime.date.today() > expiry_date:
            return jsonify({"valid": False, "reason": "Key expirada"})
            
        # 2. Verificar si ya está usada por otro
        if data["hwid"] is not None and data["hwid"] != user_id:
            return jsonify({"valid": False, "reason": "Key ya usada en otra cuenta"})
            
        # 3. Si está libre, la atamos a esta cuenta
        if data["hwid"] is None:
            data["hwid"] = user_id # Guarda el ID del dueño
            
        return jsonify({"valid": True, "plan": data["plan"], "expiry": data["expiry"]})
    else:
        return jsonify({"valid": False, "reason": "Key no encontrada"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
