from utils.hashing import hash_prompt
from cache.cache import SimpleCache

cache = SimpleCache(ttl=300)

def generate_with_cache(prompt, model_call):
    key = hash_prompt(prompt)

    # 1. Check cache
    cached = cache.get(key)
    if cached:
        print("⚡ Cache hit")
        return cached

    # 2. Call model
    print("⏳ Cache miss")
    response = model_call(prompt)

    # 3. Store result
    cache.set(key, response)

    return response