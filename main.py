import streamlit as st
import os
from services.state.session_defaults import initial_session_defaults
from screens.dashboard import home_dashboard
from services.auth.login_wall import show_login, logout
from services.persistence.exercise_repository import init_db

# import sqlite3

# conn = sqlite3.connect("gym_trainer.db")
# cursor = conn.cursor()

# cursor.execute("DROP TABLE IF EXISTS users")

# conn.commit()
# conn.close()

def main():
    if 'is_logged_in' not in st.session_state:
        st.session_state['is_logged_in'] = None

    st.set_page_config(
        page_icon="🏋️‍♀️",
        page_title="fitvision",
        initial_sidebar_state="expanded",
        layout="centered"
    )

    initial_session_defaults()
    init_db()
    if st.session_state.is_logged_in == None:
        show_login()
    else: 
        st.sidebar.button("Sign out", on_click=logout)
        home_dashboard()

if __name__ == "__main__":
    main()
