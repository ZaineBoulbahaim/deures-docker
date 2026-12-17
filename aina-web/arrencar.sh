#!/bin/sh
# Projecte AINA: arrenca el docker de TTS i la interfície web (port 8081)
# Ús:  sh arrencar.sh
cd "$(dirname "$0")/html" || exit 1

command -v docker >/dev/null || { echo "No s'ha trobat Docker"; exit 1; }

echo "[1/4] Arrencant el docker projecteaina/tts-api al port 8080..."
docker rm -f aina-tts >/dev/null 2>&1
docker run -d --name aina-tts --shm-size=2gb -p 8080:8000 projecteaina/tts-api:latest || exit 1

echo "[2/4] Esperant que l'API de TTS estigui a punt..."
until curl -s -o /dev/null http://localhost:8080/; do sleep 5; done

echo "[3/4] Instal·lant Flask..."
python3 -m pip install -q flask

echo "[4/4] Web a http://localhost:8081  (Ctrl+C per aturar; després: docker rm -f aina-tts)"
chmod +x bootstrap.sh
./bootstrap.sh
