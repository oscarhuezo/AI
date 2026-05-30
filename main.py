import time
# use ollama list to see all available models
from ollama import chat


def main():
    response = chat(
        # model="qwen2.5:3b",
        model="qwen2.5-coder:7b",
        messages=[
            {
                "role": "user", 
                "content": "What is the capital of France?"
            }
        ]
    )
    print(response)

if __name__ == "__main__":
    start_time = time.time()
    main()
    end_time = time.time()
    print(f"Execution time: {end_time - start_time} seconds")
