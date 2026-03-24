@echo off
set "VENV_DIR=backend\venv"
if exist "%VENV_DIR%\Scripts\activate.bat" (
    call "%VENV_DIR%\Scripts\activate"
) else (
    echo Virtual environment not found. Using system python.
)
python run_frontend.py
pause
