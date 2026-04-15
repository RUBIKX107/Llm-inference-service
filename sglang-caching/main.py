import time
from pipeline.sglang_pipeline import generate_with_cache

def fake_model(prompt):
    time.sleep(2)  # simulate slow LLM
    return f"Response for: {prompt}"

if __name__ == "__main__":
    prompt = "Explain transformers in ML"

    print(generate_with_cache(prompt, fake_model))
    print(generate_with_cache(prompt, fake_model))  # should be instant


# 🔴 First call (expected: slow, cache miss)
    start = time.time()
    print(generate_with_cache(prompt, fake_model))
    print("Time:", time.time() - start)

    print("\n------------------\n")

    # 🟢 Second call (expected: fast, cache hit)
    start = time.time()
    print(generate_with_cache(prompt, fake_model))
    print("Time:", time.time() - start)