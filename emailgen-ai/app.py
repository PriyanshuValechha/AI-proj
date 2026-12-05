import streamlit as st
from agent import generate_email

st.set_page_config(
    page_title="EmailGen AI",
    page_icon="📧"
)

st.title("📧 EmailGen AI")
st.write("Your intelligent email writing assistant")

user_input = st.text_area(
    "What email do you want to write?",
    placeholder="Write an email to HR asking about my application..."
)

tone = st.selectbox(
    "Choose email tone",
    [
        "Professional",
        "Formal",
        "Friendly",
        "Casual",
        "Persuasive"
    ]
)

if st.button("Generate Email"):

    if user_input.strip():

        with st.spinner("Writing your email..."):

            result = generate_email(user_input, tone)

            st.subheader("Generated Email")
            st.text_area(
                "Your email",
                value=result,
                height=300
            )

    else:
        st.warning("Please enter your email requirements.")