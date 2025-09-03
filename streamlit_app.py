import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8001"
st.set_page_config(layout="wide")
st.title("Me-API Playground 🚀")

st.info("Ensure the FastAPI server is running before using this dashboard.")

# Initialize session state for form fields
if "profile_name" not in st.session_state:
    st.session_state.profile_name = ""
if "profile_email" not in st.session_state:
    st.session_state.profile_email = ""
if "skill_name" not in st.session_state:
    st.session_state.skill_name = ""
if "project_title" not in st.session_state:
    st.session_state.project_title = ""
if "project_desc" not in st.session_state:
    st.session_state.project_desc = ""
if "selected_skill_names" not in st.session_state:
    st.session_state.selected_skill_names = []

# --- 1. Create Profile ---
with st.expander("Step 1: Create Your Profile", expanded=True):
    with st.form("profile_form", clear_on_submit=False):
        st.subheader("Create Profile")
        st.text_input("Name", key="profile_name")
        st.text_input("Email", key="profile_email")
        if st.form_submit_button("Save Profile"):
            name = st.session_state.profile_name.strip()
            email = st.session_state.profile_email.strip()
            if name and email:
                payload = {"name": name, "email": email}
                try:
                    response = requests.post(f"{BASE_URL}/profile/", json=payload)
                    if response.status_code == 400:
                        detail = response.json().get("detail", "Unknown error")
                        st.warning(f"Could not create profile: {detail}")
                    else:
                        response.raise_for_status()
                        st.success("Profile created successfully!")
                        st.json(response.json())
                except requests.exceptions.RequestException as e:
                    st.error("Error creating profile")
                    st.error(str(e))

# Helper to fetch skills safely
def fetch_skills():
    try:
        res = requests.get(f"{BASE_URL}/skills/")
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException:
        return []

# --- 2. Add Skills ---
with st.expander("Step 2: Add Your Skills", expanded=True):
    with st.form("skill_form", clear_on_submit=False):
        st.subheader("Add a Skill")
        st.text_input("Skill (e.g., Python, FastAPI)", key="skill_name")
        if st.form_submit_button("Save Skill"):
            skill_name = st.session_state.skill_name.strip()
            if skill_name:
                payload = {"name": skill_name}
                try:
                    response = requests.post(f"{BASE_URL}/skills/", json=payload)
                    if response.status_code == 400:
                        detail = response.json().get("detail", "Unknown error")
                        st.warning(f"Could not save skill: {detail}")
                    else:
                        response.raise_for_status()
                        st.success(f"Skill '{skill_name}' saved!")
                        # Clear only the skill field after success
                        st.session_state.skill_name = ""
                except requests.exceptions.RequestException as e:
                    st.error("Error creating skill")
                    st.error(str(e))

    current_skills = fetch_skills()
    if current_skills:
        st.caption("Current skills")
        st.table(current_skills)

# --- 3. Add Projects ---
with st.expander("Step 3: Add a Project", expanded=True):
    st.subheader("Add a Project")
    skills_list = fetch_skills()
    available_skills = {s["name"]: s["id"] for s in skills_list}

    if not available_skills:
        st.warning("No skills found. Please add skills in Step 2 before adding a project.")
    else:
        with st.form("project_form", clear_on_submit=False):
            st.text_input("Project Title", key="project_title")
            st.text_area("Project Description", key="project_desc")
            st.multiselect(
                "Select Skills for this Project",
                options=list(available_skills.keys()),
                key="selected_skill_names",
            )
            
            if st.form_submit_button("Save Project"):
                title = st.session_state.project_title.strip()
                desc = st.session_state.project_desc.strip()
                selected_names = st.session_state.selected_skill_names
                if title and selected_names:
                    skill_ids = [available_skills[name] for name in selected_names]
                    payload = {"title": title, "description": desc, "skill_ids": skill_ids}
                    try:
                        response = requests.post(f"{BASE_URL}/projects/", json=payload)
                        response.raise_for_status()
                        st.success(f"Project '{title}' saved!")
                        st.json(response.json())
                        # Clear project fields only after success
                        st.session_state.project_title = ""
                        st.session_state.project_desc = ""
                        st.session_state.selected_skill_names = []
                    except requests.exceptions.RequestException as e:
                        st.error("Error creating project")
                        st.error(str(e))

    # Show existing projects
    try:
        projects_res = requests.get(f"{BASE_URL}/projects/")
        projects_res.raise_for_status()
        projects = projects_res.json()
        if projects:
            # Make a simple display-friendly structure
            display_rows = []
            for p in projects:
                display_rows.append({
                    "id": p.get("id"),
                    "title": p.get("title"),
                    "description": p.get("description"),
                    "skills": ", ".join([s.get("name") for s in p.get("skills", [])])
                })
            st.caption("Existing projects")
            st.table(display_rows)
    except requests.exceptions.RequestException as e:
        st.info("Projects will appear here once created.") 