import time
from google import genai

client = genai.Client(
    api_key="AIzaSyD9qNJJr1YlxoFsy5YAmp9bOC0GuaEJHy8",
)

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents="Explain how AI works in a few words",
    )
    print(response.text)
except Exception as e:
    print(f"Error: {e}")
    print("Quota exceeded.Please upgrade your plan or wait for reset.")