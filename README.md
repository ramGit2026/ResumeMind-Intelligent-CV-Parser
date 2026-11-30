# Resume Parser System

A Python and Streamlit application that extracts candidate details from text-based PDF, DOCX and TXT resumes.

## Features
- Upload one or multiple resumes
- Extract email, phone number and LinkedIn profile
- Detect likely candidate name
- Identify skills using a configurable keyword dictionary
- Collect education- and experience-related lines
- Display results in a table
- Download extracted information as CSV

## Technology
- Python
- Streamlit
- Pandas
- pdfplumber
- python-docx
- Regular expressions and keyword-based text processing

## Project structure
```text
Resume_Parser_System/
├── app.py
├── parser.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Run locally (Windows / VS Code)

1. Install Python 3.11 or later.
2. Open this folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

6. Install packages:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Start the app:

   ```powershell
   streamlit run app.py
   ```

8. Streamlit opens the application in your browser, usually at `http://localhost:8501`.

## Important limitations
- Scanned/image-only PDFs are not OCR-processed.
- Name, education and experience extraction use heuristics and may need manual review.
- Skills are matched against the dictionary in `parser.py`; add more skills there if required.
- This is a portfolio implementation based on the project description in the internship report. It is not claimed to be the original source code used during the internship.
- Do not upload real candidates' personal resumes to a public repository. Use sample or synthetic resumes only.

## Future improvements
- Add OCR for scanned documents.
- Use spaCy Named Entity Recognition for richer entity extraction.
- Improve education and employment section parsing.
- Add a database and recruiter search interface.
- Add automated tests and deployment.
