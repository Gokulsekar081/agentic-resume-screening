import streamlit as st
import requests
import os

# Set page config for a better look
st.set_page_config(page_title="Resume Screening App", page_icon="📄", layout="centered")

st.title("📄 Resume Screening App")
st.markdown("---")

# Sidebar for API Key
with st.sidebar:
    st.header("Settings")
    user_api_key = st.text_input("Enter OpenAI API Key", type="password", help="If not provided, the app will try to use the key from the .env file.")
    st.info("Your API key is only used for the current request and is not stored.")

uploaded_file = st.file_uploader("Upload a resume (PDF)", type="pdf")

if uploaded_file is not None:
    st.success(f"File uploaded successfully: {uploaded_file.name}")

    if st.button("Process Resume", type="primary"):
        with st.spinner("Analyzing resume..."):
            # Prepare headers if API key is provided
            headers = {}
            if user_api_key:
                headers["x-openai-api-key"] = user_api_key

            try:
                response = requests.post(
                    "http://localhost:8000/screening/",
                    files={"resume": uploaded_file},
                    headers=headers
                )
                
                if response.status_code == 200:
                    st.markdown("---")
                    st.subheader("✅ Screening Result")
                    
                    data = response.json()
                    
                    # Layout for results
                    col1, col2 = st.columns(2)
                    with col1:
                        status = data.get("candidate_status", "Rejected")
                        if status == "Selected":
                            st.success(f"**Status:** {status}")
                        else:
                            st.error(f"**Status:** {status}")
                    
                    with col2:
                        match = data.get("skill_match_percentage", 0)
                        st.metric("Skill Match", f"{match}%")

                    st.markdown(f"**Detailed Feedback:**\n\n{data.get('reason', 'No detailed feedback provided.')}")
                    
                    if data.get("matched_skills"):
                        st.markdown("**Matched Skills:**")
                        st.write(", ".join(data.get("matched_skills")))
                
                else:
                    error_msg = response.json().get("detail", response.text)
                    st.error(f"Error processing resume: {error_msg}")
                    if "401" in str(error_msg) or "invalid_api_key" in str(error_msg):
                        st.warning("Hint: Please check if your OpenAI API Key is valid and entered correctly in the sidebar.")
                        
            except Exception as e:
                st.error(f"Could not connect to the backend server: {e}")
                st.info("Make sure the backend is running with 'uvicorn app.main:app --reload'")

st.markdown("---")
st.caption("Agentic Resume Screening - Powered by OpenAI")
