from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def generate_projects(role):

    prompt = f"""
    Target Role: {role}

    Suggest:

    1. Beginner Projects
    2. Intermediate Projects
    3. Advanced Projects
    - Each project:
  Name
  Short Description ( 2 line)   
  Skills Used
- no explanations.

    
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content