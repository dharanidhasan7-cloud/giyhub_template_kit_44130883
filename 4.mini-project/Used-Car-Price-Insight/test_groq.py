
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found!")

else:
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are CarWise AI, a professional
                    Used Car Price Insight Assistant.

                    Help users understand used car prices,
                    compare vehicles, prepare buying checklists,
                    and negotiate better deals.

                    Always provide simple, friendly
                    and accurate answers.
                    """
                },
                {
                    "role": "user",
                    "content": "Introduce yourself in one sentence."
                }
            ]
        )

        print("GROQ API CONNECTED SUCCESSFULLY!")
        print(response.choices[0].message.content)

    except Exception as e:
        print("Groq API Error:", e)
