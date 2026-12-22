"""Draft from standard input via a local Ollama server. No automatic pull or fallback."""
import argparse
import http.client
import json
import sys


def generate(model, prompt):
    if not prompt.strip() or len(prompt) > 6000:
        raise ValueError("Provide 1–6000 characters on stdin")
    if "cloud" in model.lower():
        raise ValueError("Use a locally installed model")
    conn = http.client.HTTPConnection("127.0.0.1", 11434, timeout=120)
    try:
        payload = {"model": model, "prompt": prompt, "stream": False, "keep_alive": 0,
                   "options": {"num_ctx": 4096, "num_predict": 512}}
        conn.request("POST", "/api/generate", json.dumps(payload),
                     {"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError(f"Ollama HTTP {response.status}. Check the installed model name")
        data = json.load(response)
        if not isinstance(data, dict) or not isinstance(data.get("response"), str):
            raise ValueError("Unexpected Ollama response")
        return data["response"]
    finally:
        conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model")
    args = parser.parse_args()
    try:
        print(generate(args.model, sys.stdin.read(6001)))
    except (OSError, ValueError, http.client.HTTPException) as exc:
        parser.error(f"Check local Ollama. {exc}")
