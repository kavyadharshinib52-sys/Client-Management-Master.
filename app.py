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
    clients data = conn.read(worksheet="Clients", ttl=0)
    wins data = conn.read(worksheet="Wins Praise", ttl=0)
except Exception:
    clients data = pd.DataFrame(columns=["Client Name", "Status", "Current Project", "Contact", "Folder Link"])
    wins data = pd.DataFrame(columns=["Client Name", "Appreciation Note", "Date", "Category"])

# Sidebar Navigation
menu = st.sidebar.selectbox("Navigation", ["Dashboard Overview", "Client Directory", "Add New Client", "Log Wins And Praise", "Task Reminders"])

if menu == "Dashboard Overview":
    st.subheader("📊 Management Analytics Overview")
    col1, col2, col3 = st.columns(3)
    
    total clients = len(clients data) if not clients data.empty else 0
    total wins = len(wins data) if not wins data.empty else 0
    
    col1.metric("Active Clients Tracked", total clients)
    col2.metric("Total Wins Logged", total wins)
    col3.metric("System Status", "Live & Secure")
    
    st.info("💡 Your data is safely synced to Google Sheets in the cloud, meaning nothing is ever lost when you close your browser.")

elif menu == "Client Directory":
    st.subheader("👥 Client Portfolio")
    
    if not clients data.empty:
        selected client = st.selectbox("Filter by Client Name", ["All Clients"] + list(clients data["Client Name"].unique()))
        
        if selected client != "All Clients":
            filtered client = clients data[clients data["Client Name"] == selected client]
            st.dataframe(filtered client, use_container_width=True)
            
            st.markdown(f"### 🏆 Recorded Wins for {selected client}")
            client wins = wins data[wins data["Client Name"] == selected client]
            if not client wins.empty:
                st.dataframe(client wins, use_container_width=True)
            else:
                st.info("No wins logged for this client yet.")
        else:
            st.dataframe(clients data, use_container_width=True)
    else:
        st.warning("No client records found. Add your first client using the sidebar.")

elif menu == "Add New Client":
    st.subheader("➕ Register New Client Project")
    
    with st.form("client form"):
        client name = st.text_input("Client Name / Business")
        current project = st.text_input("Project Type (e.g., SEO Strategy, Web Analytics)")
        status = st.selectbox("Project Status", ["Active", "Completed", "Pending Review"])
        contact = st.text_input("Contact Email or Phone")
        folder link = st.text_input("Google Drive Folder Link for Documents/Images")
        
        submit client = st.form_submit_button("Save Client to Cloud")
        
        if submit client and client name:
            new row = pd.DataFrame([{
                "Client Name": client name,
                "Status": status,
                "Current Project": current project,
                "Contact": contact,
                "Folder Link": folder link
            }])
            updated data = pd.concat([clients data, new row], ignore_index=True)
            conn.update(worksheet="Clients", data=updated data)
            st.success(f"Client '{client name}' successfully added!")
            st.rerun()

elif menu == "Log Wins And Praise":
    st.subheader("🏆 Track Appreciation & Success")
    
    with st.form("win form"):
        if not clients data.empty:
            client choice = st.selectbox("Select Client", list(clients data["Client Name"].unique()))
        else:
            client choice = st.text_input("Client Name")
            
        appreciation note = st.text_area("Appreciation Notes / Client Testimonial / Milestone")
        category = st.selectbox("Category", ["Positive Feedback", "SEO Ranking Win", "Project Milestone", "Client Praise"])
        
        submit win = st.form_submit_button("Save Win Record")
        
        if submit win and appreciation note:
            new win = pd.DataFrame([{
                "Client Name": client choice,
                "Appreciation Note": appreciation note,
                "Date": pd.Timestamp.today().strftime("%Y-%m-%d"),
                "Category": category
            }])
            updated wins = pd.concat([wins data, new win], ignore_index=True)
            conn.update(worksheet="Wins Praise", data=updated wins)
            st.success("Win logged successfully!")
            st.rerun()

elif menu == "Task Reminders":
    st.subheader("⏰ Phone Reminder & Alert Center")
    st.markdown("Since you use Google Sheets, you can automatically get phone notifications for your client deadlines using **Google Apps Script**.")
    
    st.markdown("""
    ### How to get phone alerts for your tasks:
    1. Open your **Google Sheet** containing your client data.
    2. Click on **Extensions** > **Apps Script** in the top menu.
    3. Paste a small automated script that checks your task deadlines and sends an alert email or notification straight to your phone via the Google Calendar app.
    """)
