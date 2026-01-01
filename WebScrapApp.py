import bs4
import requests
import lxml


result= requests.get("https://thehackernews.com")


soup= bs4.BeautifulSoup(result.text, 'lxml')

#looping over all the links with the a tag and adding them to the article lniks
article_links =[]
for link in soup.find_all('a',href=True):
    href=link['href']
    article_links.append(href)


print (article_links[32:47])


# for link in article_links:
#     print(link)

# print(soup.select('.story-link')[0])



