@echo off
cd /d "%~dp0"
py -m pip show Pillow >nul 2>nul
if errorlevel 1 py -m pip install -r requirements.txt
py main.py
