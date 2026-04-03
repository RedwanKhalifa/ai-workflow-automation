# main.py
from openai import OpenAI
import json
import os

# Initialize client (replace YOUR_API_KEY with your OpenAI key or use env variable)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_info(text: str) -> dict:
    """
    Extract structured info (name, age, location) from text using LLM
    Returns a dictionary
    """
    prompt = f"Extract name, age, and location from the text:\n'{text}'\nReturn as JSON."
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        result_text = response.choices[0].message.content.strip()
        return json.loads(result_text)
    except json.JSONDecodeError:
        return {"error": "Failed to parse JSON", "raw_output": result_text}

if __name__ == "__main__":
    sample_input = "John, 25, Toronto"
    structured_output = extract_info(sample_input)
    print(json.dumps(structured_output, indent=2))