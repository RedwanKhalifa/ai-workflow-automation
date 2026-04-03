# batch_processor.py
from main import extract_info
import json

def process_batch(inputs: list, output_file="output.json"):
    """
    Processes multiple inputs through the LLM extractor
    Saves results to a JSON file
    """
    results = []

    for text in inputs:
        structured = extract_info(text)
        results.append({"input": text, "output": structured})
    
    # Save results
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"Processed {len(inputs)} inputs. Results saved to {output_file}")

if __name__ == "__main__":
    sample_batch = [
        "John, 25, Toronto",
        "Alice, 30, Vancouver",
        "Bob, 22, Montreal"
    ]
    process_batch(sample_batch)