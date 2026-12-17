@echo off
chcp 65001 >nul
title Projecte AINA - interficie web
cd /d "%~dp0html"

echo ============================================
echo   Projecte AINA: interficie web (port 8081)
echo ============================================
echo.

where docker >nul 2>nul
if errorlevel 1 (
  echo [ERROR] No s'ha trobat Docker. Instal.la Docker Desktop i obre'l abans.
  pause
  exit /b 1
)
docker info >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Docker no esta en marxa. Obre Docker Desktop, espera que estigui verd i torna-ho a provar.
  pause
  exit /b 1
)

set PY=python
where python >nul 2>nul
if errorlevel 1 set PY=py
%PY% --version >nul 2>nul
if errorlevel 1 (
  echo [ERROR] No s'ha trobat Python. Instal.la'l des de python.org marcant "Add python to PATH".
  pause
  exit /b 1
)

echo [1/4] Arrencant el docker projecteaina/tts-api al port 8080...
echo       (la primera vegada el descarrega, uns 8 GB: pot trigar molt)
docker rm -f aina-tts >nul 2>nul
docker run -d --name aina-tts --shm-size=2gb -p 8080:8000 projecteaina/tts-api:latest
if errorlevel 1 (
  echo [ERROR] No s'ha pogut arrencar el docker. Potser el port 8080 esta ocupat.
  pause
  exit /b 1
)

echo [2/4] Esperant que l'API de TTS estigui a punt...
:esperar
curl -s -o nul http://localhost:8080/
if errorlevel 1 (
  timeout /t 5 /nobreak >nul
  goto esperar
)
echo       API a punt.

echo [3/4] Instal.lant Flask...
%PY% -m pip install -q flask

echo [4/4] Arrencant la web. S'obrira el navegador a http://localhost:8081
echo       Per aturar-ho tot: tanca aquesta finestra i executa  docker rm -f aina-tts
echo.
start "" http://localhost:8081
%PY% app.py
pause
