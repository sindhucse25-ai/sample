frrom Flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "EMI Application is running"