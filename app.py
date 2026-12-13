import streamlit as st

from granite_model import (
    simplify_content,
    generate_summary,
    answer_question
)

from document_processor import extract_text


st.set_page_config(
    page_title="EduSimplify AI",
    page_icon="📚",
    layout="wide"
)

# Header
st.title("📚 EduSimplify AI")
st.subheader("Your AI-powered academic learning assistant")

st.write(
    "Understand difficult academic concepts through "
    "simple explanations powered by IBM Granite."
)

st.divider()

# Sidebar
st.sidebar.title("Learning Settings")

level = st.sidebar.selectbox(
    "Choose your learning level",
    ["Beginner", "Intermediate", "Advanced"]
)

st.sidebar.info(
    "Upload your study material and let EduSimplify "
    "help you understand it."
)

# Upload document
st.header("1. Upload Study Material")

uploaded_file = st.file_uploader(
    "Upload your PDF or TXT file",
    type=["pdf", "txt"]
)

if uploaded_file:
    try:
        document_text = extract_text(uploaded_file)

        if not document_text.strip():
            st.error(
                "No readable text found. "
                "Please upload a text-based PDF or TXT file."
            )
        else:
            st.session_state["document_text"] = document_text

            st.success("Document uploaded successfully!")

            st.write(
                f"Extracted approximately "
                f"{len(document_text.split())} words."
            )

    except Exception as e:
        st.error(f"Document processing error: {e}")

# Manual text input
st.header("2. Enter Academic Content")

manual_text = st.text_area(
    "Paste your academic notes or topic here",
    height=180,
    placeholder="Enter your study material..."
)

if manual_text.strip():
    st.session_state["document_text"] = manual_text

content = st.session_state.get("document_text", "")

st.divider()

if content:

    st.header("3. Simplify Your Content")

    if st.button("✨ Simplify Content", type="primary"):
        with st.spinner("IBM Granite is simplifying your content..."):
            try:
                # Limit input length for practical model use
                result = simplify_content(
                    content[:10000],
                    level
                )

                st.session_state["simplified"] = result

            except Exception as e:
                st.error(f"IBM Granite error: {e}")

    if "simplified" in st.session_state:
        st.subheader("Simplified Explanation")
        st.markdown(st.session_state["simplified"])

        st.download_button(
            "Download Simplified Content",
            data=st.session_state["simplified"],
            file_name="simplified_notes.txt",
            mime="text/plain"
        )

    st.divider()

    st.header("4. Generate Summary")

    if st.button("Generate Summary"):
        with st.spinner("Generating summary..."):
            try:
                summary = generate_summary(content[:10000])
                st.session_state["summary"] = summary

            except Exception as e:
                st.error(f"Summary error: {e}")

    if "summary" in st.session_state:
        st.markdown(st.session_state["summary"])

    st.divider()

    st.header("5. Ask Questions About Your Notes")

    question = st.text_input(
        "Enter your question",
        placeholder="What is the main concept?"
    )

    if st.button("Get Answer"):
        if question.strip():
            with st.spinner("Finding your answer..."):
                try:
                    response = answer_question(
                        content[:10000],
                        question
                    )

                    st.markdown("### AI Answer")
                    st.markdown(response)

                except Exception as e:
                    st.error(f"Question answering error: {e}")
        else:
            st.warning("Please enter a question.")

else:
    st.info(
        "Please upload a study document or paste academic "
        "content to begin."
    )

st.divider()

st.caption(
    "EduSimplify AI | Powered by IBM Granite | "
    "Python and Streamlit"
)