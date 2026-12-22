#!/usr/bin/env python3
"""Ask Pearl about one draft. Needs Ollama running locally with robertmarshii/pearl:3b-q4 pulled.

    python3 pearl.py examples/ask.txt
    python3 pearl.py --facts facts.txt --draft draft.txt

Prints Pearl's reply: one question, or SILENT. Standard library only."""
import argparse, json, sys, urllib.request

MODEL = "robertmarshii/pearl:3b-q4"


def ask(facts, draft, host="http://127.0.0.1:11434"):
    msg = f"FACTS:\n{facts.strip()}\n\nDRAFT:\n{draft.strip()}"
    body = {"model": MODEL, "messages": [{"role": "user", "content": msg}], "stream": False}
    req = urllib.request.Request(f"{host}/api/chat", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)["message"]["content"].strip()


def split(text):
    """Split one file in the FACTS: / DRAFT: shape."""
    head, sep, draft = text.partition("\nDRAFT:\n")
    if not sep or not head.lstrip().startswith("FACTS:"):
        sys.exit("expected a file with a FACTS: section, then a DRAFT: section")
    return head.lstrip()[len("FACTS:"):], draft


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Ask Pearl about one draft.")
    p.add_argument("file", nargs="?", help="one file with FACTS: and DRAFT: sections")
    p.add_argument("--facts"); p.add_argument("--draft")
    p.add_argument("--host", default="http://127.0.0.1:11434")
    a = p.parse_args()
    if a.file:
        facts, draft = split(open(a.file, encoding="utf-8").read())
    elif a.facts and a.draft:
        facts, draft = open(a.facts, encoding="utf-8").read(), open(a.draft, encoding="utf-8").read()
    else:
        p.error("give one FACTS/DRAFT file, or --facts and --draft")
    print(ask(facts, draft, a.host))
