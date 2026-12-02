# ============================================================
# STEP 1: IMPORT REQUIRED LIBRARIES
# ============================================================
# Streamlit: Builds the interactive web application.
# Joblib: Loads our previously saved machine learning model.
# ============================================================

# Import Streamlit for building the web application
import streamlit as st

# Import Joblib for loading saved machine learning files
import joblib

# Import os for working with file paths
import os

# ============================================================
# STEP 2: CONFIGURE THE STREAMLIT PAGE
# ============================================================
# Set the browser tab title, page icon, and layout.
# ============================================================

# Configure the Streamlit application page
st.set_page_config(
    page_title="Spam or Love Letter Detector",
    page_icon="💌",
    layout="centered"
)

# ============================================================
# STEP 3: LOAD THE TRAINED MODEL AND TF-IDF VECTORIZER
# ============================================================
# Load the saved LinearSVC model and TF-IDF vectorizer.
# These files will be used to classify new SMS messages.
# ============================================================

# Define the path to the models directory
MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")

# Load the trained LinearSVC model
model = joblib.load(
    os.path.join(MODELS_DIR, "linear_svc_spam_classifier.pkl")
)

# Load the saved TF-IDF vectorizer
tfidf = joblib.load(
    os.path.join(MODELS_DIR, "tfidf_vectorizer.pkl")
)

# ============================================================
# STEP 4: CREATE THE APPLICATION TITLE AND INTRODUCTION
# ============================================================
# Display the application title and a short description
# explaining what the spam classifier does.
# ============================================================

# Display the main application title
st.title("💌 Is This Email a Scam or a Love Letter?")

# Display a subtitle
st.subheader("SMS Spam Detection System")

# Explain the purpose of the application
st.write(
    "Welcome! Enter an SMS message below, and our machine "
    "learning model will determine whether it is SPAM or HAM."
)

# Display a divider
st.divider()

# ============================================================
# STEP 5: CREATE THE SMS INPUT AREA
# ============================================================
# Allow users to enter or paste an SMS message.
# ============================================================

# Display instructions above the input area
st.write("### 📩 Enter Your SMS Message")

# Create a text area for entering an SMS message
user_message = st.text_area(
    "Type or paste your message here:",
    placeholder="Example: Congratulations! You have won a free prize. Call now!",
    height=150
)

# ============================================================
# STEP 6: CREATE THE PREDICTION BUTTON
# ============================================================
# Create a button that users click to classify their SMS.
# ============================================================
# Create the prediction button
predict_button = st.button(
    "🔍 Predict Message",
    use_container_width=True
)

# ============================================================
# STEP 7: IMPLEMENT THE SPAM PREDICTION LOGIC
# ============================================================
# Check whether the user entered a message.
# Convert the message into TF-IDF features.
# Use the trained model to predict SPAM or HAM.
# Display the prediction result.
# ============================================================
# Check whether the prediction button has been clicked
if predict_button:

    # Check whether the user entered a message
    if user_message.strip() == "":
        st.warning("⚠️ Please enter an SMS message first.")

    else:
        # Convert the user's message into TF-IDF features
        message_tfidf = tfidf.transform([user_message])

        # Predict the message using the trained LinearSVC model
        prediction = model.predict(message_tfidf)

        # Check the prediction and display the result
        if prediction[0] == 1:
            st.error("🚨 This message is SPAM!")

        else:
            st.success("✅ This message is HAM (Legitimate).")


# ============================================================
# STEP 8: ADD THE APPLICATION FOOTER
# ============================================================
# Display project information at the bottom of the page.
# ============================================================
# Add some spacing before the footer
st.divider()

# Display project information
st.caption(
    "Developed using Python, Streamlit, Scikit-learn "
    "and LinearSVC | SMS Spam Detection Project"
)     