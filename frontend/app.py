
from pathlib import Path
import sys
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from backend.utils.documents import (
    format_docx,
    format_pdf,
    format_txt,
)

from backend.utils.text import safe_filename, text_to_html

LOGO_PATH = PROJECT_ROOT / "assets" / "logo.png"

st.set_page_config(
    page_title="Student Profile Generator",
    page_icon="🎓",
    layout="wide",
)

st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🎓 Student Personal Profile Generator</div>',
            unsafe_allow_html=True)
st.markdown('<div class="subtitle">Create your professional student profile in minutes</div>',
            unsafe_allow_html=True)

st.info(
    "Fill in your details below and generate a profile document "
    "that you can download and use for different applications."
)

if "generated_document" not in st.session_state:
    st.session_state.generated_document = ""

if "document_type" not in st.session_state:
    st.session_state.document_type = "Student Personal Profile"

st.header("1. Personal Information")

col1, col2 = st.columns(2)

with col1:
    full_name = st.text_input("Full Name *")
    dob = st.text_input("Date of Birth", placeholder="DD-MM-YYYY")
    gender = st.selectbox(
        "Gender",
        ["Select", "Male", "Female", "Other"]
    )
    email = st.text_input("Email Address *")

with col2:
    mobile = st.text_input("Mobile Number *")
    address = st.text_area("Address", height=100)

st.divider()
st.header("2. Educational Details")

col1, col2 = st.columns(2)

with col1:
    school_10 = st.text_input("10th School Name")
    marks_10 = st.text_input("10th Marks / Percentage")
    school_12 = st.text_input("12th School Name")

with col2:
    marks_12 = st.text_input("12th Marks / Percentage")
    group = st.text_input("Group / Stream")
    passing_year = st.text_input("Year of Passing")

st.divider()
st.header("3. Skills and Interests")

technical_skills = st.text_area(
    "Technical Skills",
    placeholder="Example: Python, HTML, CSS, MS Office"
)
personal_skills = st.text_area(
    "Personal Skills",
    placeholder="Example: Communication, Teamwork, Leadership"
)
hobbies = st.text_area("Hobbies and Interests")
achievements = st.text_area("Achievements")

st.divider()
st.header("4. Family Details")

col1, col2 = st.columns(2)

with col1:
    father_name = st.text_input("Father's Name")
    mother_name = st.text_input("Mother's Name")

with col2:
    parent_contact = st.text_input("Parent / Guardian Contact")

st.divider()
st.header("5. Declaration")

place = st.text_input("Place")
declaration_date = st.text_input(
    "Date",
    placeholder="DD-MM-YYYY"
)
signature = st.text_input("Student Signature (Type your name)")

st.caption("* Required fields")

if st.button("🚀 Generate Student Profile", type="primary",
             use_container_width=True):

    if not full_name.strip():
        st.error("Please enter your full name.")
    elif not email.strip():
        st.error("Please enter your email address.")
    elif not mobile.strip():
        st.error("Please enter your mobile number.")
    else:
        profile = f"""
STUDENT PERSONAL PROFILE

PERSONAL INFORMATION

Full Name: {full_name}
Date of Birth: {dob}
Gender: {gender if gender != "Select" else "Not provided"}
Email Address: {email}
Mobile Number: {mobile}
Address: {address}

EDUCATIONAL DETAILS

10th School Name: {school_10}
10th Marks / Percentage: {marks_10}
12th School Name: {school_12}
12th Marks / Percentage: {marks_12}
Group / Stream: {group}
Year of Passing: {passing_year}

SKILLS AND INTERESTS

Technical Skills: {technical_skills}
Personal Skills: {personal_skills}
Hobbies and Interests: {hobbies}
Achievements: {achievements}

FAMILY DETAILS

Father's Name: {father_name}
Mother's Name: {mother_name}
Parent / Guardian Contact: {parent_contact}

DECLARATION

I hereby declare that the information provided above is
true and correct to the best of my knowledge.

Place: {place}
Date: {declaration_date}

Student Signature: {signature}
"""

        st.session_state.generated_document = profile
        st.success("Your student profile has been generated!")

if st.session_state.generated_document:

    st.divider()
    st.header("Generated Student Profile")

    tab_preview, tab_edit = st.tabs(["👁️ Preview", "✏️ Edit"])

    with tab_preview:
        html = text_to_html(st.session_state.generated_document)
        st.markdown(
            f"""
            <div style="
                background-color:#f8fafc;
                color:#111827;
                padding:25px;
                border-radius:12px;
                line-height:1.8;
                border:1px solid #ddd;
            ">
                {html}
            </div>
            """,
            unsafe_allow_html=True,
        )

    with tab_edit:
        edited_document = st.text_area(
            "Edit your profile",
            value=st.session_state.generated_document,
            height=500,
        )

        if st.button("💾 Save Edits"):
            st.session_state.generated_document = edited_document
            st.success("Your changes have been saved.")
            st.rerun()

    st.subheader("Download Your Profile")

    current_text = st.session_state.generated_document
    filename = safe_filename("Student Personal Profile")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.download_button(
            "⬇️ Download TXT",
            data=format_txt(current_text),
            file_name=f"{filename}.txt",
            mime="text/plain",
            use_container_width=True,
        )

    with col2:
        st.download_button(
            "⬇️ Download DOCX",
            data=format_docx(
                current_text,
                "Student Personal Profile",
                str(LOGO_PATH) if LOGO_PATH.exists() else None,
            ),
            file_name=f"{filename}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True,
        )

    with col3:
        st.download_button(
            "⬇️ Download PDF",
            data=format_pdf(
                current_text,
                "Student Personal Profile",
                str(LOGO_PATH) if LOGO_PATH.exists() else None,
            ),
            file_name=f"{filename}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

st.divider()

st.caption(
    "Privacy note: Your profile contains personal information. "
    "Download it securely and share it only with people or institutions you trust."
)
