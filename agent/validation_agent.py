from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def validate_roadmap(roadmap):

    prompt = f"""
You are a Roadmap Validation Agent.

Review the following learning roadmap.

Check for:

1. Correct skill order
2. Missing prerequisite skills
3. Unrealistic learning timeline
4. Duplicate topics
5. Missing important skills
6. Whether the roadmap is suitable for the target role

Return your answer in the following format.

Status:
ROADMAP_OK

OR

Status:
ROADMAP_NEEDS_IMPROVEMENT

Feedback:
- Give short bullet points explaining what needs to be improved.
- If the roadmap is correct, write:
  "The roadmap is well structured."

Roadmap:

{roadmap}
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