from flask import Flask, render_template_string, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def table():
    number = None
    table = []

    if request.method == "POST":
        number = int(request.form["number"])
        table = [(number, i, number * i) for i in range(1, 11)]

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Multiplication Table Generator</title>
        <style>
            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #333;

                /* Animated Background */
                background: linear-gradient(-45deg, #667eea, #764ba2, #43cea2, #185a9d);
                background-size: 400% 400%;
                animation: gradientBG 10s ease infinite;
            }

            @keyframes gradientBG {
                0% {
                    background-position: 0% 50%;
                }
                50% {
                    background-position: 100% 50%;
                }
                100% {
                    background-position: 0% 50%;
                }
            }

            .container {
                background: white;
                padding: 30px 40px;
                border-radius: 12px;
                width: 350px;
                box-shadow: 0 15px 30px rgba(0,0,0,0.25);
                text-align: center;
                animation: fadeIn 0.8s ease-in-out;
            }

            @keyframes fadeIn {
                from {
                    opacity: 0;
                    transform: translateY(20px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            h1 {
                margin-bottom: 20px;
                color: #444;
            }

            input[type="number"] {
                width: 100%;
                padding: 12px;
                font-size: 16px;
                border-radius: 8px;
                border: 1px solid #ccc;
                margin-bottom: 15px;
                outline: none;
            }

            button {
                width: 100%;
                padding: 12px;
                font-size: 16px;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                background: #667eea;
                color: white;
                transition: 0.3s;
            }

            button:hover {
                background: #5a67d8;
                transform: scale(1.03);
            }

            .table-box {
                margin-top: 25px;
                padding: 15px;
                border-radius: 10px;
                background: #f7f7f7;
            }

            .table-box h3 {
                margin-bottom: 10px;
                color: #555;
            }

            .row {
                padding: 6px 0;
                font-size: 15px;
                border-bottom: 1px solid #ddd;
            }

            .row:last-child {
                border-bottom: none;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Table Generator</h1>

            <form method="POST">
                <input type="number" name="number" required placeholder="Enter a number">
                <button type="submit">Generate Table</button>
            </form>

            {% if table %}
            <div class="table-box">
                <h3>Table of {{ number }}</h3>
                {% for i, j, result in table %}
                    <div class="row">{{ i }} × {{ j }} = {{ result }}</div>
                {% endfor %}
            </div>
            {% endif %}
        </div>
    </body>
    </html>
    """

    return render_template_string(html, table=table, number=number)

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
