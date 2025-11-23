BurjNawas Weather Bot 🏗️
This is a Python automation script that fetches daily weather forecasts for Baghdad and sends a report to a Telegram Channel. It is designed to help site managers monitor safety conditions for tower crane operations.
Features
🌤 Daily Report: Sends high/low temps, wind speed, and rain probability at 8:00 AM (or 7:00 AM if configured).
🚨 Safety Alerts: Triggers a specific alert if wind speed exceeds 50 km/h (unsafe for cranes) or if rain is expected.
🔮 Look Ahead: Provides a 2-day forecast to help plan future site operations.
Prerequisites
Python 3.x installed on your system.
A Telegram Bot (created via @BotFather).
A Telegram Channel (public or private) where the bot is an Admin.
Installation & Setup
Open the project folder in VS Code.
Create a Virtual Environment (Recommended): Open the terminal (Ctrl + ~) and run:
python3 -m venv venv


Activate the Environment:
Linux/Mac: source venv/bin/activate
Windows: .\venv\Scripts\activate
Install Dependencies:
pip install requests python-dotenv


Configuration
Create a file named .env in the same folder as weather_bot.py.
Add the following lines to it (replace with your actual data):
# Your Bot Token from @BotFather
BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz

# Your Channel Username (e.g. @mychannel) or Numeric ID (e.g. -100123456...)
CHANNEL_ID=@burjnawasweather

# Wind speed limit in km/h (Default is 50 if not set)
MAX_SAFE_WIND_SPEED=50


How to Run
Manual Test
To test if the bot works, run this command in your terminal:
python3 weather_bot.py

If successful, you will see Message sent successfully! in the terminal and receive a message on Telegram.
Automation Instructions
Option 1: Linux Cron Job (Local Computer)
To run everyday at 8:00 AM:
Type crontab -e in the terminal.
Add this line to the bottom (update the path!):
0 8 * * * cd "/path/to/BurjNawas Weather Bot" && venv/bin/python3 weather_bot.py >> cron.log 2>&1


Option 2: PythonAnywhere (Cloud)
Upload weather_bot.py to the Files tab.
Create a .env file in the same directory and paste your keys.
Open a Bash Console and run: pip3 install --user requests python-dotenv
Go to the Tasks tab.
Set the time (e.g., 04:00 UTC for 7:00 AM Baghdad).
Command: python3 /home/yourusername/weather_bot.py
Troubleshooting
"Chat not found": Ensure the Bot is an Admin in the channel.
"Errno 2 No such file": You are running the command from the wrong folder. Use ls to check files.
"Connection Error": If using a free cloud server, you may need to ask support to whitelist api.open-meteo.com.

