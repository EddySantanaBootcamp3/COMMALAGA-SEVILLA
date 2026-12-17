@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -e .
if errorlevel 1 goto error
.venv\Scripts\python.exe -m streamlit run streamlit_app.py
goto end
:error
echo No se pudo instalar. Comprueba Python e Internet. Consulta README.md.
pause
:end
