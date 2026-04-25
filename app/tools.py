import requests

def web_search(query):
    try:
        url = "https://duckduckgo.com/html/"
        params = {"q": query}

        response = requests.get(url, params=params, timeout=10)

        return response.text[:3000]

    except Exception as e:
        return f"Search Error: {str(e)}"