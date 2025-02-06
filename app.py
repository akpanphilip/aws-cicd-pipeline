from flask import Flask

import utils.transport
import utils.session
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, World! This is my CI/CD pipeline."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)