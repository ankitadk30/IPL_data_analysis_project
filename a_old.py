import streamlit as st
import psycopg2

dbname = "IPLdata"
user = "postgres"
db_password = "postgres"
host = "localhost"


# Define user_login and admin_login functions
def user_login(username, password):
    try:
        connection = psycopg2.connect(dbname=dbname, user=user, password=db_password, host=host)
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
        valid = cursor.fetchone() is not None
        cursor.close()
        connection.close()
        return valid
    except Exception as e:
        st.error(f"Error: {e}")
        return False

def admin_login(username, password):
    try:
        connection = psycopg2.connect(dbname=dbname, user=user, password=db_password, host=host)
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM admin WHERE username = %s AND password = %s", (username, password))
        valid = cursor.fetchone() is not None
        cursor.close()
        connection.close()
        return valid
    except Exception as e:
        st.error(f"Error: {e}")
        return False

# Define the registration function
def register_user(username, password):
    try:
        connection = psycopg2.connect(dbname=dbname, user=user, password=db_password, host=host)
        cursor = connection.cursor()
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        connection.commit()
        cursor.close()
        connection.close()
        return True
    except Exception as e:
        st.error(f"Error: {e}")
        return False

# Define your pages as functions
def home_page(user_role):
    st.title("Home Page")
    st.write(f"Welcome to the {user_role} dashboard!")

def admin_dashboard():
    st.title("Admin Dashboard")
    st.write("Welcome to the admin dashboard!")

def User_dashboard():
    st.title("User Dashboard")
    st.write("Welcome to the user dashboard!")
def login_page():
    st.title("Welcome to IPL-Data Insights(2008-2022)!!")
    
    # User Registration
    new_username = st.text_input("Enter New Username:")
    new_password = st.text_input("Enter New Password:", type="password")

    # Handling empty fields during registration
    if st.button("Register Now"):
        if not new_username or not new_password:
            st.error("Please enter both new username and password.")
        else:
            if register_user(new_username, new_password):
                st.success("User registration successful! You can now log in.")
                st.session_state.logged_in = False
                st.session_state.user_role = None
            else:
                st.error("Failed to user-registration!!. Please try again")

    # Login Section
    st.write("Already have an account? Login Here:")
    username = st.text_input("Enter Username:")
    password = st.text_input("Enter Password:", type="password")
    role = st.selectbox("Role", ["User", "Admin"])

    # Handling empty fields during login
    if st.button("Login Now"):
        if not username or not password:
            st.error("Please enter both username and password.")
        else:
            if role == "Admin":
                if admin_login(username, password):
                    st.session_state.logged_in = True
                    st.session_state.user_role = "Admin"
                    st.success("Admin login successful! Redirecting to Admin Dashboard...")
                else:
                    st.error("Failed to admin-login!!")
            elif role == "User":
                if user_login(username, password):
                    st.session_state.logged_in = True
                    st.session_state.user_role = "User"
                    st.success("User login successful! Redirecting to User Dashboard...")
                else:
                    st.error("Failed to user-login!!")

    
def app():
# Initialize the session state
   if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_role = None

# Render the appropriate page based on the user's role
   if st.session_state.logged_in:
    if st.session_state.user_role == "Admin":
        st.experimental_show(admin_dashboard)
    elif st.session_state.user_role == "User":
        st.experimental_show(User_dashboard)
   else:
    login_page()

                