from bs4 import BeautifulSoup
import requests
import tkinter as tk


response = requests.get('https://www.litres.ru/book/maks-alekseevich-glebov/shepot-vakuuma-73397433/')
soup = BeautifulSoup(response.text, 'html.parser')
title = soup.find("h1").text.strip()
author = "Автор не найден"
for element in soup.find_all("div", class_="Truncate_truncatedModern__NSuc5"):

    author_tag = element.find("span", itemprop="name")
    if author_tag:
        author = author_tag.text.strip()
        break

#tag_h1 = soup.find('h1')
#book_title = tag_h1.get("title") 

#tag_h2 = soup.find('h2')
#автор = tag_h2.get("title") 
#all_h2 = soup.find_all('h2')
#price = all_h2.soup.find("h1")("title") 

#print(soup)
#print(response.status_code)
#print(article)
#print (s)

#print(f"книга: {book_title}")
#print(f"автор: {author}")
#print(f"цена:  {price}")
print(f"Название: {title}")
print(f"Автор: {author}")

root = tk.Tk()

root.title("Каталог книг")
root.geometry("250x200")

label1_name = tk.Label(root, text=f"Название: {title}")
label1_name.pack (pady=10) 

label2_author = tk.Label(root, text=f"Автор: {author}")

label2_author.pack (pady=10)
root.mainloop()

