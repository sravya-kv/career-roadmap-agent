
from tavily import TavilyClient
from config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)


def search_trending_skills(role):

    query = f"{role} skills required in recent job postings"

    try:

        results = client.search(
            query=query,
            max_results=5
        )

        all_text = ""

        for item in results["results"]:
            all_text += item["content"] + "\n\n"

        return all_text

    except Exception as e:

        print("\n[Search Agent Error]")
        print(e)

        return ""