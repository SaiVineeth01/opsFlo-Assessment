import logging
import os
from google import genai
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ConfigDict

load_dotenv()

logging.basicConfig(
    filename="tool_calls.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


class DowntimeInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    hours: int | float = Field(ge=0)
    cost_per_hour: int | float = Field(ge=0)
class RepairCostInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    parts_cost: int | float = Field(ge=0)
    labor_cost: int | float = Field(ge=0)

class SummaryInput(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    report_text: str = Field(min_length=1)

class ToolOutput(BaseModel):
    tool_name: str
    arguments: dict
    result: str | float

def calculate_downtime(hours, cost_per_hour):
    total_cost = hours * cost_per_hour 
    return total_cost 


def estimate_repair_cost(parts_cost, labor_cost):
    total_cost = parts_cost + labor_cost 
    return total_cost 



def generate_summary(report_text):
    summary = "Maintenance Report: " + report_text 
    return summary 


tools = [
    {
        "function_declarations": [
            {
                "name": "calculate_downtime",
                "description": "Calculate the financial loss caused by equipment downtime.",
                "parameters": {
                    "type": "OBJECT",
                    "properties": {
                        "hours": {"type": "NUMBER"},
                        "cost_per_hour": {"type": "NUMBER"}
                    },
                    "required": ["hours", "cost_per_hour"]
                }
            },
            {
                "name": "estimate_repair_cost",
                "description": "Calculate the total repair cost.",
                "parameters": {
                    "type": "OBJECT",
                    "properties": {
                        "parts_cost": {"type": "NUMBER"},
                        "labor_cost": {"type": "NUMBER"}
                    },
                    "required": ["parts_cost", "labor_cost"]
                }
            },
            {
                "name": "generate_summary",
                "description": "Generate a maintenance report summary.",
                "parameters": {
                    "type": "OBJECT",
                    "properties": {
                        "report_text": {"type": "STRING"}
                    },
                    "required": ["report_text"]
                }
            }
        ]
    }
]

user_request = input("Enter your request: ")
response = client.models.generate_content(
    model = "gemini-3.5-flash-lite",
    contents=user_request,
    config={
        "tools": tools,
        "tool_config": {
            "function_calling_config": {
                "mode": "AUTO"
            }
        }
    }
)

for candidate in response.candidates:
    for part in candidate.content.parts:

        if part.function_call:
            function_call = part.function_call 

            name = function_call.name 
            args = dict(function_call.args)

            print("Selected Tool:", name)
            print("Tool Arguments:", args)

            try:
                if name == "calculate_downtime":
                    validated = DowntimeInput.model_validate(args)
                    result = calculate_downtime(**validated.model_dump())
                
                
                elif name == "estimate_repair_cost":
                    validated = RepairCostInput.model_validate(args)
                    result = estimate_repair_cost(**validated.model_dump())
                
                elif name == "generate_summary":
                    validated = SummaryInput.model_validate(args)
                    result = generate_summary(**validated.model_dump())
                else:
                    print("Error: Unknown tool selected.")
                    continue
            except Exception as e:
                print("Validation Error:", e)
                continue
                
            final_output = ToolOutput(
                tool_name=name,
                arguments=args,
                result=result
            )
            logging.info("Model decision: %s", name)
            logging.info("Tool arguments: %s", args)
            logging.info("Final response: %s", final_output.model_dump_json())

            print("\nFinal Structured Output:")
            print(final_output.model_dump_json(indent=4))
        
        elif part.text:
            print(part.text)