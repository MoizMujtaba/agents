#!/usr/bin/env python3
"""
Script to extract text from PDF and create summary
"""
import pdfplumber

def extract_text_from_pdf(pdf_path):
    """Extract text content from PDF"""
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

if __name__ == "__main__":
    pdf_path = "/Users/moizm/projects/agents/1_foundations/me/Profile.pdf"
    extracted_text = extract_text_from_pdf(pdf_path)
    print(extracted_text)
