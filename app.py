from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

# Acá van las keys. Podés agregar las que quieras.
# Formato: "NOMBRE_DE_LA_KEY": {"expiry": "AÑO-MES-DIA", "plan": "Nombre del plan"}
KEYS_DB = {
    "RTX-VIP-1234": {"expiry": "2026-12-15", "plan": "Mensual"},
    "RTX-TRIAL-999": {"expiry": "2026-12-09", "plan": "Prueba 1 día"}
}

@app.route('/check')
def check_key():
    key = request.args.get('key')
    if not key:
        return jsonify({"valid": False, "reason": "No key provided"})
    
    if key in KEYS_DB:
        expiry_date = datetime.datetime.strptime(KEYS_DB[key]["expiry"], "%Y-%m-%d").date()
        if datetime.date.today() <= expiry_date:
            return jsonify({"valid": True, "expiry": KEYS_DB[key]["expiry"], "plan": KEYS_DB[key]["plan"]})
        else:
            return jsonify({"valid": False, "reason": "Key expirada"})
    else:
        return jsonify({"valid": False, "reason": "Key no encontrada"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
