from flask import Flask, render_template, request

import os

app = Flask(__name__)

def get_docker_key_points():
    points = []
    bonus_path = os.path.join(app.root_path, 'bonus.txt')
    if os.path.exists(bonus_path):
        with open(bonus_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Split by the separator line
            sections = content.split('-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------')
            for section in sections:
                lines = section.strip().split('\n')
                if lines:
                    title = lines[0].strip()
                    # Filter out empty lines and redundant numbering if any
                    body_lines = [line.strip() for line in lines[1:] if line.strip()]
                    if title and body_lines:
                        points.append({
                            'title': title,
                            'body': ' '.join(body_lines)
                        })
    return points

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/greet', methods=['POST'])
def greet():
    user_input = request.form.get('username', 'Friend')
    key_points = get_docker_key_points()
    return render_template('greet.html', name=user_input, key_points=key_points)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)