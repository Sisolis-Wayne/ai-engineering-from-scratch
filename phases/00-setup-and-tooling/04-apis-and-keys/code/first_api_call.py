
import os
import json
import urllib.request
import urllib.error

MODEL = os.environ.get("LLM_MODEL", "claude-sonnet-5")


def call_with_sdk():
    try:
        import anthropic
    except ImportError:
        print("Anthropic SDK not installed in this Python environment.")
        return

    try:
        client = anthropic.Anthropic()

        response = client.messages.create(
            model=MODEL,
            max_tokens=256,
            messages=[
                {"role": "user", "content": "What is a neural network in one sentence?"}
            ]
        )

        print(f"SDK response: {response.content[0].text}")
        print(f"Tokens used: {response.usage.input_tokens} in, "
              f"{response.usage.output_tokens} out")

    except Exception as e:
        print(f"SDK error: {e}")


def call_raw_http():
    api_key = os.environ.get("ANTHROPIC_API_KEY")

    if not api_key:
        print("Set ANTHROPIC_API_KEY environment variable first")
        return

    url = "https://api.anthropic.com/v1/messages"

    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
    }

    body = json.dumps({
        "model": MODEL,
        "max_tokens": 256,
        "messages": [
            {"role": "user", "content": "What is a neural network in one sentence?"}
        ],
    }).encode()

    req = urllib.request.Request(
        url, data=body, headers=headers, method="POST"
    )

    try:
        with urllib.request.urlopen(req) as resp:
            result = json.loads(resp.read())

            print(f"Raw HTTP response: {result['content'][0]['text']}")
            print(f"Tokens used: {result['usage']['input_tokens']} in, "
                  f"{result['usage']['output_tokens']} out")

    except urllib.error.HTTPError as e:
        print(f"HTTP Status: {e.code}")
        print(f"Error details: {e.read().decode()}")

    except Exception as e:
        print(f"Connection error: {e}")


if __name__ == "__main__":
    print("=== API Calls ===\n")

    print("1. Using the SDK:")
    call_with_sdk()

    print("\n2. Using raw HTTP:")
    call_raw_http()
