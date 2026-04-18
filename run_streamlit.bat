@echo off
REM Opportunity Inbox Copilot - Streamlit Web App Launcher
REM For Windows users - Run this to launch the web app

echo.
echo ================================
echo 🎯 Opportunity Inbox Copilot
echo Streamlit Web App Launcher
echo ================================
echo.

REM Check if ANTHROPIC_API_KEY is set
if not defined ANTHROPIC_API_KEY (
    echo ⚠️  WARNING: ANTHROPIC_API_KEY not found!
    echo.
    echo Please set your API key first:
    echo   set ANTHROPIC_API_KEY=your_api_key_here
    echo.
    echo Or edit this file and add it below.
    echo.
    pause
    exit /b 1
)

echo ✅ API Key detected
echo 📦 Checking dependencies...

REM Check if streamlit is installed
python -m pip list | findstr streamlit > nul
if errorlevel 1 (
    echo ⚠️  Streamlit not installed. Installing...
    python -m pip install streamlit
    if errorlevel 1 (
        echo ❌ Failed to install streamlit
        pause
        exit /b 1
    )
)

echo ✅ All dependencies ready
echo.
echo 🚀 Starting web app on http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.
pause

REM Launch the app
streamlit run streamlit_app.py

pause
