from flask import Flask, request, jsonify
from holidays import get_holiday

app = Flask(__name__)

@app.route("/holiday")
def holiday():
    date = request.args.get("date")
    result = get_holiday(date)

    if result:
        return jsonify({
            "date": date,
            "holiday": result,
            "is_holiday": True,
            "status": "closed"
        })

    return jsonify({
        "date": date,
        "holiday": None,
        "is_holiday": False,
        "status": "open"
    })

app.run(debug=True)