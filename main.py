import streamlit as st
import psycopg2
import plotly.express as px
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

dbname = "IPLdata"
user = "postgres"
db_password = "postgres"
host = "localhost"

# Set page title
st.set_page_config(page_title="IPL Dashboard", page_icon="🏏",layout="centered")

# Set background image using CSS
background_image_url = "https://wallpapercave.com/wp/wp12855043.jpg"
background_style = f"""
    <style>
        .stApp {{
            background-image: url("{background_image_url}");
            background-size: 100% 100%;
            background-repeat: no-repeat;
            background-attachment: fixed;
            
        }}
    </style>
"""

# Apply the background style
st.markdown(background_style, unsafe_allow_html=True)

# Initialize connection.
# Uses st.cache_resource to only run once.
@st.cache_resource(max_entries=1, ttl=600)
def init_connection():
    return psycopg2.connect(**st.secrets["postgres"])

conn = init_connection()

# Perform query.
# Uses st.cache_data to only rerun when the query changes or after 10 min.
@st.cache_data(ttl=600)
def run_query(query):
    with conn.cursor() as cur:
        cur.execute(query)
        return cur.fetchall()

# Function to fetch and display data
def display_data(query, column_titles, subheading, limit=None):
    rows = run_query(query)
    data = pd.DataFrame(rows, columns=column_titles)
    
    if limit:
        st.subheader(subheading)
        st.dataframe(data.head(limit).style.set_properties(**{'font-size': '16px', 'font-weight': 'bold'}), use_container_width=True)
    else:
        st.subheader(subheading)
        st.dataframe(data.style.set_properties(**{'font-size': '16px', 'font-weight': 'bold'}), use_container_width=True)

# Function to get years for dropdown
def get_years():
    years_query = "SELECT DISTINCT EXTRACT(YEAR FROM match_date) as year FROM matches ORDER BY year;"
    years = run_query(years_query)
    years = [str(year[0]) for year in years]
    years.insert(0, "All Years")
    return years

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


def admin_dashboard():
    st.write("Welcome to the admin dashboard!")
    

def User_dashboard():
    st.title("User Dashboard")
    st.write("Welcome to the user dashboard!")

def login_page():
    st.title("IPL-Data Insights(2008-2022)!!")
    
        # User Registration
    new_username = st.text_input("Enter New Username:")
    new_password = st.text_input("Enter New Password:", type="password")
    confirm_password = st.text_input("Confirm Password:", type="password")

    # Handling empty fields during registration
    if st.button("Register Now"):
        if not new_username or not new_password or not confirm_password:
            st.error("Please enter username, password, and confirm password.")
        elif new_password != confirm_password:
            st.error("Passwords do not match. Please re-enter.")
        else:
            if register_user(new_username, new_password):
                st.success("User registration successful! You can now log in.")
                st.session_state.logged_in = False
                st.session_state.user_role = None
            else:
                st.error("Failed to register user. Please try again.")


    # Login Section
    st.write("Already have an account? Login Here:")
    username = st.text_input("Enter Username:")
    password = st.text_input("Enter Password:", type="password")
    role = st.selectbox("Role", ["User", "Admin"])

 
    if st.button("Login Now"):
        if not username or not password:
            st.error("Please enter both username and password.")
        else:
            if role == "Admin":
                if admin_login(username, password):
                    st.session_state.logged_in = True
                    st.session_state.user_role = "Admin"
                    st.write("Successfully logged In!!")
                    admin_dashboard()

                else:
                    st.error("Failed to admin-login!!")
            elif role == "User":
                if user_login(username, password):
                    st.session_state.logged_in = True
                    st.session_state.user_role = "User"
                    #st.write("Successfully logged In!!")
                    st.experimental_rerun()
                    #st.button('Welcome to the exciting journey of unraveling the mysteries of cricket------>', on_click=s.app())
                else:
                    st.error("Failed to user-login!!")



# Main App
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_role = None

if not st.session_state.logged_in:
    if st.session_state.user_role == "Admin":
        st.experimental_show(admin_dashboard)
    elif st.session_state.user_role == "User":
        st.experimental_show(User_dashboard)
    else:
        login_page()
else:

    st.write("<h4>Welcome to exciting journey of unraveling the mysteries of cricket through data!</h4>", unsafe_allow_html=True)
    st.sidebar.title('IPL Dashboard(2008-22)')
    a="1.Team's Winning Venues"
    b="2.Batsmen's Performance in a Match"
    c="3.Bowlers' Performance in a Match"
    d="4.Top 10 Batsmen in a Year."
    e="5.Top 10 Bowlers in a Year"
    f="6.Toss Impact on Match Results"
    g="7.Batsman vs. Bowler: Key Dismissals"
    h="8.Best Batsman per Match in a Year"
    i="9.Top 5 Bowlers as Batsmen in a Year"
    j="10.All-Rounders Count in a Match"

    x="Batting Records"
    y="Bowling Records"
    selected_page1 = st.sidebar.selectbox("Select Option", ["Select any Question",x,y])
    selected_question = st.sidebar.selectbox("Select Question", ["Select any Question", a, b, c, d, e, f, g, h, i, j])

    if selected_question=="Select any Question":

        # Select year
        selected_year = st.selectbox("Select Year", get_years())
        # Select number of entries to display
        selected_limit = st.select_slider("Select Number of Entries", options=[20, 50, 100])
        
        if selected_page1.startswith(x):
            query_batting_records = f"SELECT player_name, SUM(runs_scored) FROM batting, matches, players WHERE batting.match_id=matches.match_id AND players.player_id=batting.player_id AND EXTRACT(YEAR FROM matches.match_date) = {selected_year if selected_year != 'All Years' else 'EXTRACT(YEAR FROM matches.match_date)'} GROUP BY player_name ORDER BY SUM(runs_scored) DESC;"
            display_data(query_batting_records, ["Player Name", "Total Runs"], f"All Batting Records ({selected_year if selected_year != 'All Years' else 'All Years'})", selected_limit)
        elif selected_page1.startswith(y):
            query_bowling_records = f"SELECT player_name, SUM(wicket_delivery) FROM bowling, matches, players WHERE bowling.match_id=matches.match_id AND players.player_id=bowling.player_id AND bowling.dismissal_kind NOT IN ('retired hurt', 'retired out', 'run out', 'obstructing the field') AND EXTRACT(YEAR FROM matches.match_date) = {selected_year if selected_year != 'All Years' else 'EXTRACT(YEAR FROM matches.match_date)'} GROUP BY player_name ORDER BY SUM(wicket_delivery) DESC;"
            display_data(query_bowling_records, ["Player Name", "Total Wickets"], f"All Bowling Records ({selected_year if selected_year != 'All Years' else 'All Years'})", selected_limit)

    if selected_page1=="Select any Question":

        def draw_plot(data):
        # Create a bar plot using Plotly Express
            fig = px.bar(data, x='Stadium Name', y='Matches Won', color='Team Name',
                        labels={'Stadium Name': 'Stadium Name', 'Matches Won': 'Matches Won'},
                        title='Stadiums Where Each Team Has Won the Maximum Matches')

            # Customize layout
            fig.update_layout(xaxis_title='Stadium Name', yaxis_title='Matches Won')
            fig.update_xaxes(tickangle=90)  # Rotate x-axis labels

            # Display the bar plot in Streamlit
            st.plotly_chart(fig)


    ##for question 1
        if selected_question.startswith(a):
            query = """
            WITH TeamVenueWins AS (
                SELECT
                    team_name,
                    venue_name,
                    COUNT(*) AS match_count
                FROM (
                    SELECT
                        team1_name AS team_name,
                        venue_name
                    FROM
                        matches
                    WHERE
                        winning_team = team1_name

                    UNION ALL

                    SELECT
                        team2_name AS team_name,
                        venue_name
                    FROM
                        matches
                    WHERE
                        winning_team = team2_name
                ) AS subquery
                GROUP BY
                    team_name, venue_name
            )

            SELECT
                DISTINCT ON (team_name)
                team_name AS "Team Name",
                venue_name AS "Stadium Name",
                match_count AS "Matches Won"
            FROM TeamVenueWins
            ORDER BY team_name, match_count DESC;
            """
            result = run_query(query)
            if result:
                
                df = pd.DataFrame(result, columns=["Team Name", "Stadium Name", "Matches Won"])
                draw_plot(df)
                st.write(df)
                
            else:
                st.write("No data found")
    ##for question 4
        elif selected_question.startswith(d):
            year_input = st.number_input("Enter Year:", min_value=2008, max_value=2023, value=2019, step=1)    
            query = f"""
        select player_name,sum(runs_scored),count(distinct batting.match_id) AS total_matches_played
    from batting,matches,players 
    where batting.match_id=matches.match_id and players.player_id=batting.player_id and EXTRACT(YEAR FROM matches.match_date) = {year_input}
    group by player_name
    order by sum(runs_scored) desc limit 10; 
            """ 
            result = run_query(query)
            if result:
                df = pd.DataFrame(result, columns=["player_name", "totalruns","total_matches_played"])
                fig = px.bar(df, x='player_name', y='totalruns',
                labels={'player_name': 'Player Name', 'totalruns': 'Total Runs'},
                title='Total Runs by Player')

                # Customize layout (optional)
                fig.update_layout(xaxis_title='Player Name', yaxis_title='Total Runs')

                # Display the bar plot in Streamlit
                st.plotly_chart(fig)
            
            else:
                st.write("No data found")
        elif selected_question.startswith(e):
            year_input = st.number_input("Enter Year:", min_value=2008, max_value=2023, value=2019, step=1)    
            query = f"""
            select player_name,sum(wicket_delivery) as total_wickets
    from bowling,matches,players 
    where bowling.match_id=matches.match_id and players.player_id=bowling.player_id and bowling.dismissal_kind NOT IN ('retired hurt', 'retired out', 'run out', 'obstructing the field') and EXTRACT(YEAR FROM matches.match_date) = {year_input}
    group by player_name 
    order by sum(wicket_delivery) desc limit 10; 
            """ 
            result = run_query(query)
            if result:
                df = pd.DataFrame(result, columns=["player_name", "total_wickets"])
                #col1, col2 = st.columns([1, 2])
                # Display table in the first column
                #with col1:
                #st.write(df)

                # Display bar plot in the second column
                #with col2:
                bubble_sizes = df['total_wickets']  # You can change this to another column if needed

    # Create a bubble plot using Plotly Express
                fig = px.scatter(df, x='player_name', y='total_wickets', size=bubble_sizes, color='player_name',
                                labels={'player_name': 'Player Name', 'total_wickets': 'Total Wickets'},
                                title='Bubble Plot: Total Wickets Taken by Players',
                                hover_data={'total_wickets': True})

                # Customize layout
                fig.update_layout(xaxis_title='Player Name', yaxis_title='Total Wickets')

                # Display the bubble plot in Streamlit
                st.plotly_chart(fig)

                # Show total wickets on each bar
            
            else:
                st.write("No data found")

        elif selected_question.startswith(b):
            # Function to fetch data based on selected match ID
            def get_runs_by_batsmen(match_id):
                query = f"""
                    WITH RunsScored AS (
                SELECT
                    player_id,
                    SUM(runs_scored) AS total_runs
                FROM
                    batting
                WHERE
                    match_id = {match_id} -- Replace with the match_id you're interested in
                GROUP BY
                    player_id
            ),
            DismissalTypes AS (
                SELECT
                    player_id,
                    dismissal_kind
                FROM
                    batting
                WHERE
                    match_id = {match_id}
                    AND dismissal_kind IS NOT NULL
            )
            SELECT
                p.player_name AS "Batsman",
                COALESCE(rs.total_runs, 0) AS "Total Runs",
                COALESCE(dt.dismissal_kind, 'Not Dismissed') AS "Dismissal Type"
            FROM
                players AS p
            right JOIN RunsScored AS rs ON p.player_id = rs.player_id
            right JOIN DismissalTypes AS dt ON p.player_id = dt.player_id;

                """
                with conn.cursor() as cur:
                    cur.execute(query)
                    data = cur.fetchall()
                    columns = ['Player Name', 'Total Runs', 'Dismissal']
                    return pd.DataFrame(data, columns=columns)

            # Function to get distinct match IDs from the database
        
            def get_match_ids():
                query = "SELECT DISTINCT match_id FROM batting;"
                with conn.cursor() as cur:
                    cur.execute(query)
                    match_ids = [row[0] for row in cur.fetchall()]
                    return match_ids

            # Main Streamlit app
            st.title("Batsmen Performance in a Match")

            # Get the available match IDs
            match_ids = get_match_ids()

            # Display dropdown to select match ID
            selected_match_id = st.selectbox("## Select Match ID:", match_ids)

            if selected_match_id:
                st.write(f"### Showing data for Match ID: {selected_match_id}")
                batsmen_data = get_runs_by_batsmen(selected_match_id)

                if not batsmen_data.empty:
                    plt.figure(figsize=(13, 9))
                    ax = sns.barplot(data=batsmen_data, x='Player Name', y='Total Runs',hue='Dismissal')
                    plt.xlabel('Player Name', fontsize=15)
                    plt.ylabel('Total Runs', fontsize=15)
                    plt.title('Batsmen Performance in a Match"', fontsize=14)
                    plt.xticks(rotation=90,fontsize=15)
                    plt.legend(title='Dismissal', fontsize='large', title_fontsize='15')
                    # Show total wickets on each bar
                    for index, row in batsmen_data.iterrows():
                        ax.text(index, row['Total Runs'], str(row['Total Runs']), color='black', ha="center",fontsize=15)
                    st.pyplot(plt)
                    st.write(batsmen_data)
                else:
                    st.write("No data available for the selected match ID.")
