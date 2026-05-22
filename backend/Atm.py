from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

# Demo user data
USER = {
    "card_number": "123456",
    # hashed version of PIN: 1234
    "pin": hashlib.sha256("1234".encode()).hexdigest(),
    "attempts": 0,
    "locked": False
}

def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()


@app.route("/atm-login", methods=["POST"])
def atm_login():
    data = request.json

    card = data.get("card_number")
    pin = data.get("pin")

    if USER["locked"]:
        return jsonify({"message": "Card locked"}), 403

    if card != USER["card_number"]:
        return jsonify({"message": "Invalid card"}), 401

    if hash_pin(pin) == USER["pin"]:
        USER["attempts"] = 0
        return jsonify({"message": "Login success"})
    else:
        USER["attempts"] += 1

        if USER["attempts"] >= 3:
            USER["locked"] = True
            return jsonify({
                "message": "Too many attempts. Card locked"
            }), 403

        return jsonify({
            "message": "Wrong PIN",
            "remaining": 3 - USER["attempts"]
        }), 401


if __name__ == "__main__":
    app.run(debug=True)