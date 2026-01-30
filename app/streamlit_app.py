# app/streamlit_app.py
import streamlit as st
from pipeline.pdf_to_text import extract_text
from pipeline.sensitive_mask import mask_sensitive
from pipeline.llm_parser import parse_cv_to_json
from pipeline.db_manager import init_db, store_resume

st.title("AI Resume Screener Pipeline")

uploaded = st.file_uploader("Tải lên PDF CV", type="pdf")
if uploaded:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded.getvalue())
    
    # Step 1
    st.subheader("1. PDF → Text (OCR + layout)")
    text = extract_text("temp.pdf")
    st.text_area("Văn bản trích xuất", text, height=250)
    
    # Step 2
    st.subheader("2. Che thông tin nhạy cảm")
    masked = mask_sensitive(text)
    st.text_area("Văn bản đã che", masked, height=250)
    
    # Step 3
    st.subheader("3. LLM Parsing → JSON")
    if st.button("Parse với LLM"):
        def llm_call(p): 
            # Thay bằng API call thực tế (OpenAI/Grok/...)
            return '{"skills": [...], "experience": [...], "education": [...]}'  # placeholder
        json_data = parse_cv_to_json(masked, llm_call)
        st.json(json_data)
        
        # Step 4
        st.subheader("4. Lưu vào SQLite")
        conn = init_db()
        store_resume(conn, uploaded.name, text, masked, json_data)
        st.success("Đã lưu thành công!")
        
        # Xem dữ liệu
        if st.button("Xem resumes đã lưu"):
            c = conn.cursor()
            c.execute("SELECT filename, timestamp FROM resumes")
            st.write(c.fetchall())