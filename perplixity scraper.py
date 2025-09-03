import fitz  # PyMuPDF
import openai
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load your OpenAI API key from .env
load_dotenv()
# openai.api_key = os.getenv("sk-svcacct-M7mp636yPXgh07RTmX76DVRQlbqS49WywelmQ3ESusFMo1X8KKueVwyZRN0gRDenbT3BlbkFJeAroIQ8oSNw9bZiOjk29hv3zawYr2CQA7kFFyf5wD2NFqpb9sQWZoVDadkYALwPAA")
client = OpenAI(api_key="sk-mnopqrstuvwxabcdmnopqrstuvwxabcdmnopqrst")


# === 1. Extract text from a pitch deck PDF ===
def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    return full_text

# === 2. Prompt to generate IC Note ===
def generate_ic_note(pitch_text, company_name, website):
    prompt = f"""
You are a professional VC analyst. Write a detailed IC Note (50-page level) for a startup based on this pitch deck:

Company: {company_name}
Website: {website}

Pitch Summary:
\"\"\"
{pitch_text[:5000]}
\"\"\"

Format it as a structured investment memo: executive summary, problem/solution, product, TAM/SAM/SOM, team, traction, risks, financials, exit options, conclusion.
"""
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=4096
    )
    return response.choices[0].message.content

# === 3. Run it ===
if __name__ == "__main__":
    pdf_path = "/Users/abhijayjain/Desktop/Seafund/perplixity scraper/TM2Space Intro 2024_PreSeed Round Summary June 2024.pdf"
    pitch_text = extract_text_from_pdf(pdf_path)
    memo = generate_ic_note(pitch_text, company_name="TM2Space", website="https://tm2.space")

    with open("TM2Space_IC_Note.txt", "w", encoding="utf-8") as f:
        f.write(memo)

    print("✅ IC Note generated and saved to TM2Space_IC_Note.txt")
