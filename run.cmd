@echo off
set "PYTHON=%~dp0.venv\Scripts\python.exe"

if not exist "%PYTHON%" (
  echo Virtual environment not found at .venv\Scripts\python.exe
  exit /b 1
)

"%PYTHON%" -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
