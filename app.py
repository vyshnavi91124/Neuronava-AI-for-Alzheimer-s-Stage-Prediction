import streamlit as st
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image

# Define class labels
CLASSES = ['Mild Impairment', 'Moderate Impairment', 'No Impairment', 'Very Mild Impairment']

# Load the pre-trained model
model = load_model(r"C:\\Users\\MYPC\\Desktop\\alzhemiers\\data\\my_model_1.h5")

# App title
st.title("🧠 Alzheimer's Disease Prediction")

# Patient's name input
patient_name = st.text_input("Enter the patient's name:")

# Image upload
uploaded_file = st.file_uploader("Upload a brain MRI image", type=["jpg", "jpeg", "png"])

if uploaded_file and patient_name:
    # Display the uploaded image
    img = Image.open(uploaded_file).convert("RGB")  # Ensure image is in RGB
    st.image(img, caption=f"Uploaded Image for {patient_name}", use_column_width=True)

    # Preprocess the image
    img = img.resize((176, 176))  # Resize to match the model's input
    img_array = np.array(img)
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    img_array = img_array / 255.0  # Normalize

    # Make prediction
    predictions = model.predict(img_array)
    predicted_index = np.argmax(predictions)
    predicted_label = CLASSES[predicted_index]
    confidence = predictions[0][predicted_index] * 100

    # Display the prediction
    st.markdown(
        f"<h2 style='text-align: center; color: green;'>Prediction for {patient_name}: {predicted_label}</h2>",
        unsafe_allow_html=True
    )
    st.markdown(
        f"<p style='text-align: center;'>Confidence: {confidence:.2f}%</p>",
        unsafe_allow_html=True
    )

elif uploaded_file and not patient_name:
    st.warning("Please enter the patient's name above.")
