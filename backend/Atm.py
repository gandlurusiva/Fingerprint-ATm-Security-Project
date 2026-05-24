from flask import Flask, request, jsonify
from flask_cors import CORS
import hashlib

app = Flask(__name__)

# Enable frontend-backend connection
CORS(app)

# -----------------------------
# Demo ATM User
# -----------------------------
USER = {
    "card_number": "123456",
    "pin": hashlib.sha256("1234".encode()).hexdigest(),
    "attempts": 0,
    "locked": False
}


# -----------------------------
# Function to hash PINgit status

# -----------------------------
def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()


# -----------------------------
# Verify Route
# -----------------------------
@app.route("/verify", methods=["POST"])
def verify():

    data = request.get_json()

    card = data.get("card")
    pin = data.get("pin")

    # Check if card locked
    if USER["locked"]:

        return jsonify({
            "status": "failed",
            "message": "Card Locked"
        }), 403

    # Check card number
    if card != USER["card_number"]:

        return jsonify({
            "status": "failed",
            "message": "Invalid Card Number"
        }), 401

    # Check PIN
    if hash_pin(pin) == USER["pin"]:

        USER["attempts"] = 0

        # Simulated fingerprint verification
        fingerprint_verified = True

        if fingerprint_verified:

            return jsonify({
                "status": "success",
                "message": "Fingerprint Verified Successfully"
            })

        else:

            return jsonify({
                "status": "failed",
                "message": "Fingerprint Verification Failed"
            }), 401

    else:

        USER["attempts"] += 1

        remaining = 3 - USER["attempts"]

        # Lock card after 3 attempts
        if USER["attempts"] >= 3:

            USER["locked"] = True

            return jsonify({
                "status": "failed",
                "message": "Too many attempts. Card Locked"
            }), 403

        return jsonify({
            "status": "failed",
            "message": "Wrong PIN",
            "remaining_attempts": remaining
        }), 401


# -----------------------------
# Run Flask App
# -----------------------------
if __name__ == "__main__":

    app.run(debug=True)