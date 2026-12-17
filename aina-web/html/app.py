from flask import Flask, render_template, request, url_for, flash, redirect
import subprocess
import random
import json

app = Flask(__name__)

@app.route('/', methods=('GET', 'POST'))
def index():
	if request.method == 'POST':
		content = request.form['content']
		content = content.replace("'", "")
		print(content)
		strnum = str(random.randint(10000,99999))
		# Arguments de curl en forma de llista: així no hi ha problemes de cometes
		# simples/dobles i funciona tant a Linux/Mac com a Windows.
		dades = json.dumps({"voice": "f_cen_095", "type": "text", "text": content, "language": "ca-es"})
		CurlUrl = ["curl", "--silent", "--location", "--request", "POST", "http://localhost:8080/api/tts",
			"--header", "Content-Type: application/json",
			"--data-raw", dades,
			"--output", "static/audio/" + strnum + ".wav"]
		messages = [{'content': content, 'audio': strnum + '.wav'}]

		resultat = subprocess.run(CurlUrl, capture_output=True, text=True)
		print(resultat.returncode, resultat.stderr)
	else:
		messages = [{'content': '', 'audio': ''}]
	
	return render_template('index.html', messages=messages)

if __name__ == '__main__':
	app.run(host='0.0.0.0', port=8081)
