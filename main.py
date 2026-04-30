import os
from extract.extractor import process_pdf  # Import the transformation function

# Define the paths for the input PDFs, output folder, and the page number to extract data
input_folder = "input_pdf_2025"  # Folder containing the PDF files
output_folder = "Extracted_excel_2025 province_wise"  # Folder to save the Excel files
filename = "Weekly_Report-48-2025.pdf"  # The specific PDF file you want to process
pdf_path = os.path.join(input_folder, filename)  # Full path to the specific file
page_num = 5  # The page number from which to extract data (you can change this depending on the PDF content)

def run_etl():
    # Check if the file exists
    if os.path.exists(pdf_path):
        # Process the PDF and transform it into an Excel file
        output_file = process_pdf(pdf_path, page_num, output_folder)
        print(f"Processed {pdf_path} and saved to {output_file}")
    else:
        print(f"File {pdf_path} not found. Please check the file name and path.")

# Run the ETL process
if __name__ == "__main__":
    run_etl()
