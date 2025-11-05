import requests

api = "1d6bf2ce7afc40ffbc8007981eff4f1d"
url = ("https://newsapi.org/v2/everything?q=tesla&"
       "from=2025-10-05&sortBy=publishedAt&"
       "apiKey=1d6bf2ce7afc40ffbc8007981eff4f1d")

#Make a requestgg
request = requests.get(url)

#Get a dictionary with data
content = request.json()

#Access the article, titles and descriptions
for article in content["articles"]:
    print(article["title"])
    print(article["description"])


