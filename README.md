# AI Workflow Automation System

## Overview
This project demonstrates an AI-driven workflow automation system that extracts structured information from unorganized text inputs.  
It uses a Large Language Model (LLM) (GPT-4) to parse data and generate reliable JSON outputs, supporting both single and batch inputs.  
The project includes automatic output validation and CSV/JSON export, simulating a real-world data processing pipeline.

---

## Features
- Extract name, age, and location from raw text inputs
- Supports **single input** or **batch input**
- Automatic validation of LLM output against a JSON schema
- Batch export of results to **JSON** and **CSV**
- Handles errors for invalid inputs gracefully
- Demonstrates LLM integration, workflow automation, and practical data pipelines

---

## Tech Stack
- Python
- OpenAI API (GPT-4)
- JSON handling
- CSV export
- JSON Schema validation

---

## Installation

1. Clone the repository:
```bash
git clone https://github.com/RedwanKhalifa/ai-workflow-automation.git
cd ai-workflow-automation
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set your OpenAI API key:
```bash
export OPENAI_API_KEY="YOUR_KEY_HERE"
```

## Usage
1. Single Input

Run main.py to process a single input:

```bash
python main.py
```

Example output:

```JSON
{
  "name": "John",
  "age": 25,
  "location": "Toronto"
}
```
2. Batch Input with Validation and CSV Export

Run batch_processor.py to process multiple inputs:

```bash
python batch_processor.py
```

Sample input in batch_processor.py:

```bash
sample_batch = [
    "John, 25, Toronto",
    "Alice, 30, Vancouver",
    "Bob, 22, Montreal",
    "Invalid input example"
]
```

Output files:

output.json

```JSON
[
  {
    "input": "John, 25, Toronto",
    "output": {"name": "John", "age": 25, "location": "Toronto"},
    "valid": true
  },
  {
    "input": "Invalid input example",
    "output": {"error": "Failed to parse JSON"},
    "valid": false
  }
]
```

output.csv
| input | name | age | location | valid |
|------------------------|-------|-----|----------|-------|
| John, 25, Toronto | John | 25 | Toronto | True |
| Invalid input example | | | | False |