from flask import Flask, request, jsonify, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>ИИ-помощник демэкзамена</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 0 auto; padding: 20px; }
        .chat { border: 1px solid #ccc; padding: 20px; height: 400px; overflow-y: auto; }
        .msg { margin: 10px 0; padding: 10px; border-radius: 10px; }
        .user { background: #e3f2fd; margin-left: 50px; }
        .bot { background: #f1f8e9; margin-right: 50px; }
        input { width: 70%; padding: 10px; }
        button { padding: 10px 20px; }
    </style>
</head>
<body>
    <h1>🤖 ИИ-помощник демэкзамена</h1>
    <div class="chat" id="chat"></div>
    <input type="text" id="msg" placeholder="Задай вопрос...">
    <button onclick="send()">Отправить</button>

    <script>
        async function send() {
            const input = document.getElementById('msg');
            const chat = document.getElementById('chat');
            const text = input.value;
            if (!text) return;

            chat.innerHTML += '<div class="msg user"><b>Ты:</b> ' + text + '</div>';
            input.value = '';

            const resp = await fetch('/ask', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({question: text})
            });
            const data = await resp.json();

            chat.innerHTML += '<div class="msg bot"><b>ИИ:</b> ' + data.answer + '</div>';
            chat.scrollTop = chat.scrollHeight;
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(HTML)


@app.route('/ask', methods=['POST'])
def ask():
    question = request.json['question']

    resp = requests.post(
        'http://localhost:11434/api/generate',
        json={
            'model': 'qwen2.5:1.5b',
            'prompt': question,
            'stream': False
        }
    )

    answer = resp.json().get('response', '')
    return jsonify({'answer': answer})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
