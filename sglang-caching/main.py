import time
from pipeline.sglang_pipeline import generate_with_cache

def fake_model(prompt):
    time.sleep(2)  # simulate slow LLM
    return f"Response for: {prompt}"

if __name__ == "__main__":
    prompt = "Explain transformers in ML"

    print(generate_with_cache(prompt, fake_model))
    print(generate_with_cache(prompt, fake_model))  # should be instant