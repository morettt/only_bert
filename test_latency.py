import requests
import time

URL = "http://127.0.0.1:6007/classify"

texts = [
    "我今天心情很好，想去外面玩。",
    "这件事让我感到非常愤怒和失望。",
    "只是一段普通的测试文本。",
]

for text in texts:
    payload = {"text": text}
    start = time.perf_counter()
    response = requests.post(URL, json=payload)
    elapsed = (time.perf_counter() - start) * 1000

    print(f"输入: {text}")
    print(f"结果: {response.json()}")
    print(f"延迟: {elapsed:.1f} ms")
    print("-" * 50)
