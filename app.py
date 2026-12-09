
import streamlit as st
from tools import identify_issue
from llm import generate_response

# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="AI IT Helpdesk Agent",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------
# Application Header
# --------------------------------

st.title("🤖 AI IT Helpdesk Agent")

st.write("### Welcome to AI-powered IT Support!")

st.write(
    "Describe your IT issue below. "
    "Our AI helpdesk assistant will help you."
)

st.divider()

# --------------------------------
# User Input
# --------------------------------

issue = st.text_area(
    "Enter your IT issue:",
    placeholder="Example: My laptop is not connecting to VPN.",
    height=120
)

# --------------------------------
# Submit Issue
# --------------------------------

if st.button("Submit Issue", type="primary"):

    if issue.strip():

        st.success("Your IT issue has been received!")

        # Display reported issue
        st.write("### 📝 Reported Issue:")
        st.write(issue)

        # Identify issue using knowledge base
        result = identify_issue(issue)

        # Display identified issue
        st.write("### 🔍 Identified Issue:")
        st.subheader(result["issue_type"])

        # Prepare knowledge base information
        knowledge_context = "\n".join(
            result["solutions"]
        )

        # --------------------------------
        # Gemini AI Response
        # --------------------------------

        st.write("### 🤖 Gemini AI Helpdesk Response:")

        try:

            with st.spinner(
                "Gemini AI is analyzing your IT issue..."
            ):

                ai_response = generate_response(
                    issue,
                    knowledge_context
                )

            if ai_response and ai_response.strip():

                st.markdown(ai_response)

            else:

                raise ValueError(
                    "Gemini returned an empty response."
                )

        except Exception as e:

            # Display fallback message
            st.warning(
                "Gemini AI is temporarily unavailable."
            )

            st.info(
                "You can still use our standard IT "
                "troubleshooting recommendations."
            )

            # Display knowledge base solutions
            st.write(
                "### 🛠️ Standard IT Helpdesk Recommendations:"
            )

            for solution in result["solutions"]:

                st.write("✅ " + solution)

            # Show technical error for debugging
            with st.expander("Technical Error Details"):

                st.code(str(e))

            st.caption(
                "Please try the Gemini AI service again later."
            )

    else:

        st.warning("Please enter your IT issue.")

# --------------------------------
# Footer
# --------------------------------

st.divider()

st.caption(
    "AI IT Helpdesk Agent | Python + Streamlit + Gemini AI"
)
