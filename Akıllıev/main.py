import json
from devices import Light, Thermostat
from ai_module import SmartAI

# Konfigürasyon yükle
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

# Cihazları oluştur
light = Light("Salon Lambası")
thermostat = Thermostat("Oda Termostatı")

# Yapay zekâ modülü
ai = SmartAI(config)

# Basit senaryolar
print("=== Akıllı Ev Sistemi ===")
print("Güncel ışık durumu:", light.status())
print("Güncel sıcaklık:", thermostat.status())

# AI ile karar
action = ai.decide({"time": "22:00", "temperature": 19, "presence": True})
print("AI Kararı:", action)

# Kararı uygula
if action == "light_on":
    light.turn_on()
elif action == "light_off":
    light.turn_off()
elif action == "heat_on":
    thermostat.set_temperature(23)

print("Yeni ışık durumu:", light.status())
print("Yeni sıcaklık:", thermostat.status())
