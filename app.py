frrom Flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "EMI Application is running"
@app.route('/register', methods=['POST'])
def register():
    # Registration logic here
    return "User registered successfully done"
@app.route('/validate')
def validated():
    return "validated"
@app.route('/repayment')
def repayment():
    return "repayment"
@app.route('/emiplan')
def emiplan():
    return "emiplan"
@app.route('/default')
def default():
    return "default"
if __name__ == '__main__':
    app.run(debug=True)