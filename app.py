frrom Flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "EMI Application is running"
@app.route('/register', methods=['POST'])
def register():
    # Registration logic here
    return "User registered successfully"
@app.route('/validate')
def validate():
    return "validate"
        if __name__ == '__main__':
        app.run(debug=True)