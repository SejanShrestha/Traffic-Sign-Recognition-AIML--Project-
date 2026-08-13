import streamlit as st
import numpy as np
import cv2
from PIL import Image
from tensorflow.keras.models import load_model

IMG_SIZE = 30

classes = {
    0: "Speed Limit 20 km/h",
    1: "Speed Limit 30 km/h",
    2: "Speed Limit 50 km/h",
    3: "Speed Limit 60 km/h",
    4: "Speed Limit 70 km/h",
    5: "Speed Limit 80 km/h",
    6: "End Speed Limit 80 km/h",
    7: "Speed Limit 100 km/h",
    8: "Speed Limit 120 km/h",
    9: "No passing",
    10: "No passing for vehicles over 3.5 tons",
    11: "Right-of-way at intersection",
    12: "Priority road",
    13: "Yield",
    14: "Stop",
    15: "No vehicles",
    16: "Vehicles over 3.5 tons prohibited",
    17: "No entry",
    18: "General caution",
    19: "Dangerous curve left",
    20: "Dangerous curve right",
    21: "Double curve",
    22: "Bumpy road",
    23: "Slippery road",
    24: "Road narrows",
    25: "Construction",
    26: "Traffic signal",
    27: "Pedestrian crossing",
    28: "School crossing",
    29: "Cycles crossing",
    30: "Snow / Ice",
    31: "Animals",
    32: "Restriction ends",
    33: "Turn right ahead",
    34: "Turn left ahead",
    35: "Ahead only",
    36: "Go straight or right",
    37: "Go straight or left",
    38: "Keep right",
    39: "Keep left",
    40: "Roundabout",
    41: "End of restriction",
    42: "Priority end"
}

# Load trained model
model = load_model("model/traffic_sign_model.h5")

st.title("Traffic Sign Recognition System")

option = st.sidebar.selectbox(
    "Choose Prediction Method",
    ("Upload Image", "Webcam Detection")
)

# -------------------------------
# IMAGE UPLOAD PREDICTION
# -------------------------------

if option == "Upload Image":

    uploaded_file = st.file_uploader(
        "Upload Traffic Sign Image",
        type=["jpg","png","jpeg"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        st.image(image, caption="Uploaded Image")
        image = image.convert("RGB")

        img = image.resize((IMG_SIZE, IMG_SIZE))
        img = np.array(img)

        img = img / 255.0
        img = img.reshape(1,30,30,3)

        prediction = model.predict(img)

        class_id = np.argmax(prediction)
        

        st.success(f"Predicted Traffic Sign Class: {classes[class_id]}")

# -------------------------------
# WEBCAM DETECTION
# -------------------------------

if option == "Webcam Detection":

    st.write("Press start to open webcam")

    run = st.checkbox("Start Webcam")

    FRAME_WINDOW = st.image([])

    camera = cv2.VideoCapture(0)

    while run:

        ret, frame = camera.read()

        if not ret:
            st.write("Camera error")
            break

        frame = cv2.flip(frame,1)

        img = cv2.resize(frame,(IMG_SIZE,IMG_SIZE))
        img = img / 255.0
        img = img.reshape(1,30,30,3)

        prediction = model.predict(img)
        class_id = np.argmax(prediction)

        cv2.putText(
            frame,
            f"Class: {classes[class_id]}",
            (20,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )

        FRAME_WINDOW.image(frame)

    else:
        camera.release()