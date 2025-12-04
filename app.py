import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import openai

load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('MODEL_NAME', 'gpt-4o-mini')  # Change model if you want

app = Flask(__name__, static_folder='static', template_folder='templates')

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json or {}
    message = data.get('message', '').strip()
    if not message:
        return jsonify({'error': 'Please send a non-empty message.'}), 400

    if not OPENAI_API_KEY:
        return jsonify({'error': 'OpenAI API key not configured. Set OPENAI_API_KEY in environment.'}), 500

    try:
        response = openai.ChatCompletion.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Answer concisely."},
                {"role": "user", "content": message}
            ],
            max_tokens=800,
            temperature=0.2,
        )
        text = response['choices'][0]['message']['content'].strip()
        return jsonify({'reply': text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
