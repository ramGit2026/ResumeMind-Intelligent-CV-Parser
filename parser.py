import io
import re
from pathlib import Path

import pdfplumber
from docx import Document

SKILLS_DICTIONARY = [
    "python", "java", "c++", "c", "sql", "html", "css", "javascript",
    "machine learning", "deep learning", "artificial intelligence",
    "natural language processing", "nlp", "data science", "data analysis",
    "pandas", "numpy", "scikit-learn", "sklearn", "matplotlib", "seaborn",
    "tensorflow", "pytorch", "keras", "streamlit", "flask", "django",
    "git", "github", "excel", "power bi", "tableau", "mongodb",
    "mysql", "postgresql", "aws", "azure", "docker", "generative ai",
    "llm", "large language models", "prompt engineering", "langchain",
    "rag", "transformers", "hugging face", "spacy", "nltk"
]

EDUCATION_KEYWORDS = (
    "b.tech", "bachelor", "master", "degree", "university", "college",
    "education", "b.e", "m.e", "m.tech", "b.sc", "m.sc", "diploma",
    "higher secondary", "12th", "10th", "school"
)

EXPERIENCE_KEYWORDS = (
    "experience", "work history", "employment", "intern", "developer",
    "engineer", "analyst", "manager", "worked", "company"
)


def extract_text(file_bytes: bytes, filename: str) -> str:
    """Extract text from PDF, DOCX or TXT files."""
    extension = Path(filename).suffix.lower()

    if extension == ".pdf":
        pages_text = []
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                pages_text.append(page.extract_text() or "")
        return "\n".join(pages_text)

    if extension == ".docx":
        document = Document(io.BytesIO(file_bytes))
        paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
        for table in document.tables:
            for row in table.rows:
                paragraphs.append(" | ".join(cell.text for cell in row.cells))
        return "\n".join(paragraphs)

    if extension == ".txt":
        return file_bytes.decode("utf-8", errors="ignore")

    raise ValueError("Unsupported file type. Please upload PDF, DOCX or TXT.")


def find_email(text: str):
    match = re.search(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", text)
    return match.group(0) if match else ""


def find_phone(text: str):
    # Deliberately broad international phone-number pattern; validate results manually.
    matches = re.findall(r"(?<!\w)(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3,5}\)?[-.\s]?)\d{5,8}(?!\w)", text)
    for candidate in matches:
        digits = re.sub(r"\D", "", candidate)
        if 10 <= len(digits) <= 13:
            return candidate.strip()
    return ""


def find_linkedin(text: str):
    match = re.search(r"(?:https?://)?(?:www\.)?linkedin\.com/in/[A-Za-z0-9_%\-]+", text, re.I)
    return match.group(0) if match else ""


def find_name(text: str, email: str):
    """Heuristic name detection from the first non-empty lines."""
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines() if line.strip()]
    ignored = ("resume", "curriculum vitae", "profile", "contact", "email", "phone")
    for line in lines[:12]:
        if any(word in line.lower() for word in ignored):
            continue
        if "@" in line or re.search(r"\d", line) or len(line) > 55:
            continue
        words = line.split()
        if 2 <= len(words) <= 4 and all(re.fullmatch(r"[A-Za-z][A-Za-z.'-]*", w) for w in words):
            return line
    if email:
        return email.split("@")[0].replace(".", " ").replace("_", " ").title()
    return ""


def find_skills(text: str):
    lowered = text.lower()
    found = []
    for skill in SKILLS_DICTIONARY:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, lowered):
            # Keep the display form from the dictionary and avoid duplicates.
            if skill not in found:
                found.append(skill)
    return found


def find_relevant_lines(text: str, keywords, max_items=12):
    results = []
    for line in text.splitlines():
        clean = re.sub(r"\s+", " ", line).strip(" •\t-")
        if not clean or len(clean) < 4 or len(clean) > 220:
            continue
        lower = clean.lower()
        if any(keyword in lower for keyword in keywords):
            if clean not in results:
                results.append(clean)
        if len(results) >= max_items:
            break
    return results


def parse_resume(file_bytes: bytes, filename: str):
    raw_text = extract_text(file_bytes, filename)
    if not raw_text.strip():
        raise ValueError(
            "No readable text found. If this is a scanned PDF, convert it to a text-based PDF or add OCR support."
        )

    email = find_email(raw_text)
    return {
        "file_name": filename,
        "name": find_name(raw_text, email),
        "email": email,
        "phone": find_phone(raw_text),
        "linkedin": find_linkedin(raw_text),
        "skills": find_skills(raw_text),
        "education": find_relevant_lines(raw_text, EDUCATION_KEYWORDS),
        "experience": find_relevant_lines(raw_text, EXPERIENCE_KEYWORDS),
        "raw_text": raw_text,
    }
