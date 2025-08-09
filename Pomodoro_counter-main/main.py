from bs4 import BeautifulSoup
import requests

url = "https://news.ycombinator.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all headlines (using Chrome Inspector first to find CSS class)
headlines = soup.find_all('span', class_='titleline')
print(headlines[:5])

points = soup.find_all('span', class_='subline')
print(points[:5])
for i, headline in enumerate(headlines[:5], 1):
    for point in points[:5]:
        print(f"{i}. {headline.a.text}\n Link => {headline.a['href']}\nTotal point {point.span.text}")