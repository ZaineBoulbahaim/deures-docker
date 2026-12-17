#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Genera els fitxers numeros/1.wav ... numeros/10.wav amb la API TTS del projecte AINA.

Abans d'executar-lo cal tenir el docker en marxa en una altra consola:
    docker run --shm-size=2gb -p 8080:8000 projecteaina/tts-api:latest

Execució:
    python generar_numeros.py          (números de l'1 al 10)
    python generar_numeros.py 100      (números de l'1 al 100)
"""

import json
import os
import subprocess
import sys

URL = "http://localhost:8080/api/tts"
VEU = "f_cen_095"
IDIOMA = "ca-es"
CARPETA = "numeros"

UNITATS = ["zero", "u", "dos", "tres", "quatre", "cinc", "sis", "set", "vuit", "nou",
           "deu", "onze", "dotze", "tretze", "catorze", "quinze", "setze", "disset",
           "divuit", "dinou"]
DESENES = {20: "vint", 30: "trenta", 40: "quaranta", 50: "cinquanta",
           60: "seixanta", 70: "setanta", 80: "vuitanta", 90: "noranta"}


def numero_en_catala(num):
    """Retorna el nom en català d'un número entre 0 i 100."""
    if num < 20:
        return UNITATS[num]
    if num == 100:
        return "cent"
    desena, unitat = (num // 10) * 10, num % 10
    if unitat == 0:
        return DESENES[desena]
    separador = "-i-" if desena == 20 else "-"   # vint-i-u, trenta-dos...
    return DESENES[desena] + separador + UNITATS[unitat]


def construir_curl(text, fitxer_sortida):
    """Construeix la comanda curl per demanar a la API l'àudio del text.

    El JSON es crea amb json.dumps (cometes dobles a dins). A Linux/Mac tot el JSON
    va entre cometes simples; a Windows (cmd) cal posar-lo entre cometes dobles
    i escapar les cometes dobles interiors amb \\".
    """
    dades = json.dumps({"voice": VEU, "type": "text", "text": text, "language": IDIOMA})
    if os.name == "nt":
        dades_shell = '"' + dades.replace('"', '\\"') + '"'
    else:
        dades_shell = "'" + dades + "'"
    return ("curl --silent --location --request POST \"" + URL + "\" "
            "--header \"Content-Type: application/json\" "
            "--data-raw " + dades_shell + " --output " + fitxer_sortida)


def main():
    """Genera un fitxer .wav per cada número dins de la carpeta numeros/."""
    total = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    os.makedirs(CARPETA, exist_ok=True)

    for num in range(1, total + 1):
        text = numero_en_catala(num)
        fitxer = os.path.join(CARPETA, str(num) + ".wav")
        CurlUrl = construir_curl(text, fitxer)  # pylint: disable=invalid-name
        print(CurlUrl)
        status, output = subprocess.getstatusoutput(CurlUrl)
        if status == 0 and os.path.exists(fitxer) and os.path.getsize(fitxer) > 1000:
            print(f"OK  {fitxer}  ({text})")
        else:
            print(f"ERROR {fitxer} (status {status}) {output}")


if __name__ == "__main__":
    main()
