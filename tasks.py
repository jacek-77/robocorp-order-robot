from robocorp import browser
from robocorp.tasks import task
from RPA.HTTP import HTTP
from RPA.Tables import Tables
from RPA.PDF import PDF
from RPA.Archive import Archive
import os


# Directory configuration
OUTPUT_DIR = "output"
RECEIPTS_DIR = os.path.join(OUTPUT_DIR, "receipts")
CSV_URL = "https://robotsparebinindustries.com/orders.csv"
ORDER_PAGE_URL = "https://robotsparebinindustries.com/#/robot-order"


@task
def order_robots_from_RobotSpareBin():
    """
    Orders robots from RobotSpareBin Industries Inc.
    Saves the order HTML receipt as a PDF file.
    Saves the screenshot of the ordered robot.
    Embeds the screenshot of the robot to the PDF receipt.
    Creates ZIP archive of the receipts and the images.
    """
    browser.configure(slowmo=1000)  # Slow down the browser actions for better visibility
    open_robot_order_website()
    orders = get_orders()

    for order in orders:
        close_annoying_modal()
        fill_the_form(order)
        pdf_path = store_receipt_as_pdf(order["Order number"])
        screenshot_path = screenshot_robot(order["Order number"])
        embed_screenshot_to_pdf(pdf_path, screenshot_path)
        another_order()

    archive_receipts()



def open_robot_order_website():
    """Opens the RobotSpareBin Industries Inc. order page."""
    page = browser.goto(ORDER_PAGE_URL)

def get_orders():
    """
    Downloads the orders CSV file from a remote server and returns it as a structured table.

    This function retrieves a CSV file containing order data from a predefined URL,
    saves it locally with overwrite capability, and parses it into a table format
    with headers for further processing.

    Returns:
        Table: A table object containing the parsed orders data with column headers.
        
    Raises:
        HTTPError: If the download from the CSV URL fails.
        FileNotFoundError: If the CSV file cannot be read after download.
    """
    """Downloads the orders CSV file and returns it into a table."""
    http = HTTP()
    http.download(url=CSV_URL, overwrite=True)
    tables = Tables()
    orders = tables.read_table_from_csv("orders.csv", header=True)
    return orders

def close_annoying_modal():
    """Closes the pop-up window if it appears."""
    page=browser.page() 
    if page.is_visible("text=OK"):
        page.click("text=OK")

def fill_the_form(order):
    """Fills the order form with the robot details."""
    page = browser.page()
    page.select_option("#head", str(order["Head"]))
    page.check(f"#id-body-{order['Body']}")
    page.fill("input[placeholder='Enter the part number for the legs']", str(order["Legs"]))
    page.fill("#address", str(order["Address"]))
    
    while True:
        page.click("#order")
        if page.query_selector("#receipt"):
            break
        print("Server error detected, retrying order submission...")

def screenshot_robot(order_number):
    """Takes a screenshot of the ordered robot."""
    page = browser.page()
    screenshot_path = os.path.join(RECEIPTS_DIR, f"robot_{order_number}.png")
    page.locator("#robot-preview-image").screenshot(path=screenshot_path)
    return screenshot_path

def store_receipt_as_pdf(order_number):
    """Saves the order receipt as a PDF file."""
    page = browser.page()
    receipt_html = page.locator("#receipt").inner_html()
    pdf_path = os.path.join(RECEIPTS_DIR, f"receipt_{order_number}.pdf")
    pdf = PDF()
    pdf.html_to_pdf(receipt_html, pdf_path)
    return pdf_path

def another_order():
    """Checks if there are more orders to process."""
    page = browser.page()
    page.click("#order-another")

def embed_screenshot_to_pdf(pdf_path, screenshot_path):
    """Embeds the robot screenshot into the PDF receipt."""
    pdf = PDF()
    # List approach to append the image to the existing PDF document
    pdf.add_files_to_pdf(files=[pdf_path, screenshot_path], target_document=pdf_path)

def archive_receipts():
    """Creates a ZIP archive containing all generated PDF receipts."""
    lib = Archive()
    lib.archive_folder_with_zip(
        RECEIPTS_DIR, 
        os.path.join(OUTPUT_DIR, "all_receipts.zip")
    )