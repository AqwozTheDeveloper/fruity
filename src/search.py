import webbrowser
from urllib.parse import quote_plus
from settings import Settings

def search(query, event=None):
    query = query.strip()  # search_bar.get() yerine parametre kullanmak daha iyi
    if query.lower() in ["settings", "setting"]:
        Settings()
    else:
        url = f"https://www.google.com/search?q={quote_plus(query)}"
        webbrowser.open(url)
