from flask import Flask
from Routes.init import (apply_routes)

app = Flask(__name__)

apply_routes(app)

if __name__ == "__main__":
    app.run(debug=True)
