
import sqlite3
from pydantic import BaseModel
from typing import Literal
class ComplaintResult(BaseModel): 
    category: Literal["Electrical", "Mechanical", "Sensor", "Unknown"] 
    priority: Literal["Low", "Medium", "High"]
import json
import os
from google import genai
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) 
complaint = input("Enter maintenance complaint: ").strip()
if not complaint:
    print("Error: Please enter a maintenance complaint.")
    exit()
prompt=f"""You are a maintenance assistant. Analyze the following complaint. Classify the category as: Electrical, Mechanical, Sensor, or Unknown. Assign priority as: Low, Medium, or High. Complaint: {complaint} """
response = client.models.generate_content(model="gemini-3.5-flash-lite",contents=prompt,config ={"response_mime_type": "application/json"})
result = ComplaintResult.model_validate_json(response.text)
print("\nValidated JSON Output:")
print(result.model_dump_json(indent=4))
connection = sqlite3.connect("maintenance.db")
cursor = connection.cursor()
cursor.execute(
    """
    INSERT INTO complaints (complaint, category, priority)
    VALUES (?, ?, ?)
    """,
    (complaint, result.category, result.priority)
)

connection.commit()
connection.close()
print("Complaint saved successfully")