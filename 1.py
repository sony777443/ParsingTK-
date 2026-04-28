from bs4 import BeautifulSoup
import requests

response = requests.get('https://www.litres.ru/book/maks-alekseevich-glebov/shepot-vakuuma-73397433/')
soup = BeautifulSoup(response.text)
article = soup.find_all(class_="itemprop=name")
s = soup.find("h1")
for i in article:
    j = i.find_all("time")
    if j:
        print(j)

print(soup)
print(response.status_code)
print(article)
print (s)
