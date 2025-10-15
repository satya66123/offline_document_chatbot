Sure! Here’s a **professional README.md content** for your **Offline Case-Insensitive Q&A Chatbot in Streamlit**. You can copy this into a `README.md` file.

---

# Offline Case-Insensitive Q&A Chatbot

An **offline Q&A chatbot** built with **Streamlit** that allows you to upload Q&A files (TXT, DOCX, PDF) and interactively ask questions. The bot matches questions **exactly but case-insensitively** and returns answers from your uploaded files. Fully offline — no GPT or internet required.

---

## Features

* Upload **TXT, DOCX, PDF** files containing Q&A in the format:

  ```
  Q: What is the capital of Canada? A: Ottawa
  Q: Which river flows through the Grand Canyon? A: The Colorado River
  ```
* Exact match for questions (case-insensitive)
* Interactive **chat interface** to ask multiple questions
* Fully offline — works without any internet connection
* Maintains **chat history** within the session

---

## Requirements

* Python 3.9+
* Libraries:

  * streamlit
  * PyPDF2
  * python-docx

Install dependencies using pip:

```bash
pip install streamlit PyPDF2 python-docx
```

---

## Usage

1. **Run the app**:

```bash
streamlit run app.py
```

2. **Upload files** one by one using the file uploader in the app. Supported file types: `.txt`, `.docx`, `.pdf`.

3. **Ask questions** in the input box. Matching is **case-insensitive**, but the question must exactly match the stored question (ignoring case).

4. The bot will display the **answer** below your question. If no match is found, it will return:

```
Sorry, I could not find an answer.
```

5. **Chat history** is maintained so you can ask multiple questions in sequence.

---

## File Format

Ensure your Q&A files follow this format:

```
Q: What is the capital of Canada? A: Ottawa
Q: Which river flows through the Grand Canyon? A: The Colorado River
Q: Who painted the Mona Lisa? A: Leonardo da Vinci
```

* Each Q&A pair starts with `Q:` and `A:`
* One question-answer per line or block
* Case does not matter for questions

---

## Screenshots

*(Optional: You can add screenshots here if desired)*

---

## License

This project is **open-source** and free to use for personal or educational purposes.
Gitub link:https://github.com/satya66123/offline_document_chatbot  (photos here in photos folder)
Author: Satya Srinath

---

## Notes

* The bot does **not approximate answers** — it only responds to exact matches (case-insensitive).
* For best results, ensure Q&A files are cleanly formatted and consistent.

