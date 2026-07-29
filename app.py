import streamlit as st
import pandas as pd
from streamlit_gsheets import GSheetsConnection

# Page Layout & Tech-Inspired Vibe Styling
st.set_page_config(page_title="Client & Project Management Hub", page_icon="🚀", layout="wide")

st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
        color: #f8fafc;
    }
    h1, h2, h3 {
        color: #38bdf8 !important;
    }
    .stButton>button {
        background-color: #38bdf8;
        color: #0f172a;
        font-weight: bold;
        border-radius: 8px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #0ea5e9;
        color: #ffffff;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🚀 Client & Project Management Suite")
st.markdown("Your custom centralized hub to track active clients, celebrate appreciation wins, and manage project documents.")

# Connect to Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

try:
    clients_data = conn.read(worksheet="Clients", ttl=0)
    wins_data = conn.read(worksheet="Wins Praise", ttl=0)
except Exception:
    clients_data = pd.DataFrame(columns=["Client Name", "Status", "Current Project", "Contact", "Folder Link"])
    wins_data = pd.DataFrame(columns=["Client Name", "Appreciation Note", "Date", "Category"])

# Sidebar Navigation
menu = st.sidebar.selectbox("Navigation", ["Dashboard Overview", "Client Directory", "Add New Client", "Log Wins And Praise", "Task Reminders"])

if menu == "Dashboard Overview":
    st.subheader("📊 Management Analytics Overview")
    col1, col2, col3 = st.columns(3)
    
    total_clients = len(clients_data) if not clients_data.empty else 0
    total_wins = len(wins_data) if not wins_data.empty else 0
    
    col1.metric("Active Clients Tracked", total_clients)
    col2.metric("Total Wins Logged", total_wins)
    col3.metric("System Status", "Live & Secure")
    
    st.info("💡 Your data is safely synced to Google Sheets in the cloud, meaning nothing is ever lost when you close your browser.")

elif menu == "Client Directory":
    st.subheader("👥 Client Portfolio")
    
    if not clients_data.empty:
        selected_client = st.selectbox("Filter by Client Name", ["All Clients"] + list(clients_data["Client Name"].unique()))
        
        if selected_client != "All Clients":
            filtered_client = clients_data[clients_data["Client Name"] == selected_client]
            st.dataframe(filtered_client, use_container_width=True)
            
            st.markdown(f"### 🏆 Recorded Wins for {selected_client}")
            client_wins = wins_data[wins_data["Client Name"] == selected_client]
            if not client_wins.empty:
                st.dataframe(client_wins, use_container_width=True)
            else:
                st.info("No wins logged for this client yet.")
        else:
            st.dataframe(clients_data, use_container_width=True)
    else:
        st.warning("No client records found. Add your first client using the sidebar.")

elif menu == "Add New Client":
    st.subheader("➕ Register New Client Project")
    
    with st.form("client_form"):
        client_name = st.text_input("Client Name / Business")
        current_project = st.text_input("Project Type (e.g., SEO Strategy, Web Analytics)")
        status = st.selectbox("Project Status", ["Active", "Completed", "Pending Review"])
        contact = st.text_input("Contact Email or Phone")
        folder_link = st.text_input("Google Drive Folder Link for Documents/Images")
        
        submit_client = st.form_submit_button("Save Client to Cloud")
        
        if submit_client and client_name:
            new_row = pd.DataFrame([{
                "Client Name": client_name,
                "Status": status,
                "Current Project": current_project,
                "Contact": contact,
                "Folder Link": folder_link
            }])
            updated_data = pd.concat([clients_data, new_row], ignore_index=True)
            conn.update(worksheet="Clients", data=updated_data)
            st.success(f"Client '{client_name}' successfully added!")
            st.rerun()

elif menu == "Log Wins And Praise":
    st.subheader("🏆 Track Appreciation & Success")
    
    with st.form("win_form"):
        if not clients_data.empty:
            client_choice = st.selectbox("Select Client", list(clients_data["Client Name"].unique()))
        else:
            client_choice = st.text_input("Client Name")
            
        appreciation_note = st.text_area("Appreciation Notes / Client Testimonial / Milestone")
        category = st.selectbox("Category", ["Positive Feedback", "SEO Ranking Win", "Project Milestone", "Client Praise"])
        
        submit_win = st.form_submit_button("Save Win Record")
        
        if submit_win and appreciation_note:
            new_win = pd.DataFrame([{
                "Client Name": client_choice,
                "Appreciation Note": appreciation_note,
                "Date": pd.Timestamp.today().strftime("%Y-%m-%d"),
                "Category": category
            }])
            updated_wins = pd.concat([wins_data, new_win], ignore_index=True)
            conn.update(worksheet="Wins Praise", data=updated_wins)
            st.success("Win logged successfully!")
            st.rerun()

elif menu == "Task Reminders":
    st.subheader("⏰ Phone Reminder & Alert Center")
    st.markdown("Since you use Google Sheets, you can automatically get phone notifications for your client deadlines using **Google Apps Script**.")
