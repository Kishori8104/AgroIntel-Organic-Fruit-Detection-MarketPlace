from flask import Flask, render_template, request, jsonify
import base64
import tensorflow as tf
import numpy as np
import cv2

app = Flask(__name__)

generated_otp = ""

# ================= LOAD AI MODEL ================= #

model = tf.keras.models.load_model("organic_model.h5")

# ================= ROUTES ================= #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/farmer-login")
def farmer_login():
    0
    return render_template("farmer_login.html")


@app.route("/farmer-dashboard")
def farmer_dashboard():
    return render_template("dashboard.html")


@app.route("/customer-login")
def customer_login():
    return render_template("customer_login.html")


@app.route("/customer_dashboard")
def customer_dashboard():
    return render_template("customer_dashboard.html")


@app.route("/admin_login")
def admin_login():
    return render_template("admin_login.html")


# ================= OTP ================= #

@app.route("/send-otp", methods=["POST"])
def send_otp():

    global generated_otp

    mobile = request.form.get("mobile")

    if not mobile:

        return jsonify({
            "status": "error",
            "message": "Mobile required ❌"
        })

    generated_otp = "1234"

    print("Generated OTP:", generated_otp)

    return jsonify({
        "status": "success",
        "message": "OTP Sent ✅"
    })


@app.route("/verify-otp", methods=["POST"])
def verify_otp():

    user_otp = request.form.get("otp")

    if str(user_otp) == str(generated_otp):

        return jsonify({
            "status": "verified"
        })

    else:

        return jsonify({
            "status": "failed"
        })


# ================= AI IMAGE ANALYSIS ================= #

@app.route("/analyze-image", methods=["POST"])
def analyze_image():

    try:

        data = request.json

        if not data:
            return jsonify({
                "result": "No data received ❌"
            })

        image = data.get("image")

        if not image:
            return jsonify({
                "result": "No image provided ❌"
            })

        # REMOVE BASE64 HEADER
        image_data = base64.b64decode(image.split(",")[1])

        # CONVERT TO NUMPY
        np_arr = np.frombuffer(image_data, np.uint8)

        # IMAGE DECODE
        img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        if img is None:
            return jsonify({
                "result": "Image decode failed ❌"
            })

        # RESIZE
        img = cv2.resize(img, (128, 128))

        # NORMALIZE
        img = img / 255.0

        # RESHAPE
        img = np.reshape(img, (1, 128, 128, 3))

        # PREDICT
        prediction = model.predict(img)

        print("Prediction:", prediction)

        confidence = float(prediction[0][0])

        # RESULT
        if confidence > 0.5:

            result = "Organic ✅"
            percent = round(confidence * 100, 2)

        else:

            result = "Non Organic ❌"
            percent = round((1 - confidence) * 100, 2)

        return jsonify({
            "result": result,
            "confidence": f"{percent}%"
        })

    except Exception as e:

        print("ERROR:", str(e))

        return jsonify({
            "result": f"Server Error ❌ {str(e)}"
        })


# ================= RUN ================= #

if __name__ == "__main__":

    app.run(debug=True)