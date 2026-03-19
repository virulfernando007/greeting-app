from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'nsbm-greeting-app-2026'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    session['username'] = name
    return redirect(url_for('greeting'))

@app.route('/greeting', methods=['GET'])
def greeting():
    name = session.get('username', 'Guest')
    return render_template('greeting.html', name=name)

if __name__ == '__main__':
    app.run(debug=True)
