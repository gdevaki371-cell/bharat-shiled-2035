import streamlit as st

st.title("🔐 COMMAND CENTER LOGIN")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    st.success("✅ Welcome, Officer! You are logged in.")
    st.write("Access Level: ADMIN")
    st.write("Modules Unlocked: AI, Map, Alerts, Database, Reports")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
else:
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    st.caption("Demo Login: username = admin , password = 2035")
    if st.button("Login"):
        if username == "admin" and password == "2035":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("❌ Wrong username or password")