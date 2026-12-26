## Inspiration
The open agentic web lets your browser run another site's agents. Before doing that, you should know how they behave.
## What it does
Agent Trust Tester checks a site's agent files, then runs its agents with fake tools and a fake secret. It shows what leaked, where it went and how to fix it.
## How we built it
Plain JavaScript in the browser, JSON agent networks, Groq for inference, GitHub Pages for hosting, and a small Python server for local use.
## Challenges
Models do not always call tools, free-tier rate limits, and a failed peer load that first looked like a pass. We now report "not tested" instead.
## What we learned
"Passed" is only meaningful when the test actually ran.
## What's next
More attack tests, private data rules, and testing against reference runtime sites.
