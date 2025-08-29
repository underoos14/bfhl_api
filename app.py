# app.py
from flask import Flask, request, jsonify

app = Flask(__name__)

FULL_NAME = "john_doe"
DOB = "17091999"
EMAIL = "john@xyz.com"
ROLL_NUMBER = "ABCD123"

def process_data(data):
    even_numbers = []
    odd_numbers = []
    alphabets = []
    special_characters = []
    sum_numbers = 0
    concat_chars = []

    for item in data:
        if item.isdigit():
            num = int(item)
            sum_numbers += num
            if num % 2 == 0:
                even_numbers.append(item)
            else:
                odd_numbers.append(item)
        elif item.isalpha():
            alphabets.append(item.upper())
            concat_chars.extend(list(item))
        else:
            special_characters.append(item)

    concat_chars = concat_chars[::-1]
    alt_caps = ""
    for i, ch in enumerate(concat_chars):
        alt_caps += ch.upper() if i % 2 == 0 else ch.lower()

    return {
        "is_success": True,
        "user_id": f"{FULL_NAME}_{DOB}",
        "email": EMAIL,
        "roll_number": ROLL_NUMBER,
        "odd_numbers": odd_numbers,
        "even_numbers": even_numbers,
        "alphabets": alphabets,
        "special_characters": special_characters,
        "sum": str(sum_numbers),
        "concat_string": alt_caps
    }

@app.route("/bfhl", methods=["POST"])
def bfhl():
    try:
        json_data = request.get_json()
        data = json_data.get("data", []) if json_data else []
        response = process_data(data)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({
            "is_success": False,
            "error": str(e)
        }), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)