
import streamlit as st

st.set_page_config(page_title="Loan Approval System", page_icon="🏦")

st.title("🏦 Loan Approval System")
st.write("Enter applicant details to check loan eligibility.")

st.divider()

name = st.text_input("Enter your name")

st.subheader("Applicant Details")

salary = st.number_input(
    "Enter your salary",
    min_value=0,
    step=1000
)

age = st.number_input(
    "Enter your age",
    min_value=1,
    max_value=100
)

credit_score = st.slider(
    "Enter your credit score",
    min_value=0,
    max_value=100,
    value=50
)

if st.button("Check Loan Approval"):

    if name.strip() == "":
        st.warning("Please enter your name.")

    elif age < 18:
        st.error("Loan Rejected: Minimum age is 18 years.")

    elif salary < 15000:
        st.error("Loan Rejected: Minimum salary is ₹15,000.")

    elif credit_score < 70:
        st.error("Loan Rejected: Credit score must be 70 or above.")

    else:
        st.success(name + ", Your Loan is Approved!")
        st.balloons()

    st.divider()
    st.write("### Application Summary")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Salary: ₹", salary)
    st.write("Credit Score:", credit_score)
