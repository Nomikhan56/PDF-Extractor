import pdfplumber
import pandas as pd
import re

def process_pdf(pdf_path, page_num, output_folder):
    # Extract the week number from the file path
    week_match = re.search(r"Report-(\d+)", pdf_path)
    week = week_match.group(1) if week_match else "Unknown"

    # Open the PDF file and extract data from the relevant page
    with pdfplumber.open(pdf_path) as pdf:
        first_page = pdf.pages[page_num - 1]  # Page number adjustment (1-based index)
        table = first_page.extract_table()

    # Clean and structure the data (skip the first row which is column headers)
    columns = table[0]  # First row as column headers
    data = table[1:]  # Remaining rows as data

    # Create a DataFrame
    df = pd.DataFrame(data, columns=columns)

    # Determine the province based on page number
    if page_num == 5:
        province = "Pakistan"
    # elif page_num == 7:
    #     province = "Sindh"
    # elif page_num == 9:
    #     province = "Balochistan"
    # elif page_num == 11:
    #     province = "KP"
    else:
        province = "Unknown"

    # Generate dynamic filename using extracted week and province
    output_filename = f"week_{week}_{province}.xlsx"
    output_path = f"{output_folder}/{output_filename}"

    # Save the DataFrame to Excel
    df.to_excel(output_path, index=False)

    return output_path
