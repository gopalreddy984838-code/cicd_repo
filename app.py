import streamlit as st

st.set_page_config(
    page_title="EKS Demo",
    page_icon="🚀"
)

st.title("Welcome to AWS EKS! hi")

st.write("My first Streamlit application deployed using CI/CD.")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.success(f"Hello {name}! Application is working.")

st.info("Deployed using Docker, AWS ECR, EKS and GitHub Actions.")
