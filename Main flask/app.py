from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def main():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()

    current_num = data.get("current_num", "")
    prev_num = data.get("prev_num", "")
    operator = data.get("operator", "")
    btn = data.get("btn", "")
    display = data.get("display", "0")

    if btn == "C":
        current_num = ""
        prev_num = ""
        operator = ""
        display = "0"

    elif btn.isdigit() or btn == ".":
        if btn == ".":
            if "." not in current_num:
                current_num = current_num + "." if current_num else "0."
        else:
            current_num += btn

        display = current_num

    elif btn in ["+", "-", "*", "/"]:
        if current_num:
            if prev_num and operator:
                # Calculate the previous operation first
                try:
                    a = float(prev_num)
                    b = float(current_num)

                    if operator == "+":
                        result = a + b
                    elif operator == "-":
                        result = a - b
                    elif operator == "*":
                        result = a * b
                    else:
                        if b == 0:
                            raise ZeroDivisionError
                        result = a / b

                    current_num = str(result)
                except ZeroDivisionError:
                    return jsonify({
                        "display": "Cannot divide by zero",
                        "current_num": "",
                        "prev_num": "",
                        "operator": ""
                    })

            prev_num = current_num
            current_num = ""

        operator = btn
        display = prev_num or "0"

    elif btn == "=" and prev_num and current_num and operator:
        try:
            a = float(prev_num)
            b = float(current_num)

            if operator == "+":
                result = a + b
            elif operator == "-":
                result = a - b
            elif operator == "*":
                result = a * b
            elif operator == "/":
                if b == 0:
                    raise ZeroDivisionError
                result = a / b

            display = str(result)
            current_num = str(result)
            prev_num = ""
            operator = ""

        except ZeroDivisionError:
            display = "Cannot divide by zero"
            current_num = ""
            prev_num = ""
            operator = ""

    return jsonify({
        "display": display,
        "current_num": current_num,
        "prev_num": prev_num,
        "operator": operator
    })

@app.route("/about.html")
def about():
    return render_template("about.html")

@app.route("/index.html")
def home():
    return render_template("index.html")
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
