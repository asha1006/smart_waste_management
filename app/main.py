import streamlit as st
from image_capture import capture_image
from model_predict import predict_waste
from summarizer import get_summary
from geolocation import get_location, create_map, get_area_coordinates
from auth import authenticate
import os

# Set Streamlit page layout
st.set_page_config(layout="wide")
st.markdown("<h1 style='text-align: center;'>🗑️ Smart Waste Management Dashboard</h1>", unsafe_allow_html=True)

# Login Session Management
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# ------------------ 🔐 LOGIN PAGE ------------------ #
if not st.session_state.logged_in:
    st.subheader("🔐 Login")
    user = st.text_input("Username")
    passwd = st.text_input("Password", type="password")
    if st.button("Login"):
        if authenticate(user, passwd):
            st.success("✅ Logged in successfully")
            st.session_state.logged_in = True
        else:
            st.error("❌ Invalid credentials. Try again.")

# ------------------ 📊 MAIN DASHBOARD ------------------ #
else:
    st.subheader("📸 Capture or Upload Waste Image")

    method = st.radio("Choose Image Input Method:", ("📷 Capture from Camera", "📁 Upload from File"))
    img_path = None

    if method == "📷 Capture from Camera":
        if st.button("📸 Capture Waste Image"):
            try:
                img_path = capture_image()
            except Exception as e:
                st.error(f"⚠️ Camera Error: {e}")
    else:
        uploaded_file = st.file_uploader("📁 Upload Waste Image", type=["jpg", "jpeg", "png"])
        if uploaded_file is not None:
            img_path = os.path.join("static", "images", uploaded_file.name)
            with open(img_path, "wb") as f:
                f.write(uploaded_file.read())

    if img_path:
        try:
            st.image(img_path, caption="📷 Waste Image", use_container_width=True)

            # Predict the waste type
            st.subheader("🔍 Prediction")
            label = predict_waste(img_path)
            st.write(f"🧾 Detected waste type: **{label}**")

            # Summarize precautions using LLaMA/GPT
            st.subheader("📋 Precautions and Summary")
            summary = get_summary(label)
            st.markdown(summary)

            # Choose between automatic geolocation or manual city/area input
            st.subheader("📍 Location Info")
            location_mode = st.radio("Select Location Method", ["🌐 Use My Current Location (via IP)", "📝 Select City & Area Manually"])

            if location_mode == "🌐 Use My Current Location (via IP)":
                lat, lon = get_location()
            else:
                city = st.selectbox("Select City", ["Hyderabad", "Mumbai", "Delhi", "Bangalore", "Chennai"])
                area = st.text_input("Enter Area Name (e.g., Kompally, Maisammaguda)")

                if city and area:
                    lat, lon = get_area_coordinates(city, area)
                    st.info(f"🗺️ Showing Map for: {city} - {area}")
                else:
                    st.warning("❗ Please enter both city and area name.")
                    lat, lon = None, None

            # Show Map
            if lat is not None and lon is not None:
                st.subheader("🗺️ Location Map")
                map_file = create_map(lat, lon, label)
                st.components.v1.html(open(map_file, 'r').read(), height=400)

        except Exception as e:
            st.error(f"⚠️ Error occurred: {e}") 