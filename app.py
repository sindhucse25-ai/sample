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
<<<<<<< HEAD
@app.route('/emiplan')
def emiplan():
    return "emiplan"
@app.route('/default')
def default():
    return "default"
@app.route('/profile/borrower')
def profile_b():
    return "profile borrower"
=======
>>>>>>> parent of c7f0889 (update emiplan)
if __name__ == '__main__':
    app.run(debug=True)