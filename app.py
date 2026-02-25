import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from PIL import Image
import pytesseract

# 🔹 Set Tesseract path (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# 🔹 Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# 🔹 Load model
model = genai.GenerativeModel("gemini-2.5-flash")

# 🔹 Page config
st.set_page_config(page_title="Fake News Detector", page_icon="📰")

st.title("📰 AI Fake News Detector for Students")
st.write("Paste news text OR upload an image of news.")

# 🔹 Text input
news_text = st.text_area("Enter news text:", height=200)

# 🔹 Image upload
uploaded_file = st.file_uploader("Or upload a news image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    extracted_text = pytesseract.image_to_string(image)
    st.write("📝 Extracted Text:")
    st.write(extracted_text)

    news_text = extracted_text

# 🔹 Analyze button
if st.button("Analyze News"):
    if news_text.strip() == "":
        st.warning("Please enter text or upload an image.")
    else:
        with st.spinner("Analyzing..."):
            prompt = f"""
First detect the language of the following news text.

Then respond FULLY in that same language.
Do NOT translate to English.
Use the exact same language as the input.

Provide:
1. Verdict (Fake/Real/Uncertain)
2. Confidence score
3. Reason
4. Short summary

News:
{news_text}
"""
            response = model.generate_content(prompt)

            st.subheader("🔎 Analysis Result")
            st.write(response.text)