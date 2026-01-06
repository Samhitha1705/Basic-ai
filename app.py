from flask import Flask, render_template, request, jsonify, session

app = Flask(__name__)
app.secret_key = "nutrisense-secret-key"


def nutrisense_response(user_message):
    msg = user_message.lower()
    last_topic = session.get("last_topic")
    bmi_step = session.get("bmi_step")

    # --------------------
    # BMI FLOW
    # --------------------
    if "bmi" in msg or "body mass index" in msg:
        session["bmi_step"] = "height"
        return "📏 Please enter your **height in centimeters (cm)**."

    if bmi_step == "height":
        try:
            height = float(msg)
            session["height"] = height
            session["bmi_step"] = "weight"
            return "⚖️ Now enter your **weight in kilograms (kg)**."
        except ValueError:
            return "❌ Please enter a valid number for height (e.g., 165)."

    if bmi_step == "weight":
        try:
            weight = float(msg)
            height = session.get("height")

            bmi = weight / ((height / 100) ** 2)
            bmi = round(bmi, 1)

            if bmi < 18.5:
                status = "Underweight"
            elif bmi < 25:
                status = "Normal weight"
            elif bmi < 30:
                status = "Overweight"
            else:
                status = "Obese"

            session.pop("bmi_step", None)
            session.pop("height", None)

            return (
                f"📊 **Your BMI is {bmi}**\n\n"
                f"🩺 Category: **{status}**\n\n"
                "Let me know if you want diet or fitness advice 😊"
            )
        except ValueError:
            return "❌ Please enter a valid number for weight (e.g., 60)."

    # --------------------
    # NORMAL CHAT LOGIC
    # --------------------
    if "hello" in msg or "hi" in msg:
        session["last_topic"] = None
        return (
            "👋 Hello! Welcome to NutriSense.\n\n"
            "I help you understand food, nutrition, and healthy eating "
            "in a simple and clear way."
        )

    # ✅ FIX: Quantity question MUST come before topic keyword
    elif "how much" in msg and last_topic == "protein":
        return (
            "📊 Protein needs depend on body weight.\n\n"
            "Most adults need **0.8–1g protein per kg body weight per day**.\n"
            "Example: If you weigh 60kg → 48–60g protein daily."
        )

    elif "protein" in msg:
        session["last_topic"] = "protein"
        return (
            "💪 Proteins help build muscles and repair body tissues.\n\n"
            "Examples include eggs, pulses, milk, nuts, and beans."
        )

    elif "breakfast" in msg:
        session["last_topic"] = "breakfast"
        return (
            "🍳 A healthy breakfast boosts energy and focus.\n\n"
            "Good options: fruits with nuts, eggs, oats, or milk."
        )

    elif "water" in msg:
        session["last_topic"] = "water"
        return (
            "💧 Drinking water supports digestion and circulation.\n\n"
            "Aim for about 2–3 liters per day."
        )

    elif "myth" in msg:
        return (
            "❌ Myth: Skipping meals helps weight loss.\n\n"
            "✅ Truth: Balanced meals improve metabolism and energy."
        )

    elif "help" in msg:
        return (
            "🤖 You can ask me:\n\n"
            "• Calculate my BMI\n"
            "• Protein intake\n"
            "• Breakfast ideas\n"
            "• Water intake\n"
            "• Nutrition myths"
        )

    else:
        return (
            "🤔 I’m not sure about that yet.\n\n"
            "Try asking about food, nutrition, BMI, or type **help**."
        )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    reply = nutrisense_response(user_message)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)
