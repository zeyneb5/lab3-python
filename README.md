# lab3-python
import requests
from bs4 import BeautifulSoup
import schedule
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Configuration
PRODUCT_URL = "https://www.amazon.com/example-product-url"  # Replace with your Amazon product URL
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
EMAIL_SENDER = "your_email@example.com"  # Your email
EMAIL_PASSWORD = "your_password"  # Your email password (use app password for Gmail)
EMAIL_RECEIVER = "receiver_email@example.com"  # Receiver email
CHECK_INTERVAL_MINUTES = 60  # Check every hour

def get_price():
    headers = {"User-Agent": USER_AGENT}
    response = requests.get(PRODUCT_URL, headers=headers)
    if response.status_code != 200:
        print(f"Failed to fetch page: {response.status_code}")
        return None
    
    soup = BeautifulSoup(response.content, "html.parser")
    price_element = soup.find("span", {"class": "a-offscreen"})  # Common class for price; may need adjustment based on page
    if price_element:
        price = price_element.text.strip()
        return float(price.replace("$", "").replace(",", ""))
    else:
        print("Price element not found")
        return None

def send_email(current_price, previous_price):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER
    msg['Subject'] = "Amazon Price Change Alert"
    
    body = f"The price of the product has changed from ${previous_price} to ${current_price}."
    msg.attach(MIMEText(body, 'plain'))
    
    server = smtplib.SMTP('smtp.gmail.com', 587)  # Adjust for your email provider
    server.starttls()
    server.login(EMAIL_SENDER, EMAIL_PASSWORD)
    text = msg.as_string()
    server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, text)
    server.quit()
    print("Email sent")

def check_price():
    global previous_price
    current_price = get_price()
    if current_price and current_price != previous_price:
        print(f"Price changed from ${previous_price} to ${current_price}")
        send_email(current_price, previous_price)
        previous_price = current_price
    else:
        print("No price change")

# Initialize
previous_price = get_price()
if previous_price:
    print(f"Initial price: ${previous_price}")
else:
    print("Failed to get initial price")
    exit()

# Schedule the check
schedule.every(CHECK_INTERVAL_MINUTES).minutes.do(check_price)

while True:
    schedule.run_pending()
    time.sleep(1)
