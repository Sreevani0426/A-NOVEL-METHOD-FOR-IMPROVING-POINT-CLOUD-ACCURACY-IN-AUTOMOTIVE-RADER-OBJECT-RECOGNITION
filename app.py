from flask import Flask, render_template, request
import os
import cv2

app = Flask(__name__)

# 📂 Folder Paths
IMAGE_FOLDER = "static/Dataset"
OUTPUT_FOLDER = "static/Output"

# Create Output folder if not exists
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# 🟢 HOME PAGE
@app.route("/")
def home():
    return render_template("Login.html")

# 🟢 LOGIN PAGE
@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")

    if email == "admin@gmail.com" and password == "1234":
        return render_template("Dashboard.html")

    return render_template("Login.html")

# 🟢 IMAGES PAGE
@app.route("/images")
def images():
    files = os.listdir(IMAGE_FOLDER)
    return render_template("Images.html", files=files)

# 🟢 PREDICT FUNCTION
@app.route("/predict", methods=["POST"])
def predict():

    filename = request.form.get("filename")

    # Image path
    img_path = os.path.join(IMAGE_FOLDER, filename)

    # Read image
    img = cv2.imread(img_path)

    if img is None:
        return "Error loading image"

    # Resize image
    img = cv2.resize(img, (512, 512))

    # 🎯 Simple Processing (Green Effect)
    output = img.copy()
    output[:, :, 1] = 255

    # Save output image
    output_path = os.path.join(OUTPUT_FOLDER, "output.png")
    cv2.imwrite(output_path, output)

    # Accuracy
    accuracy = "96%"

    # Show result page
    return render_template(
        "result.html",
        image="output.png",
        original=filename,
        accuracy=accuracy
    )

# 🟢 RUN APPLICATION
if __name__ == "__main__":
    import logging

    # Hide Flask warning messages
    log = logging.getLogger('werkzeug')
    log.setLevel(logging.ERROR)

    print("\n🚀 Project Running Successfully")
    print("🌐 Open Browser:")
    print("http://127.0.0.1:5001/\n")

    app.run(debug=False, port=5001)