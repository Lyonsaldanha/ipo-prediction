import requests
from bs4 import BeautifulSoup

url = "`https://api.bseindia.com/BseIndiaAPI/api/GetReportNewFor_Result/w?scripcode=500875"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Referer": "https://www.bseindia.com/",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive"
}


response = requests.get(url=url,headers=headers)


response.status_code


soup = BeautifulSoup(response.text, 'html.parser')

print(soup.prettify())


div = soup.find_all("div", id="qtly")

# Inside that div, find the table
table = div.find_all("table")


# Extract rows
for row in table.find_all("tr"):
    # Get all cells (td or th)
    cells = row.find_all(["td", "th"])
    data = [cell.get_text(strip=True) for cell in cells]
    print(data)

