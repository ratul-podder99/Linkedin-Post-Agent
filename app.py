import streamlit as st
from agent import generate_linkedin_post


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# Custom CSS
# --------------------------------------------------

st.markdown(
    """
    <style>

    /* Main container */
    .main {
        padding-top: 2rem;
    }

    /* Header */
    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .subtitle {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }

    /* LinkedIn preview */
    .linkedin-card {
        background-color: white;
        border: 1px solid #ddd;
        border-radius: 12px;
        padding: 24px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }

    .linkedin-header {
        display: flex;
        align-items: center;
        margin-bottom: 15px;
    }

    .profile-circle {
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background-color: #0A66C2;
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        font-weight: bold;
        margin-right: 12px;
    }

    .profile-name {
        font-weight: 600;
        font-size: 16px;
    }

    .profile-title {
        color: #777;
        font-size: 13px;
    }

    .post-content {
        white-space: pre-wrap;
        line-height: 1.6;
        font-size: 15px;
    }

    /* Stats */
    .stat-box {
        background-color: #f8f9fa;
        padding: 12px;
        border-radius: 8px;
        text-align: center;
        border: 1px solid #eee;
    }

    .stat-number {
        font-size: 20px;
        font-weight: 700;
    }

    .stat-label {
        font-size: 12px;
        color: #777;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Session State
# --------------------------------------------------

if "generated_post" not in st.session_state:
    st.session_state.generated_post = ""

if "topic" not in st.session_state:
    st.session_state.topic = ""

if "language" not in st.session_state:
    st.session_state.language = "English"


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    language = st.selectbox(
        "Post Language",
        [
            "English",
            "Bengali",
            "Spanish",
            "French",
            "German",
            "Italian",
            "Hindi",
        ],
        index=0,
    )

    st.session_state.language = language

    st.divider()

    st.markdown("### 💡 Tips")

    st.markdown(
        """
        For better posts:

        - Be specific about your topic
        - Mention your experience if relevant
        - Include the target audience
        - Mention important achievements
        - Keep the topic focused
        """
    )

    st.divider()

    st.caption("Powered by LangChain + Openai + Streamlit")


# Header


st.markdown(
    '<div class="main-title">💼 LinkedIn Post Generator</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    "Create engaging, professional LinkedIn posts using AI."
    "</div>",
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Input Section
# --------------------------------------------------

st.subheader("📝 Create Your Post")

topic = st.text_area(
    "What would you like to post about?",
    value=st.session_state.topic,
    placeholder=(
        "Example:\n"
        "I recently completed my machine learning project "
        "on brain tumor segmentation..."
    ),
    height=150,
)

st.session_state.topic = topic


# --------------------------------------------------
# Generate Button
# --------------------------------------------------

col1, col2, col3 = st.columns([2, 1, 1])

with col1:

    generate_button = st.button(
        "🚀 Generate LinkedIn Post",
        type="primary",
        use_container_width=True,
    )

with col2:

    regenerate_button = st.button(
        "🔄 Regenerate",
        use_container_width=True,
        disabled=not st.session_state.generated_post,
    )

with col3:

    clear_button = st.button(
        "🧹 Clear",
        use_container_width=True,
    )


# --------------------------------------------------
# Clear
# --------------------------------------------------

if clear_button:

    st.session_state.generated_post = ""
    st.session_state.topic = ""

    st.rerun()


# --------------------------------------------------
# Generate
# --------------------------------------------------

if generate_button or regenerate_button:

    if not topic.strip():

        st.warning("Please enter a topic first.")

    else:

        with st.spinner("🤖 AI is writing your LinkedIn post..."):

            try:

                post = generate_linkedin_post(
                    topic=topic,
                    language=language,
                )

                st.session_state.generated_post = post

            except Exception as e:

                st.error(
                    "Something went wrong while generating the post."
                )

                st.exception(e)


# --------------------------------------------------
# Output Section
# --------------------------------------------------

if st.session_state.generated_post:

    st.divider()

    st.subheader("✨ Generated Post")

    post = st.session_state.generated_post

    # Statistics
    word_count = len(post.split())
    character_count = len(post)

    stat1, stat2, stat3 = st.columns(3)

    with stat1:
        st.markdown(
            f"""
            <div class="stat-box">
                <div class="stat-number">{word_count}</div>
                <div class="stat-label">Words</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with stat2:
        st.markdown(
            f"""
            <div class="stat-box">
                <div class="stat-number">{character_count}</div>
                <div class="stat-label">Characters</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with stat3:
        st.markdown(
            f"""
            <div class="stat-box">
                <div class="stat-number">{language}</div>
                <div class="stat-label">Language</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    # Two-column layout
    preview_col, editor_col = st.columns(2)

    # --------------------------------------------------
    # LinkedIn Preview
    # --------------------------------------------------

    with preview_col:

        st.markdown("### 👀 Preview")

        st.markdown(
            f"""
            <div class="linkedin-card">

                <div class="linkedin-header">

                    <div class="profile-circle">
                        R
                    </div>

                    <div>
                        <div class="profile-name">
                            Your Name
                        </div>

                        <div class="profile-title">
                            AI / ML Enthusiast · Data Science
                        </div>
                    </div>

                </div>

                <div class="post-content">
                    {post.replace(chr(10), '<br>')}
                </div>

            </div>
            """,
            unsafe_allow_html=True,
        )

    # --------------------------------------------------
    # Editable Post
    # --------------------------------------------------

    with editor_col:

        st.markdown("### ✏️ Edit Your Post")

        edited_post = st.text_area(
            "You can edit the generated content before posting.",
            value=post,
            height=400,
            label_visibility="collapsed",
        )

        st.session_state.generated_post = edited_post

        st.download_button(
            label="⬇️ Download Post",
            data=edited_post,
            file_name="linkedin_post.txt",
            mime="text/plain",
            use_container_width=True,
        )
