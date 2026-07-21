# quick_test.py
# from agent.skill_agent import discover_skills

# skills = discover_skills("Data Scientist")
# print(skills)




# test_tavily.py

from tavily import TavilyClient

client = TavilyClient(
    api_key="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"
)

result = client.search(
    query="Data Analyst skills",
    max_results=2
)

print(result)