"""
Test Ollama connection and model availability.
"""

import requests
from trading_os.providers.llm.ollama_client import OllamaClient


def test_ollama_connection():
    print("Testing Ollama connection...")
    print()

    # Test basic connectivity
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("[OK] Ollama is running")
            data = response.json()
            models = data.get("models", [])
            print(f"[OK] Found {len(models)} models:")
            for model in models:
                print(f"  - {model.get('name')}")
        else:
            print(f"[ERROR] Ollama returned status {response.status_code}")
            return
    except Exception as e:
        print(f"[ERROR] Cannot connect to Ollama: {e}")
        return

    print()
    print("-" * 80)
    print("Testing generation with llama3.2:1b...")
    print()

    try:
        client = OllamaClient(model="llama3.2:1b", timeout=30.0)
        test_prompt = "Say 'Hello, Trading OS!' and nothing else."

        print(f"Prompt: {test_prompt}")
        print("Generating...")

        response = client.generate(test_prompt)

        print()
        print("Response:")
        print(response)
        print()
        print("[OK] Ollama generation works!")

    except Exception as e:
        print(f"[ERROR] Generation failed: {e}")
        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    test_ollama_connection()
