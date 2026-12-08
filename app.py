from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

# Acá van las keys. Podés agregar las que quieras.
# Formato: "NOMBRE_DE_LA_KEY": {"expiry": "AÑO-MES-DIA", "plan": "Nombre del plan"}
KEYS_DB = {
    import random
import string
from datetime import datetime, timedelta

def generate_key(prefix="RTX", days=30):
    part1 = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    part2 = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    
    # Calcula la fecha de hoy + los días que le pases
    expiry_date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
    
    # Define el nombre del plan
    plan = "Mensual" if days == 30 else "Semanal"
    
    return f'"{prefix}-{part1}-{part2}": {{"expiry": "{expiry_date}", "plan": "{plan}"}},'


print("--- 10 KEYS SEMANALES (Vencen en 7 días) ---")
for i in range(10):
    print(generate_key(days=7))

print("\n--- 10 KEYS MENSUALES (Vencen en 30 días) ---")
for i in range(10):
    print(generate_key(days=30))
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
