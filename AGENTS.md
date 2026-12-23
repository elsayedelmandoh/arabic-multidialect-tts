# Working rules for this repository

How work in this repository is done, written by the repository owner. Read this before you change a file.

## Commits and identity

- Every commit made in a working copy carries `elsayedelmandoh <elsayedelmandoh7@gmail.com>` in **both** the author and the committer field. No other display name.
- Set it before the first commit:

```bash
git config user.name elsayedelmandoh
git config user.email elsayedelmandoh7@gmail.com
```

- Check it before pushing:

```bash
git log -1 --format='%an <%ae> | %cn <%ce>'
```

- A pull request merged through the GitHub interface records `GitHub <noreply@github.com>` as the committer of the merge commit. That is how GitHub writes a web merge, and it is the only place in this history where a committer is not the address above.
- `scripts/normalise_identity.sh` rewrites a commit that carries another identity. It must never rewrite a commit that is already correct, so it cannot loop, and it must stop rather than force if a rewrite would change the commit count or the tree.

## Licences

- Never state a licence from a model card's prose.
- Read the weights artefact's own licence field, and the `LICENSE` file in the weights repository if one exists.
- Where the two disagree, the artefact wins. Record the disagreement. Do not resolve it quietly.
- Quote the licence string as the card states it, with the card URL, rather than a paraphrase.
- Licence clearance and voice provenance are two separate statements. Answer both, and keep them apart.

## Numbers

- Publish a CER only when it was measured on a fixed test set, with the same ASR pass as the rows beside it, and name the set and the file the number was measured on.
- A mean never travels alone: publish the per-line range beside it and name the worst line.
- Where the same audio is measured more than one way, quote the highest figure as a ceiling and publish the spread. Never average the measurements and never replace one with a friendlier one.
- Never publish a number from a run whose audio was not intelligible.
- A missing row is correct. A wrong row is not.

## Claims

- Never claim a model was trained when it was fine-tuned, and never claim a fine-tune when the model was only run.
- Credit the owners of every model used here, with a link.
- Every result goes into the repository as soon as it exists, in the same commit as the work that produced it, with its audio in `docs/results/` and its numbers in `docs/results/README.md`.
- Audio is committed with the settings that produced it, so the file can be reproduced.

## Files and history

- Delete no file, no history and no branch without the owner's word in the conversation.
- If something looks like it should go, say so and wait.
- A file that stops being a deliverable is labelled as such rather than removed. `docs/sample-pack.md` is the current example: it is kept as internal measurement.

## Tests

- The suite must pass before any push:

```bash
PYTHONPATH=src python -m pytest -q tests
```

## Licence

MIT. See [LICENSE](LICENSE).
