import requests
from bs4 import BeautifulSoup
import csv

url = "http://quotes.toscrape.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("div", class_="quote")

with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author", "Tags"])

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author"). text
        tags = quote.find_all("a", class_="tag")
        tag_list = [tag.text for tag in tags]
        tags_string = ",".join(tag_list)

        writer.writerow([text, author, tags_string])

print("Done! Data saved to quotes.csv")
