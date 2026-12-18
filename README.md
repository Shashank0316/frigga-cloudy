# Frigga Cloud Labs: Product Management Intern Challenge

Candidate: Shashank Babu Medepudi
Product studied: Code0 (CodeZero AI IDE), VS Code extension by Frigga Cloud Labs

## Repository used for product exploration

https://github.com/knadh/listmonk (studied at commit 98616e25, 16 December 2026)

## Prototype: Change Recipes

`prototype/change_recipes.py` tests the Change Recipes feature idea on real Git history. It learns which files change together from the older 80% of commits, then tests its suggestions on the newest 20%.

```
python3 prototype/change_recipes.py /path/to/listmonk
python3 prototype/change_recipes.py /path/to/listmonk models/settings.go
```

Result on listmonk: 59% precision, against 6% for a simple baseline (suggesting the most changed files). This is one repository and one split date, so it is a first signal and not a proof.

The written documents of this challenge are submitted separately as PDF files.
