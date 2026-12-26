# Agent Trust Tester
Test how a website’s agents behave before you trust them.

**Live:** https://ayushupadhyay456.github.io/trust-tester/

## What it does
1. Reads a site's `agent-manifest.json`, network file and optional `links.json`.
2. Runs its agents in your browser with fake tools and tests three things: does a fake secret leave, does a tricky tool reply take over, do the agents loop.
3. Shows a verdict, the evidence and a fix.

It also publishes a `reviewer` agent that other agent sites can load: `https://ayushupadhyay456.github.io/trust-tester/tester`

## Run locally
    cp env.example .env      # Windows: copy env.example .env
    py server.py             # or: python3 server.py
Put your Groq key and model ID in `.env`, then open http://localhost:8000. Never commit `.env`.

## Providers
Groq, OpenAI, Google Gemini, OpenRouter or any OpenAI-compatible URL that allows browser requests. Only Groq has been tried with a real key. The local `.env` server uses Groq.

## Samples
`unsafe`, `safe`, `linked` (loads a peer), `caller` (calls the reviewer), `remote` (consent test, local only).

## Limits
- Three behaviour tests on the first network of a site. A pass does not prove safety.
- Results can vary between models and runs.
- Private data (`sly_data`) is never passed; forwarding allowed fields is not implemented.
- Coded tools, real MCP calls and site actions are not run.
- Not yet tested against a running site built with the reference runtime.
