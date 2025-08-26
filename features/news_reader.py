import requests
import os
from dotenv import load_dotenv

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")


def get_latest_news(country="in", category=None, count=5, keyword=None):
    try:
        if keyword:
            # Use 'everything' endpoint for keyword-based search
            url = "https://newsapi.org/v2/everything"
            params = {
                "apiKey": NEWS_API_KEY,
                "q": keyword,
                "language": "en",
                "sortBy": "publishedAt",
                "pageSize": count
            }
            # print(f"DEBUG: Keyword-based request → {params}")
        else:
            # Use 'top-headlines' for country/category-based search
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                "apiKey": NEWS_API_KEY,
                "pageSize": count,
            }
            if country:
                params["country"] = country
            if category:
                params["category"] = category
            # print(f"DEBUG: Country/Category-based request → {params}")

        response = requests.get(url, params=params)
        data = response.json()
        # print(f"DEBUG: Raw response → {data}")

        if data["status"] != "ok" or not data.get("articles"):
            if keyword:
                return f"Sorry, I couldn't find news about {keyword}."
            if country:
                # print(f"DEBUG: No news found for {country}, trying keyword fallback...")
                return get_latest_news_fallback(count)
            return "Sorry, I couldn't find any news at the moment."

        headlines = data["articles"][:count]
        news_list = [f"{i + 1}. {article['title']}" for i, article in enumerate(headlines)]
        return "Here are the latest news headlines:\n" + "\n".join(news_list)

    except Exception as e:
        return f"Failed to fetch news. Error: {e}"


def get_latest_news_fallback(count=5):
    try:
        url = "https://newsapi.org/v2/everything"
        params = {
            "apiKey": NEWS_API_KEY,
            "q": "latest",
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": count
        }

        # print("DEBUG: Fallback Request →", params)
        response = requests.get(url, params=params)
        data = response.json()
        # print("DEBUG: Fallback Response →", data)

        if data["status"] != "ok" or not data.get("articles"):
            return "Sorry, I couldn't find any global news either."

        headlines = data["articles"][:count]
        news_list = [f"{i + 1}. {article['title']}" for i, article in enumerate(headlines)]
        return "Here are the latest global news headlines:\n" + "\n".join(news_list)

    except Exception as e:
        return f"Fallback news fetch failed. Error: {e}"
