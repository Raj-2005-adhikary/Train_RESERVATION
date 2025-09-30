@echo off
echo 🗄️ Train Reservation Database Setup
echo ====================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

echo ✅ Python detected
echo.

echo 📊 Setting up database...
python simple_db.py

echo.
echo 🔍 Database setup complete! Available commands:
echo.
echo   python simple_db.py           # Setup with sample data
echo   python db_viewer.py           # Interactive database viewer
echo   python db_viewer.py --stats   # Show database statistics
echo   python db_viewer.py --sample  # Generate more sample data
echo   python app.py                 # Start web server
echo.

pause