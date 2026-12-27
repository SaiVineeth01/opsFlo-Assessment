from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
prompt = "Explain what an intelligent maintenance agent does."
response = client.models.generate_content(model = "gemini-3.5-flash-lite", contents=prompt)
print(response.text)
