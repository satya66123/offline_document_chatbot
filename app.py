import streamlit as st
import re
import PyPDF2
import docx

# -------- File loaders --------
def extract_text_from_pdf(pdf_file):
    text_parts = []
    reader = PyPDF2.PdfReader(pdf_file)
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text_parts.append(page_text)
    return "\n".join(text_parts)

def extract_text_from_docx(docx_file):
    doc = docx.Document(docx_file)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_text_from_txt(txt_file):
    return txt_file.read().decode("utf-8", errors="ignore")

# -------- Parse Q&A --------
def parse_qna(text):
    """
    Parse Q&A pairs from text in format:
    Q: <question> A: <answer>
    Returns a dictionary {question_lower: answer}
    """
    pattern = r"Q:\s*(.*?)\s*A:\s*(.*?)(?=\nQ:|\Z)"
    matches = re.findall(pattern, text, flags=re.DOTALL)
    qna_dict = {}
    for q, a in matches:
        q_clean = q.strip().lower()  # store in lowercase
        a_clean = a.strip()
        if q_clean:
            qna_dict[q_clean] = a_clean
    return qna_dict

# -------- Streamlit App --------
st.title("📚 Offline Case-Insensitive Q&A Chatbot")
st.write("Upload Q&A files (TXT, DOCX, PDF) with format: Q: ... A: ...")

# Initialize session state for chat
if "qna_dict" not in st.session_state:
    st.session_state.qna_dict = {}
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

# --- File uploader ---
uploaded_file = st.file_uploader("Upload a file", type=["txt","pdf","docx"], key="file_uploader")

if uploaded_file is not None:
    text = ""
    if uploaded_file.type == "application/pdf":
        text = extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        text = extract_text_from_docx(uploaded_file)
    elif uploaded_file.type == "text/plain":
        text = extract_text_from_txt(uploaded_file)
    else:
        st.error("Unsupported file type!")

    if text.strip():
        qna_pairs = parse_qna(text)
        if qna_pairs:
            st.session_state.uploaded_files.append(uploaded_file.name)
            st.session_state.qna_dict.update(qna_pairs)
            st.success(f"Loaded {len(qna_pairs)} Q&A pairs from {uploaded_file.name}")
        else:
            st.warning(f"No Q&A pairs found in {uploaded_file.name}. Ensure format Q: ... A: ...")

# --- Chat input ---
if st.session_state.qna_dict:
    user_question = st.text_input("Ask a question:", key="user_input")

    if st.button("Send") and user_question:
        # Convert user input to lowercase for case-insensitive match
        answer = st.session_state.qna_dict.get(user_question.strip().lower(), "Sorry, I could not find an answer.")
        # Save chat history
        st.session_state.chat_history.append(("You", user_question))
        st.session_state.chat_history.append(("Bot", answer))

# --- Display chat history ---
if st.session_state.chat_history:
    st.write("### Chat")
    for speaker, text_msg in st.session_state.chat_history:
        if speaker == "You":
            st.markdown(f"**You:** {text_msg}")
        else:
            st.markdown(f"**Bot:** {text_msg}")
