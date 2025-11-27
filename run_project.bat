@echo off
echo ==========================================
echo Fake News Detection - Setup & Run Script
echo ==========================================

echo Checking for Python 3.11...
py -3.11 --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python 3.11 is not found!
    echo.
    echo You are currently using Python 3.13 (32-bit), which is too new and incompatible
    echo with the required data science libraries (Pandas, Scikit-learn).
    echo.
    echo Please download and install Python 3.11 (64-bit) from:
    echo https://www.python.org/downloads/release/python-3119/
    echo.
    echo After installing, run this script again.
    echo.
    echo Current installed versions:
    py --list
    pause
    exit /b
)

if not exist "venv_fix" (
    echo Creating virtual environment (venv_fix)...
    py -3.11 -m venv venv_fix
)

echo Installing dependencies...
.\venv_fix\Scripts\python -m pip install -r requirements.txt

if not exist "model.pkl" (
    echo Training model...
    .\venv_fix\Scripts\python train.py
)

echo.
echo Launching Streamlit App...
.\venv_fix\Scripts\streamlit run app.py
pause
