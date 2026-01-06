from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

user_state = {}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data.get("message", "").lower()

    response = ""

    # Greeting
    if msg in ["hi", "hello", "hey"]:
        response = (
            "👋 Welcome to **NutriSense**!\n\n"
            "I can help you with:\n"
            "• Protein intake\n"
            "• BMI calculation\n"
            "• Breakfast ideas\n"
            "• Water intake\n"
            "• Diet tips\n"
            "• Nutrition myths\n\n"
            "Click a button or type your question 😊"
        )

    # Protein
    elif "protein" in msg:
        response = (
            "💪 Proteins help build muscles and repair body tissues.\n\n"
            "Most adults need **0.8–1g protein per kg body weight per day**.\n"
            "Example: 60kg → 48–60g protein/day."
        )

    # Breakfast
    elif "breakfast" in msg:
        response = (
            "🍳 Healthy Breakfast Ideas:\n\n"
            "• Eggs\n"
            "• Oats\n"
            "• Fruits with nuts\n"
            "• Milk or curd\n"
            "• Vegetable upma"
        )

    # Water
    elif "water" in msg:
        response = (
            "💧 Water Intake Guide:\n\n"
            "• 2–3 liters per day\n"
            "• More if you exercise\n"
            "• Drink regularly, not all at once"
        )

    # Diet tips (FIXED)
    elif "diet" in msg:
        response = (
            "🥗 **Healthy Diet Tips**\n\n"
            "• Eat fruits & vegetables daily\n"
            "• Include protein in every meal\n"
            "• Avoid junk & sugary foods\n"
            "• Drink enough water\n"
            "• Eat on time\n\n"
            "Ask me for **meal plans** or **BMI-based advice** 😊"
        )

    # BMI Flow
    elif "bmi" in msg:
        user_state["step"] = "height"
        response = "📏 Please enter your **height in centimeters (cm)**."

    elif user_state.get("step") == "height":
        try:
            user_state["height"] = float(msg)
            user_state["step"] = "weight"
            response = "⚖️ Now enter your **weight in kilograms (kg)**."
        except:
            response = "❌ Please enter height in numbers only."

    elif user_state.get("step") == "weight":
        try:
            weight = float(msg)
            height = user_state["height"] / 100
            bmi = round(weight / (height * height), 1)
            user_state.clear()

            if bmi < 18.5:
                status = "Underweight"
            elif bmi < 25:
                status = "Normal weight"
            elif bmi < 30:
                status = "Overweight"
            else:
                status = "Obese"

            response = (
                f"📊 **Your BMI is {bmi}**\n\n"
                f"🩺 Category: **{status}**\n\n"
                "Would you like **diet tips** or **protein advice**?"
            )
        except:
            response = "❌ Please enter weight correctly."

    # Help
    elif "help" in msg:
        response = (
            "🤖 You can ask about:\n\n"
            "• Protein\n"
            "• BMI\n"
            "• Breakfast\n"
            "• Water\n"
            "• Diet\n"
            "• Nutrition myths"
        )

    else:
        response = "🤔 I didn’t understand that.\nTry typing **help**."

    return jsonify({"reply": response})


if __name__ == "__main__":
    app.run(debug=True)
