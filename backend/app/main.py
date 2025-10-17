from flask import Flask, request, jsonify
from flask_cors import CORS
from transformers import pipeline


app = Flask(__name__)
CORS(
    app
)  # Enable CORS for all routes (frontend can now access backend without CORS issues)

model_name = "openai/gpt-oss-120b"

text_generator = pipeline("text-generation", model=model_name)


@app.route("/chat", methods=["POST"])
def chat():
    # get the userdata, which is in json formal -> convert it into a dictionary using .json
    user_input = request.json.get("message", "")  # json is a dictionary
    # Here you would typically process the user_input and generate a response

    if not user_input:
        return jsonify({"reply": "Please send a message"})

    try:
        # generate text from hugging face model
        result = text_generator(user_input, max_new_tokens=256, num_return_sequences=1)

        print(result)
        ai_reply = result[0]["generated_text"]
        return jsonify({"reply": ai_reply})
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"})


if __name__ == "__main__":
    app.run(debug=True)
