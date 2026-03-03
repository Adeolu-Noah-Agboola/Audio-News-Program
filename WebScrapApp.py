from bs4 import BeautifulSoup
import requests
import lxml


result= requests.get("https://thehackernews.com")


soup= BeautifulSoup(result.text, 'lxml')

#looping over all the links with the a tag and adding them to the article lniks
article_links =[]
for link in soup.find_all('a',href=True):
    href=link['href']
    article_links.append(href)

three_links= article_links[32:35]

all_articles_text=[]

#storing a single link
# print (single_link)
#creating soup from that article
for single_link in three_links:
    article_result= requests.get (single_link)
    article_soup = BeautifulSoup(article_result.text, 'lxml')

    body = (
        article_soup.select_one("div.articlebody") or
        article_soup.select_one("#articlebody") or
        article_soup.select_one("div[itemprop='articleBody']")
    )

    if not body:
        raise RuntimeError("Couldn't find the article body container (site HTML may have changed).")

    # 2) Only get <p> inside the body
    paragraphs = [p.get_text(" ", strip=True) for p in body.select("p")]
    article_text = "\n\n".join([p for p in paragraphs if p])
    all_articles_text.append(article_text)

for i, text in enumerate(all_articles_text, start=1):
    print(f"\n--- ARTICLE {i} ---\n")
    print(text)



