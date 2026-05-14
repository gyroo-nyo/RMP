import streamlit as st
import sqlite3 

def get_connection():
    conn = sqlite3.connect("rmp.db")
    conn.row_factory = sqlite3.Row
    return conn

def get_professors(department=None,search=None):
    conn =get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM professors WHERE 1=1"
    params =[]

    if department and department != "All":
        query += " AND department = ?"
        params.append(department)

    if search:
        query += " AND name LIKE ?"
        params.append(f"%{search}%")


    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return rows

st.set_page_config(page_title="RateMyProfessor",page_icon="🎓")
st.title("Welcome to RateMyProfessor! 🎓")
st.write("Rate Your Professors anpnymously")

st.divider()

col1,col2 = st.columns([2,1])

with col1:
    search = st.text_input("Search for a professor")
with col2:
    department = st.selectbox("Select Department",["All", "CSE AIML", "CSE", "ECE", "Mathematics"])

professors = get_professors(department = department,search = search)

if not professors:
    st.write("No professors found.")
else:
    st.subheader(f"showing {len(professors)} professors")
    for prof in professors:
        with st.container(border = True):
            st.markdown(f"### {prof['name']}")
            st.write(f"📚 **Subject:** {prof['subject_name']}")
            st.write(f"🏢 **Department:** {prof['department']}")
            st.button("View Reviews", key = f"view_{prof['id']}")


