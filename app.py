
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI IT Helpdesk Agent",
    page_icon="🤖",
    layout="centered"
)

# Application title
st.title("🤖 AI IT Helpdesk Agent")

st.subheader("Welcome to AI-powered IT Support!")

st.write(
    "Describe your IT issue below. "
    "Our helpdesk assistant will help you."
)

# User input
user_issue = st.text_area(
    "Describe your IT issue:",
    placeholder="Example: My laptop is not connecting to VPN..."
)

# Submit button
if st.button("Submit IT Issue"):
    if user_issue.strip():
        st.success("Your IT issue has been received!")
        st.write("Reported issue:")
        st.write(user_issue)
    else:
        st.warning("Please describe your IT issue first.")

st.divider()
st.caption("AI IT Helpdesk Agent | Python + Streamlit")
