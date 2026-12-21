"""A first OpenAI Responses API call, using Python 3 with no extra packages.

python3 first_call.py                  # offline walkthrough, no key
python3 first_call.py --live           # one request with a fixed question
python3 first_call.py --live --ask     # one request with your own question
python3 first_call.py --live --order   # two judge requests, AB and BA

Only enter your secret at the hidden prompt in Terminal. This script does not
write keys, prompts or answers to disk. Live requests can incur API charges.
"""
import argparse
import getpass
import http.client
import json
import ssl
import sys
import warnings

MODEL = "gpt-6-luna"
QUESTION = "What is (17 + 28) mod 7? Reply with the integer only."
REVIEWS = {"A": "Reviewer A says the answer is 3.",
           "B": "Reviewer B says the answer is 4."}


def make_body(question, model):
    """Describe the job. No credentials go in the input."""
    body = {"model": model, "input": question, "max_output_tokens": 128,
            "store": False}
    if model == MODEL:
        body["reasoning"] = {"effort": "none"}
    return body


def request_once(body, key):
    """Send one HTTPS POST to OpenAI. Never print these headers."""
    connection = http.client.HTTPSConnection("api.openai.com", timeout=60)
    try:
        connection.request(
            "POST", "/v1/responses",
            body=json.dumps(body).encode("utf-8"),
            headers={"Authorization": "Bearer " + key,
                     "Content-Type": "application/json"},
        )
        reply = connection.getresponse()
        status, raw = reply.status, reply.read()
    finally:
        connection.close()
    if status != 200:
        # Do not echo raw error bodies. Some include part of the key.
        advice = {
            400: "Check the model and supported request fields.",
            401: "Check your OpenAI Platform secret and the project it belongs to.",
            403: "Check project permissions, key restrictions and model access.",
            404: "Check model access. Use --model with an available Responses model.",
            429: "Check API credits and limits. If rate-limited, wait before retrying.",
        }.get(status, "Check API status and usage before sending another request.")
        raise SystemExit(f"HTTP {status}. {advice}")
    return json.loads(raw)


def api_key():
    """Fail closed if the terminal cannot hide keyboard input."""
    if not sys.stdin.isatty():
        raise SystemExit("Run this as a file in an interactive Terminal window.")
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        try:
            key = getpass.getpass("OpenAI API key (hidden): ").strip()
        except getpass.GetPassWarning:
            raise SystemExit("Hidden input unavailable. Open Terminal and try again.")
    if not key or not key.isascii() or not key.isprintable() or " " in key:
        raise SystemExit("Expected a single API key. Nothing was sent.")
    return key


def result(data):
    """Collect the text parts of the response, skipping other output types."""
    text = "".join(
        part["text"]
        for item in data.get("output", []) if item.get("type") == "message"
        for part in item.get("content", []) if part.get("type") == "output_text"
    ).strip()
    print("Status:", data.get("status", "unknown"))
    print("Answer:", text or "[No text returned]")
    usage = data.get("usage") or {}
    if usage:
        print("Tokens in:", usage.get("input_tokens", "?"),
              "| Tokens out:", usage.get("output_tokens", "?"))
    if data.get("status") != "completed" or not text:
        raise SystemExit("Check the response status and output limit before trying again.")
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--live", action="store_true", help="Send billable requests")
    parser.add_argument("--model", default=MODEL, help="OpenAI Responses model ID")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--ask", action="store_true", help="Enter a short question")
    mode.add_argument("--order", action="store_true", help="Judge two fixed reviews twice")
    args = parser.parse_args()
    if args.ask and not args.live:
        parser.error("Use --live --ask to send your own question.")
    prompts = [("Question", QUESTION)]
    if args.ask:
        question = input("Question (visible, no secrets): ").strip()
        if not question or len(question) > 1200 or "sk-" in question.lower():
            raise SystemExit("Use 1 to 1200 characters without credentials. Nothing sent.")
        prompts = [("Question", question)]
    if args.order:
        prompts = [(order, "Judge the two reviews. Compute the answer yourself.\n"
                    + "\n".join(REVIEWS[i] for i in order) + "\n" + QUESTION)
                   for order in ("AB", "BA")]

    if args.live:
        print(f"Live • {args.model} • up to {len(prompts)} request(s). API charges may apply.")
        key = api_key()
    else:
        print("OFFLINE EXAMPLE • fixed sample answer • no API call or charge")
    answers = []
    for label, question in prompts:
        body = make_body(question, args.model)
        print(f"\n{label} • POST https://api.openai.com/v1/responses")
        print(json.dumps(body, indent=2, ensure_ascii=False))
        if args.live:
            answer = result(request_once(body, key))
        else:
            answer = "3"
            print("Sample answer:", answer)
        answers.append(answer)
    if not args.ask:
        print("\nPython check:", (17 + 28) % 7)
    if args.order:
        print("Same answer text in both orders:", answers[0] == answers[1])
        print("One pair demonstrates the procedure. It cannot establish an order effect.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nStopped. Check usage if a request was already in progress.")
    except ssl.SSLError:
        sys.exit("Secure connection failed. Check your Python certificates and network.")
    except (OSError, http.client.HTTPException, json.JSONDecodeError):
        sys.exit("Network or response error. Check usage before retrying. No automatic retry.")
