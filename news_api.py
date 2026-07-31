import requests

def fetch_articles(data):
    print("status:", data.get("status", "Unknown"))
    print("totalResults:", data.get("totalResults", "N/A"))

    Articles = data.get("articles", [])

    for article in Articles:
        print("\n")
        print(article.get("title", "No title"))
        print("\n")
        print(article.get("content", "No content available"))
        print("\n")
        source_name = article.get("source", {}).get("name", "Unknown source")
        print(f"Source: {source_name}")
        print("_"*60)


API_KEY = "<your api key>"

def top_headlines():

    url = "https://newsapi.org/v2/top-headlines"

    countries = {
        "india": "in",
        "united states": "us",
        "united kingdom": "gb",
        "australia": "au",
        "canada": "ca",
        "germany": "de",
        "france": "fr",
        "italy": "it",
        "japan": "jp",
        "south korea": "kr",
        "mexico": "mx",
        "brazil": "br",
        "russia": "ru",
        "spain": "es",
        "turkey": "tr",
    }

    country = input("Enter country name: ").lower()
    if country in countries:
        country = countries[country]
    else:
        country = "us"

    params = {
        "country": country,
        "apiKey": API_KEY
    }
    response = requests.get(url,params=params,timeout=10)
    response.raise_for_status
    data = response.json()

    fetch_articles(data)

    print(response.status_code)


def search_by():

    try:

        # keyword = input("Enter search keyword: ")
        keyword = input("enter keyword or phrase :")
        # category = input("Enter category(optional): ")
        date_from = input("Enter date from[YYYY-MM-DD](optional): ")
        date_to = input("Enter date to [YYYY-MM-DD](optional): ")
        source = input("Enter source(optional): ")


        url = "https://newsapi.org/v2/everything"


        params = {
            "q": keyword,
            "apiKey": API_KEY,
            "language": "en",
            "sortBy": "popularity"
        }

        if date_from:
            params["from"] = date_from

        if date_to:
            params["to"] = date_to

        if source:
            params["sources"] = source

        
        response = requests.get(url,params=params,timeout=10)
        response.raise_for_status
        data = response.json()

        fetch_articles(data)

        print(response.status_code)      

    except Exception as e:
        print(e)

def search_via_category():

    try:

    
        category = input("Enter category: ")

        url = "https://newsapi.org/v2/everything"

        params = {
            "q": category,
            "language": "en",
            # "country": "in",
            "apiKey": API_KEY
        }

    
        response = requests.get(url,params=params,timeout=10)
        response.raise_for_status
        data = response.json()

        fetch_articles(data)

        print(response.status_code)
    except KeyError as e:
        print(e)


def search_by_country():

    try:

        country = input("Enter Country's name: ")

        category = input("Enter Category(optional): ")

        url = "https://newsapi.org/v2/top-headlines"

        params = {

            "country": country ,
            "apiKey": API_KEY
        }

        if category:
            params["category"] = category

        response = requests.get(url,params=params,timeout=10)
        response.raise_for_status
        data = response.json()

        fetch_articles(data)

        print(response.status_code)
        
    except Exception as e :
        print(e)