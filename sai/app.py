from gtts import gTTS
from flask import Flask, request, render_template, send_file
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/play', methods=['POST'])
def play():
    text = request.form.get('text')
    tts = gTTS(text)
    tts.save('output.mp3')
    os.system('mpg321 output.mp3')  # You may need to install mpg321

    return "Playing: " + text

@app.route('/reset', methods=['POST'])
def reset():
    if os.path.exists('output.mp3'):
        os.remove('output.mp3')
    return "Resetting"

if __name__ == '__main__':
    app.run()
