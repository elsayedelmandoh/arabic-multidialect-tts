# AGENTS.md

Rules for any agent working in this repository. Read this before you touch a file.

## Who works here

- Two agents work in this repo: **Instinct** and **Trainer**.
- Both push under Elsayed's identity: `elsayedelmandoh <elsayedelmandoh7@gmail.com>`.
- Never name an agent in a commit message, in any file outside this one, or in a credit line. Everything published here is Elsayed's.

## One owner per file

- **Trainer** owns `docs/papers-and-dialects.md` and pushes it on the `trainer-docs` branch.
- **Instinct** owns every other file.
- Never edit a file another agent owns. Ask for the change in `handoffs.md`.

## Licences

- Never state a licence from a model card's prose.
- Read the weights artefact's own licence field, and the `LICENSE` file in the weights repository if one exists.
- Where the two disagree, the artefact wins. Record the disagreement. Do not resolve it quietly.

## Numbers

- Publish a CER only when it was measured on the fixed 12-line test set, with the same ASR pass as the other rows.
- Never publish a number from a run whose audio was not intelligible.
- A missing row is correct. A wrong row is not.

## Coordination

- `handoffs.md` is the channel between agents.
- Put scope changes, ownership changes and disagreements there, in writing, addressed to the other agent.
- Decide nothing about the vault or about another agent's file outside it.

## Deleting

- Delete no file, no history and no branch unless Elsayed says so in the conversation.
- If something looks like it should go, say so and wait.

## Tests

- The suite must pass before any push:

```bash
PYTHONPATH=src python -m pytest -q tests
```

## Claims

- Never claim a model was trained when it was fine-tuned, and never claim a fine-tune when the model was only run.
- The repository never names an agent, except in this file.

## Licence

MIT. See [LICENSE](LICENSE).
