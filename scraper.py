import requests
from bs4 import BeautifulSoup

def fetch_case_data(case_type, case_number, filing_year):
    # Simulated logic (real scraping would go here)
    # Example for Delhi HC — modify according to court site structure
    url = f"https://delhihighcourt.nic.in/?case_type={case_type}&case_no={case_number}&year={filing_year}"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise Exception("Court website is down or invalid case number.")

    soup = BeautifulSoup(response.text, "html.parser")

    # Dummy extraction – replace with real parsing
    parties = "Petitioner vs Respondent"
    filing_date = "2023-01-01"
    next_hearing = "2023-12-01"
    pdf_link = "https://delhihighcourt.nic.in/orders/sample.pdf"

    return {
        "parties": parties,
        "filing_date": filing_date,
        "next_hearing": next_hearing,
        "pdf_link": pdf_link,
        "raw_html": response.text
    }
