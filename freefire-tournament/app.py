from flask import Flask, render_template, request

app = Flask(__name__)

# Route for form display
@app.route('/')
def index():
    return render_template('index.html')

# Route for form submission
@app.route('/submit', methods=['POST'])
def submit():
    uid = request.form['uid'].strip()
    name = request.form['name'].strip()
    contact = request.form['contact'].strip()

    # Check if UID already exists
    with open('registrations.txt', 'r') as f:
        for line in f:
            if line.startswith(uid + ','):
                return f"""
                    <h2>❌ UID {uid} is already registered!</h2>
                    <a href='/'>🔙 Back to form</a>
                """

    # Save new registration
    with open('registrations.txt', 'a') as f:
        f.write(f"{uid}, {name}, {contact}\n")

    return f"""
        <h2>✅ Successfully registered, {name}!</h2>
        <a href='/'>🔙 Back to form</a>
    """

if __name__ == '__main__':
    app.run(debug=True)
