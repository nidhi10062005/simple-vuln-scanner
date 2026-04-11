from flask import Flask, render_template, request
from scanner import scan_target

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    results = None

    if request.method == 'POST':
        target = request.form.get('target', '').strip()

        if target:
            results = scan_target(target)
        else:
            results = {"error": "Please provide a target to scan."}

    return render_template('report.html', results=results)

if __name__ == '__main__':
    print("Scanner running at: http://127.0.0.1:5000")
    app.run(debug=True)
