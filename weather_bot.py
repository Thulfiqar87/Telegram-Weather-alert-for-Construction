import os
import requests
from dotenv import load_dotenv

# --- SERVER PATH FIX ---
# This ensures the script finds the .env file even when run by the auto-scheduler
script_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(script_dir, '.env')
load_dotenv(env_path)

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
# Default to 50 if not set in .env
MAX_WIND_SPEED = float(os.getenv("MAX_SAFE_WIND_SPEED", 50))

# Baghdad Coordinates
LAT = 33.3152
LON = 44.3661

def get_weather_data():
    """Fetches 3-day forecast from Open-Meteo (Free, No Key required)"""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": LAT,
        "longitude": LON,
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum",
            "precipitation_probability_max",
            "wind_speed_10m_max"
        ],
        "timezone": "Asia/Baghdad",
        "forecast_days": 3
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching weather: {e}")
        return None

def send_telegram_message(message):
    """Sends the formatted text to the Telegram Channel"""
    if not BOT_TOKEN or not CHANNEL_ID:
        print("Error: BOT_TOKEN or CHANNEL_ID is missing in .env file.")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHANNEL_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        print("Message sent successfully!")
    except Exception as e:
        print(f"Failed to send message: {e}")

def main():
    data = get_weather_data()
    if not data:
        return

    daily = data.get('daily', {})
    
    # --- Data Parsing ---
    # Index 0 = Today, Index 1 = Tomorrow, Index 2 = Day After Tomorrow
    dates = daily['time']
    max_temps = daily['temperature_2m_max']
    min_temps = daily['temperature_2m_min']
    winds = daily['wind_speed_10m_max']
    rain_sums = daily['precipitation_sum']
    rain_probs = daily['precipitation_probability_max']

    # --- Today's Report ---
    today_date = dates[0]
    today_wind = winds[0]
    today_rain = rain_sums[0]
    today_rain_prob = rain_probs[0]

    report = f"🏗️ **Site Weather Report - Baghdad**\n"
    report += f"📅 **Date:** {today_date}\n\n"
    
    report += "**Today's Forecast:**\n"
    report += f"🌡️ High: {max_temps[0]}°C | Low: {min_temps[0]}°C\n"
    report += f"💨 Max Wind: **{today_wind} km/h**\n"
    report += f"☔ Rain: {today_rain}mm ({today_rain_prob}% chance)\n\n"

    # --- Safety Alerts (Today) ---
    alerts = []
    
    # Wind Alert
    if today_wind >= MAX_WIND_SPEED:
        alerts.append(f"🚨 **STOP WORK ALERT:** Wind speed ({today_wind} km/h) exceeds crane safety limit!")
    elif today_wind >= (MAX_WIND_SPEED - 15): # Warning buffer
        alerts.append(f"⚠️ **WIND WARNING:** High winds ({today_wind} km/h). Monitor crane closely.")
        
    # Rain Alert
    if today_rain > 0.5:
        alerts.append(f"🌧️ **RAIN ALERT:** {today_rain}mm rain expected today.")

    if alerts:
        report += "⚠️ **SAFETY ALERTS:**\n" + "\n".join(alerts) + "\n\n"

    # --- 2-Day Look Ahead ---
    report += "🔮 **2-Day Look Ahead:**\n"
    
    # Loop for next 2 days (Index 1 and 2)
    for i in range(1, 3):
        day_date = dates[i]
        day_wind = winds[i]
        day_rain = rain_sums[i]
        day_prob = rain_probs[i]
        
        icon = "☀️"
        if day_rain > 0: icon = "🌧️"
        elif day_wind > 30: icon = "💨"

        report += f"**{day_date}:** {icon}\n"
        report += f"   Wind: {day_wind} km/h"
        if day_wind >= MAX_WIND_SPEED: report += " ❌ (UNSAFE)"
        report += f"\n   Rain: {day_rain}mm ({day_prob}%)\n"

    send_telegram_message(report)

if __name__ == "__main__":
    main()