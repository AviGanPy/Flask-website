from flask import *

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():
    current_num = ""
    prev_num = ""
    operator = ""
    display = "0"
    if request.method == "POST":
        current_num = request.form.get("current_num", "")
        prev_num = request.form.get("prev_num", "")
        operator = request.form.get("operator", "")
        btn = request.form.get("btn", "")

        if btn == "C":
            current_num = ""
            prev_num = ""
            operator = ""
            display = "0"

        elif btn.isdigit() or btn == ".":
            if btn == "." and "." in current_num:
                pass
            else:
                current_num += btn
            display = current_num

        elif btn in ["+", "-", "*", "/"]:
            if current_num:
                prev_num = current_num
                current_num = ""
            operator = btn
            display = prev_num

        elif btn == "=" and prev_num and current_num and operator:
            try:
                current_num = float(current_num)
                prev_num = float(prev_num)
                if operator == "+":
                    result = prev_num + current_num
                elif operator == "-":
                    result = prev_num - current_num
                elif operator == "*":
                    result = prev_num * current_num
                elif operator == "/":
                    if current_num != 0:
                        result = prev_num / current_num
            except ZeroDivisionError:
                result = "Error: Division by zero"
            display = str(result)
    return render_template("index.html", current_num=current_num, prev_num=prev_num, operator=operator, display=display)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
            