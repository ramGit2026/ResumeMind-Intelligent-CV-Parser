import streamlit as st
import pandas as pd
from parser import parse_resume

st.set_page_config(page_title="Resume Parser System", page_icon="📄", layout="wide")

st.title("📄 Resume Parser System")
st.write("Upload a PDF, DOCX, or TXT resume to extract candidate information.")

with st.sidebar:
    st.header("About this project")
    st.write("Python-based resume information extraction using text processing and NLP-style rules.")
    st.caption("Supports text-based PDF, DOCX and TXT files. Scanned image-only PDFs need OCR, which is not included.")

uploaded_files = st.file_uploader(
    "Upload resume file(s)",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if uploaded_files:
    all_results = []
    for uploaded_file in uploaded_files:
        with st.spinner(f"Processing {uploaded_file.name}..."):
            try:
                result = parse_resume(uploaded_file.getvalue(), uploaded_file.name)
                all_results.append(result)
                st.success(f"Processed: {uploaded_file.name}")
                left, right = st.columns(2)
                with left:
                    st.subheader("Candidate details")
                    st.write("**Name:**", result["name"] or "Not detected")
                    st.write("**Email:**", result["email"] or "Not detected")
                    st.write("**Phone:**", result["phone"] or "Not detected")
                    st.write("**LinkedIn:**", result["linkedin"] or "Not detected")
                with right:
                    st.subheader("Extracted information")
                    st.write("**Skills:**", ", ".join(result["skills"]) or "Not detected")
                    st.write("**Education:**")
                    for item in result["education"] or ["Not detected"]:
                        st.write(f"- {item}")
                    st.write("**Experience:**")
                    for item in result["experience"] or ["Not detected"]:
                        st.write(f"- {item}")
                with st.expander(f"View extracted text — {uploaded_file.name}"):
                    st.text(result["raw_text"][:12000])
                st.divider()
            except Exception as exc:
                st.error(f"Could not process {uploaded_file.name}: {exc}")

    if all_results:
        export_rows = []
        for item in all_results:
            export_rows.append({
                "File": item["file_name"],
                "Name": item["name"],
                "Email": item["email"],
                "Phone": item["phone"],
                "LinkedIn": item["linkedin"],
                "Skills": ", ".join(item["skills"]),
                "Education": " | ".join(item["education"]),
                "Experience": " | ".join(item["experience"]),
            })
        df = pd.DataFrame(export_rows)
        st.subheader("Extracted candidate table")
        st.dataframe(df, use_container_width=True)
        csv_data = df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "⬇️ Download extracted details as CSV",
            data=csv_data,
            file_name="parsed_resumes.csv",
            mime="text/csv"
        )
else:
    st.info("Upload one or more resumes to begin.")
    st.markdown("**Supported formats:** PDF, DOCX, TXT")
