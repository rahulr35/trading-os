"""
Quick check to see if Ollama is running and list available models.
"""

import requests


def check_ollama():
    print("Checking Ollama status...")
    print()

    try:
        # Check if Ollama is running
        response = requests.get("http://localhost:11434/api/tags", timeout=5)

        if response.status_code == 200:
            print("✓ Ollama is running")
            print()

            data = response.json()
            models = data.get("models", [])

            if models:
                print(f"Available models ({len(models)}):")
                for model in models:
                    name = model.get("name", "unknown")
                    size = model.get("size", 0) / (1024 ** 3)  # Convert to GB
                    print(f"  - {name} ({size:.2f} GB)")
            else:
                print("No models found. You may need to pull a model first:")
                print("  ollama pull llama3.2:1b")
                print("  ollama pull llama3.2:3b")
        else:
            print(f"✗ Ollama returned status code {response.status_code}")

    except requests.exceptions.ConnectionError:
        print("✗ Ollama is not running or not accessible at localhost:11434")
        print()
        print("To start Ollama:")
        print("  1. Make sure Ollama is installed")
        print("  2. Run: ollama serve")
        print("  3. Or start the Ollama app")
    except Exception as e:
        print(f"✗ Error checking Ollama: {e}")


if __name__ == "__main__":
    check_ollama()
