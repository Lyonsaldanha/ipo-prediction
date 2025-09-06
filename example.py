import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://api.bseindia.com/BseIndiaAPI/api/GetReportNewFor_Result/w?scripcode=500875"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Referer": "https://www.bseindia.com/",
}

resp = requests.get(url, headers=headers)
# print(resp.status_code)
# print(type(resp.json))   # This API should return JSON
qlty = resp.json()["QtlyinCr"]
print(qlty)

soup = BeautifulSoup("<table>" + qlty + "</table>")

table = soup.find("table")


for row in table.find_all("tr"):
    # Get all cells (td or th)
    cells = row.find_all(["td", "th"])
    data = [cell.get_text(strip=True) for cell in cells]
    print(data)
