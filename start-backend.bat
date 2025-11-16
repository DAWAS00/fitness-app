@echo off
echo ========================================
echo   EMS Impulse - Starting Backend
echo ========================================
echo.

cd backend

echo Checking for virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    py -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting Flask server...
echo Backend API will be available at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

py app.py

pause
