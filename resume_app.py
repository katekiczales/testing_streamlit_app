import pandas as pd
import streamlit as st


st.set_page_config(page_title="Interactive Resume", page_icon=":briefcase:", layout="wide")

# -------- Resume Data --------
PROFILE = {
    "name": "Jane Doe",
    "title": "Aspiring AI/ML Engineer",
    "location": "Available for Remote Roles",
    "email": "Not publicly listed",
    "linkedin": "linkedin.com/in/jane-doe",
    "summary": (
        "Motivated AI enthusiast focused on building practical machine learning "
        "solutions, interactive data apps, and user-friendly software experiences."
    ),
}

skills_df = pd.DataFrame(
    [
        {"Skill": "Python", "Category": "Programming", "Proficiency": 92},
        {"Skill": "SQL", "Category": "Programming", "Proficiency": 78},
        {"Skill": "Pandas", "Category": "Data", "Proficiency": 88},
        {"Skill": "NumPy", "Category": "Data", "Proficiency": 84},
        {"Skill": "Scikit-Learn", "Category": "ML", "Proficiency": 82},
        {"Skill": "TensorFlow", "Category": "ML", "Proficiency": 72},
        {"Skill": "Streamlit", "Category": "Tools", "Proficiency": 90},
        {"Skill": "Git/GitHub", "Category": "Tools", "Proficiency": 80},
    ]
)

education_df = pd.DataFrame(
    [
        {
            "Institution": "University of California, Berkeley",
            "Degree": "B.S. in Data Science",
            "Year": "2024",
        }
    ]
)

work_history_df = pd.DataFrame(
    [
        {
            "Role": "ML Intern",
            "Company": "Insight Analytics",
            "Start Year": 2023,
            "End Year": 2024,
            "Impact": "Built churn prediction model that improved retention campaigns by 14%.",
        },
        {
            "Role": "Data Analyst Intern",
            "Company": "Bright Retail",
            "Start Year": 2022,
            "End Year": 2023,
            "Impact": "Automated reporting dashboards and reduced weekly reporting time by 40%.",
        },
        {
            "Role": "Research Assistant",
            "Company": "Campus AI Lab",
            "Start Year": 2021,
            "End Year": 2022,
            "Impact": "Evaluated NLP models and co-authored a poster on text classification.",
        },
    ]
)

projects = [
    {
        "name": "Resume Matcher",
        "description": "Compared resumes against job descriptions using NLP keyword scoring.",
        "tech": ["Python", "NLP", "Streamlit"],
    },
    {
        "name": "Sales Forecast Dashboard",
        "description": "Built demand forecasting app with interactive trend visualizations.",
        "tech": ["Pandas", "Scikit-Learn", "Streamlit"],
    },
    {
        "name": "Image Classifier",
        "description": "Trained and deployed a CNN model for multi-class image recognition.",
        "tech": ["TensorFlow", "Python"],
    },
]


# -------- Header --------
st.title(f"{PROFILE['name']} - Interactive Resume")
st.subheader(PROFILE["title"])
st.write(PROFILE["summary"])

with st.expander("Contact Information"):
    st.write(f"Location: {PROFILE['location']}")
    st.write(f"Email: {PROFILE['email']}")
    st.write(f"LinkedIn: {PROFILE['linkedin']}")


# -------- Sidebar Controls (Interactive Widgets) --------
st.sidebar.header("Customize View")

selected_category = st.sidebar.selectbox(
    "Skill category", options=["All"] + sorted(skills_df["Category"].unique().tolist())
)

min_proficiency = st.sidebar.slider(
    "Minimum skill proficiency", min_value=50, max_value=100, value=70, step=5
)

year_focus = st.sidebar.select_slider(
    "Show work experience from year",
    options=[2021, 2022, 2023, 2024],
    value=2021,
)

show_projects = st.sidebar.checkbox("Show projects section", value=True)


# -------- Filtering Logic --------
filtered_skills = skills_df[skills_df["Proficiency"] >= min_proficiency]
if selected_category != "All":
    filtered_skills = filtered_skills[filtered_skills["Category"] == selected_category]

filtered_work = work_history_df[work_history_df["End Year"] >= year_focus].copy()
filtered_work["Duration (Years)"] = filtered_work["End Year"] - filtered_work["Start Year"]


# -------- Main Content --------
col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown("### Skills Table")
    st.dataframe(
        filtered_skills.sort_values(by="Proficiency", ascending=False),
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("### Education")
    st.table(education_df)

with col2:
    st.markdown("### Skill Proficiency Chart")
    if filtered_skills.empty:
        st.info("No skills match the selected filters. Lower the minimum proficiency.")
    else:
        chart_df = filtered_skills.set_index("Skill")[["Proficiency"]]
        st.bar_chart(chart_df, use_container_width=True)


st.markdown("### Work Experience")
if filtered_work.empty:
    st.warning("No work history entries match the selected year range.")
else:
    st.dataframe(
        filtered_work.sort_values(by="End Year", ascending=False),
        use_container_width=True,
        hide_index=True,
    )

st.markdown("### Experience Timeline Chart")
timeline_df = work_history_df.copy()
timeline_df["Years Since Start"] = 2024 - timeline_df["Start Year"]
st.bar_chart(
    timeline_df.set_index("Role")[["Years Since Start"]],
    use_container_width=True,
)

if show_projects:
    st.markdown("### Projects")
    for project in projects:
        st.markdown(f"**{project['name']}**")
        st.write(project["description"])
        st.caption(f"Tech: {', '.join(project['tech'])}")
