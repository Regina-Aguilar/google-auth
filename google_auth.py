import gspread
from google.oauth2.service_account import Credentials

# This list tells Google what your program is allowed to access
SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# This loads your service account JSON file
CREDS = Credentials.from_service_account_file("keys.json", scopes=SCOPE)

# This connects Python to Google Sheets
client = gspread.authorize(CREDS)

# This opens the spreadsheet named BUS472
sheet = client.open("BUS472")

# This selects the first worksheet tab
worksheet = sheet.sheet1

# This runs only when you run this file directly
if __name__ == "__main__":
    print("Connected to Google Sheets successfully")
    print("Spreadsheet title:", sheet.title)
    print("Worksheet title:", worksheet.title)