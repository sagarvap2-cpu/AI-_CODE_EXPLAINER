import streamlit as st
from ai_helper import explain_code

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Code Explainer",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Hide Streamlit default menu and footer */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Background */
.stApp{
    background: linear-gradient(135deg,#0f172a,#111827,#1e293b);
    color:white;
}

/* Main title */
.title{
    text-align:center;
    font-size:48px;
    font-weight:bold;
    color:#60A5FA;
    margin-top:10px;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:20px;
    margin-bottom:30px;
}

/* Card */
.card{
    background:rgba(255,255,255,0.05);
    padding:25px;
    border-radius:20px;
    border:1px solid rgba(255,255,255,0.1);
    backdrop-filter:blur(10px);
    box-shadow:0 8px 20px rgba(0,0,0,0.4);
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:#111827;
}

/* Button */
.stButton>button{
    width:100%;
    height:55px;
    border:none;
    border-radius:12px;
    background:linear-gradient(90deg,#3b82f6,#8b5cf6);
    color:white;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    transform:scale(1.02);
    transition:0.3s;
}

/* Text area */
textarea{
    border-radius:12px !important;
}

.footer{
    text-align:center;
    margin-top:40px;
    color:#94a3b8;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------


st.markdown(
    '<div class="title">🤖 AI CODE EXPLAINER</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Understand Your Code with AI in Seconds 🚀</div>',
    unsafe_allow_html=True
)

# Dashboard Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.info("⚡ Powered by Groq")

with col2:
    st.success("🤖 AI Ready")

with col3:
    st.warning("🚀 Fast Inference")
# ---------------- SIDEBAR ----------------

st.sidebar.title("⚙️ Settings")

language = st.sidebar.selectbox(
    "Programming Language",
    [
        "Python",
        "C",
        "C++",
        "Java",
        "JavaScript",
        "HTML",
        "CSS",
        "Other"
    ]
)
model = st.sidebar.selectbox(
    "🤖 AI Model",
    [
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant"
    ]
)
uploaded_file = st.sidebar.file_uploader(
    "📂 Upload Code File",
    type=["py", "cpp", "c", "java", "js", "html", "css"]
)

# Read uploaded file
uploaded_code = ""

if uploaded_file is not None:
    try:
        uploaded_code = uploaded_file.read().decode("utf-8")
        st.sidebar.success("✅ File uploaded successfully!")
    except Exception:
        st.sidebar.error("❌ Unable to read the uploaded file.")

st.sidebar.info("""
### Features

✅ AI Explanation

✅ Line by Line

✅ Complexity

✅ Bug Detection

✅ Best Practices
""")

st.sidebar.markdown("---")

st.sidebar.markdown("""
## 👨‍💻 About

**AI Code Explainer**

Version 1.0

Developer: **Sagar**

Powered by:

- 🐍 Python
- 🎈 Streamlit
- 🤖 Groq AI
""")
# ---------------- MAIN CARD ----------------

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("📝 Paste Your Code")

code = st.text_area(
    "Code Editor",
    value=uploaded_code,
    height=350,
    placeholder="Paste your code here..."
)

# ---------------- CODE STATISTICS ----------------

if code.strip():

    col1, col2, col3 = st.columns(3)

    lines = len(code.splitlines())
    words = len(code.split())
    chars = len(code)

    col1.metric("📄 Lines", lines)
    col2.metric("🔤 Words", words)
    col3.metric("🔠 Characters", chars)

st.write("")

# ---------------- EXPLAIN BUTTON ----------------

if st.button("🚀 Explain Code"):

    if code.strip() == "":
        st.warning("Please enter some code.")

    else:

        try:

            with st.spinner("🧠 Reading Code...\n⚡ Thinking...\n🤖 Generating Explanation..."):

             explanation = explain_code(code, language, model)
            st.success("✅ Analysis Completed!")

            st.markdown("## 🤖 AI Analysis")

            tab1, tab2 = st.tabs(["📖 Explanation", "📋 Raw Output"])

            with tab1:
             st.markdown(explanation)

            with tab2:
                st.code(explanation)

            st.download_button(
                "📥 Download Explanation",
                explanation,
                file_name="AI_Code_Explanation.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"❌ Error: {e}")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

st.markdown(
"""
<div style='text-align:center;color:gray;'>

🤖 AI Code Explainer | Powered by Groq AI

Built with ❤️ by <b>Sagar</b>

</div>
""",
unsafe_allow_html=True
)