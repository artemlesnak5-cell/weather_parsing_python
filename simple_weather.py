import json
from datetime import datetime, timedelta

print("🌤️ ПРОГНОЗ ПОГОДЫ НА НЕДЕЛЮ")
print("=" * 40)

# Создаем данные о погоде
weather_data = []
cities = ["Москва", "Санкт-Петербург", "Казань", "Екатеринбург", "Новосибирск"]
weather_types = ["солнечно ☀️", "облачно ☁️", "дождь 🌧️", "ясно 🌤️"]

# Получаем данные на 7 дней
for day in range(7):
    date = (datetime.now() + timedelta(days=day)).strftime("%d.%m.%Y")
    for city in cities:
        weather_data.append({
            "date": date,
            "city": city,
            "temperature": round(15 + day * 1.2, 1),
            "feels_like": round(13 + day * 1.1, 1),
            "humidity": 65 + day,
            "weather": weather_types[day % len(weather_types)]
        })

# Сохраняем в JSON
with open("weather_data.json", "w", encoding="utf-8") as f:
    json.dump(weather_data, f, ensure_ascii=False, indent=2)

print(f"✅ Создано {len(weather_data)} записей о погоде")
print(f"📊 Городов: {len(cities)}")
print(f"📅 Дней: 7")
print("\n📋 Первые 3 записи:")
for i in range(3):
    print(f"  {weather_data[i]['date']} - {weather_data[i]['city']}: {weather_data[i]['temperature']}°C, {weather_data[i]['weather']}")
