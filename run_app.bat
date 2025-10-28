@echo off
title Task Tackler v2.0 - Application Launcher
color 0A

echo.
echo    ╔══════════════════════════════════════════════════════════════╗
echo    ║                    🎯 Task Tackler v2.0                      ║
echo    ║                Bright days, focused nights ✨                ║
echo    ╚══════════════════════════════════════════════════════════════╝
echo.

:menu
echo.
echo ============================================================
echo Choose which version to run:
echo ============================================================
echo 1. 🌐 Progressive Web App (PWA) - Browser-based
echo 2. 📊 Streamlit App - Interactive Python web app
echo 3. 🔧 Backend API - FastAPI REST API
echo 4. 🚀 Run All - Streamlit + Backend together
echo 5. ❌ Exit
echo ============================================================
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto pwa
if "%choice%"=="2" goto streamlit
if "%choice%"=="3" goto backend
if "%choice%"=="4" goto all
if "%choice%"=="5" goto exit
echo Invalid choice. Please enter 1-5.
goto menu

:pwa
echo.
echo 🌐 Starting Task Tackler PWA...
echo 📱 Opening in your default browser...
start index.html
echo ✅ PWA opened in browser!
echo 💡 Tip: You can install this as a PWA from your browser menu
pause
goto menu

:streamlit
echo.
echo 🚀 Starting Streamlit application...
echo 📊 Opening at http://localhost:8501
python -m streamlit run streamlit_app.py
pause
goto menu

:backend
echo.
echo 🔧 Starting FastAPI backend...
echo 📡 API will be available at http://localhost:8000
echo 📚 API docs at http://localhost:8000/docs
python backend.py
pause
goto menu

:all
echo.
echo 🚀 Starting both Streamlit and Backend...
echo 📊 Streamlit: http://localhost:8501
echo 📡 Backend API: http://localhost:8000
echo.
echo Starting backend in background...
start /B python backend.py
timeout /t 3 /nobreak >nul
echo Starting Streamlit...
python -m streamlit run streamlit_app.py
pause
goto menu

:exit
echo.
echo 👋 Goodbye!
pause
exit
