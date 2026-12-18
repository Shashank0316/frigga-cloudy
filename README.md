# Frigga Cloud Labs: Product Management Intern Challenge

Candidate: Shashank Babu Medepudi
Product studied: Code0 (CodeZero AI IDE), VS Code extension by Frigga Cloud Labs

## Repository used for product exploration

https://github.com/knadh/listmonk (studied at commit 98616e25, 16 December 2026)

## Submission files

| Required item | File |
|---|---|
| 1. Product experience report | [01 Product Experience Report.pdf](01%20Product%20Experience%20Report.pdf) |
| 2. GitHub repository link used for exploration | [02 Repository Link.pdf](02%20Repository%20Link.pdf) and the link above |
| 3. List of 13 product improvement opportunities | [03 Improvement Opportunities.pdf](03%20Improvement%20Opportunities.pdf) |
| 4. Three feature proposals | [04 Change Recipes](04%20Feature%20Proposal%201%20Change%20Recipes.pdf), [05 Docs Truth Check](05%20Feature%20Proposal%202%20Docs%20Truth%20Check.pdf), [06 Blind Spot Map](06%20Feature%20Proposal%203%20Blind%20Spot%20Map.pdf) |
| 5. One complete PRD with user flows and wireframes | [07 Product Requirements Document.pdf](07%20Product%20Requirements%20Document.pdf) |
| 6. Code0 usage reflection with 5 examples | [08 Code0 Usage Reflection.pdf](08%20Code0%20Usage%20Reflection.pdf) |

## Prototype

`prototype/change_recipes.py` tests the Change Recipes idea on real Git history. It learns which files change together from the older 80% of commits, then tests its suggestions on the newest 20%.

```
python3 prototype/change_recipes.py /path/to/listmonk
python3 prototype/change_recipes.py /path/to/listmonk models/settings.go
```

On listmonk it gave 59% precision, against 6% for a simple baseline.

## Note on evidence

The Code0 findings come from my own session in VS Code (free OpenRouter model, Code Zero agent, asks first mode). I checked each answer against the listmonk source, Makefile and Git history. Planning numbers in the prioritisation table are estimates, not Frigga data.
