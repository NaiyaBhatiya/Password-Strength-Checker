import streamlit as st

# import the same function from your CLI file
from password_checker import score_password

st.title("Password Strength Checker")

st.write("Enter a password below to check its strength.")

# password input
password = st.text_input("Password", type="password")

# button
if st.button("Check Password"):
    if not password:
        st.warning("Please enter a password.")
    else:
        result = score_password(password)

        st.subheader("Result")
        st.write("**Rating:**", result["rating"])
        st.write("**Score:**", result["score"])

        if result["reasons"]:
            st.subheader("Suggestions")
            for r in result["reasons"]:
                st.write("- ", r)
        else:
            st.success("Good: no obvious issues found.")
