@echo off
echo ✅ Starting CareerMate Full System...

REM === Activate Python virtual environment ===
call venv\Scripts\activate

REM === Start Career Bot (Node.js) ===
start cmd /k "node bot.js"

REM === Start Onboarding Bot ===
start cmd /k "python job_bot.py"

REM === Start Alumni Bot ===
start cmd /k "python alumni_bot/bot.py"

echo 🚀 All bots are running!
pause
