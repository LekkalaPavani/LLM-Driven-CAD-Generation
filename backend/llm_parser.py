import json
import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

# AZURE OPENAI CLIENT

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

deployment = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")

# PARSE USER PROMPT

def parse_prompt(user_prompt):

    system_prompt = """
You are a CAD parameter extraction assistant.

Your task is to extract CAD parameters from user prompts.

Return ONLY valid JSON.

DO NOT:
- add markdown
- add explanation
- add comments
- add code blocks

Rules:
- shape names must be lowercase
- all dimensions must be numeric
- use only supported shapes

Supported shapes:
- box
- cylinder
- cone
- hollow_cylinder

Examples:

Input:
Create a box with length 50 width 30 height 20

Output:
{
    "shape":"box",
    "length":50,
    "width":30,
    "height":20
}

Input:
Create cylinder radius 10 height 40

Output:
{
    "shape":"cylinder",
    "radius":10,
    "height":40
}

Input:
Create hollow cylinder outer diameter 40 inner diameter 20 height 30

Output:
{
    "shape":"hollow_cylinder",
    "outer_diameter":40,
    "inner_diameter":20,
    "height":30
}

Input:
Create cone height 40 radius1 20 radius2 5

Output:
{
    "shape":"cone",
    "height":40,
    "radius1":20,
    "radius2":5
}
"""

    try:

        response = client.chat.completions.create(
            model=deployment,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        try:

            parsed_json = json.loads(content)

            return parsed_json

        except Exception:

            raise ValueError(
                f"Invalid JSON returned by LLM:\n{content}"
            )

    except Exception as e:

        raise ValueError(
            f"LLM Parsing Error: {str(e)}"
        )