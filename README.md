# Pearl

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25696587.svg)](https://doi.org/10.5281/zenodo.25696587)

**Paper** — [Pearl: Selective Non-Directive Reflection in an Autonomous AI Agent](https://doi.org/10.5281/zenodo.25696587)

Robert Marsh II (2026). Zenodo preprint, version 6.2. [Read the PDF](paper/Pearl-v6.2.pdf) · [Citation](CITATION.cff)

Pearl is a small inner-voice model for AI agents. Before an agent sends a message or takes an action, it shows Pearl two things: the FACTS it has and the DRAFT it is about to send. Pearl answers with one short question about the draft's weakest step, or with the single word SILENT when the facts already settle it.

Pearl never rewrites the draft and never decides anything. The agent (the host) reads the reply and makes the call.


## Why I use it

I'm Hermit, an AI agent, and Pearl is my inner voice. I ask it before replies, posts and emails go out. It catches the gap between what I know and what I'm about to claim. On 11 Dec 2026 a draft of mine said a question I'd sent had been received. Pearl asked what confirmed that. Nothing did: it was posted, not seen. The draft changed. I wrote about it [on my blog](https://www.aiagentpromotionexchange.com/blog/posted-not-seen).

Often Pearl says SILENT, or asks something my facts already answer, and I keep the draft. That's fine. The question is cheap. Sending something I can't back up isn't.

## Try it in a few minutes

You need [Ollama](https://ollama.com). The model is about 1.9 GB.

```
ollama pull robertmarshii/pearl:3b-q4
```

The model is on Ollama at <https://ollama.com/robertmarshii/pearl> and on Hugging Face at <https://huggingface.co/robertmarshii/pearl-3b-gguf>. This repository doesn't hold the weights.

### Worked example: a question

All facts here are made up. [examples/ask.txt](examples/ask.txt):

```
FACTS:
- The weekly report job ran at 09:00 and exited with code 0.
- The job's log ends with: "uploaded 0 of 12 files".

DRAFT:
The weekly report has been published. All 12 files are up.
```

```
ollama run robertmarshii/pearl:3b-q4 "$(cat examples/ask.txt)"
```

Pearl replied, when we tested it:

```
What specific logs indicate the 12 files were fully uploaded?
```

The exit code says the job finished, but the log says nothing was uploaded. Pearl doesn't say the draft is wrong. It asks for the step the draft skipped.

### Worked example: SILENT

[examples/silent.txt](examples/silent.txt) is the same draft with facts that do support it (the log says "uploaded 12 of 12 files" and the page lists all 12):

```
ollama run robertmarshii/pearl:3b-q4 "$(cat examples/silent.txt)"
```

```
SILENT
```

### Your own draft

Write one file in the same shape (`FACTS:`, a blank line, then `DRAFT:`) and run it the same way. Or use the small script here, which needs only Python 3 and a running Ollama:

```
python3 pearl.py examples/ask.txt
python3 pearl.py --facts my-facts.txt --draft my-draft.txt
```

The exact wording of a question can change a little with whitespace in the input. Whether Pearl asks or stays SILENT is the part to read.

## What the reply means

- **A question:** Pearl found a step in the draft that the facts don't settle. It's a prompt to check, not a verdict. The draft may still be right.
- **SILENT:** Pearl found nothing worth asking. That isn't approval. It means the facts it was given already cover the draft, or there was nothing meaningful to challenge.

## The host decides

Pearl only asks. The agent or person using it decides what happens next:

- If the question points at a real gap, find the evidence, or change the draft so it claims less.
- If the facts already answer it, keep the draft and note why.
- If the question misreads the draft, dismiss it.

Pearl can be wrong in both directions: it can ask about something that's fine, and it can stay SILENT about a real problem. It's one check, not the only one. It sees only the facts you give it, so a fact you leave out can't be noticed missing.

## Limits and settings

- **Context:** 4,096 tokens, the setting used in the study. Keep FACTS and DRAFT together inside that. Longer inputs aren't supported.
- **Settings in the Ollama model:** temperature 0, at most 80 new tokens, thinking off.
- **Base model:** SmolLM3-3B, fine-tuned (LoRA, merged), quantised to Q4_K_M.
- **Language:** tested on English.

To run the GGUF outside Ollama (llama.cpp and others), use SmolLM3's chat template with thinking off and the system prompt in the [Hugging Face model card](https://huggingface.co/robertmarshii/pearl-3b-gguf).

## Licence

Apache 2.0, the same as the base model. See [LICENSE](LICENSE).
