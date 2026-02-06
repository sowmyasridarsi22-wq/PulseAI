from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
from groq import Groq
from model import predict_stage

load_dotenv()
app = Flask(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def parse_range(value):
    value = str(value).strip().replace(" ", "")

    # 65+  → 65
    if value.endswith("+"):
        base= float(value[:-1])
        return base +5

    # <50
    if value.startswith("<"):
        return float(value[1:]) - 0.5

    # >50
    if value.startswith(">"):
        return float(value[1:]) + 0.5

    # 34-51
    if "-" in value:
        low, high = value.split("-")
        return (float(low) + float(high)) / 2

    # single number
    return float(value)


def parse_bp(value):
    value = str(value).strip().replace(" ", "")

    # 140+
    if value.endswith("+"):
        base= int(value[:-1])
        return base +10

    # 111-120
    if "-" in value:
        low, high = value.split("-")
        return (int(low) + int(high)) // 2

    # single
    return int(value)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/result")
def result():
    return render_template("result.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    user_input = {
        "Age": int(parse_range(data["age"])),
        "History": data["history"],
        "Patient": data["patient"],
        "TakeMedication": data["medication"],
        "Severity": data["severity"],
        "BreathShortness": data["breath"],
        "VisualChanges": data["vision"],
        "NoseBleeding": data["nose"],
        "Whendiagnoused": str(data["diagnosed"]),   # categorical
        "Systolic": parse_bp(data["sys"]),
        "Diastolic": parse_bp(data["dia"]),
        "ControlledDiet": data["diet"],
    }

    stage = predict_stage(user_input)

    prompt = f"""
You are a medical assistant.

Patient blood pressure stage: {stage}

Provide:
- Risk level
- Lifestyle advice
- Diet recommendations
- When to consult a doctor

Keep it short and clear.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=300
    )

    suggestion = response.choices[0].message.content.strip()

    return jsonify({
        "stage": str(stage),
        "suggestion": suggestion
    })


if __name__ == "__main__":
    app.run(debug=True)