# AGENTS.md

Rules for any agent working in this repository. Read this before you touch a file.

## Who works here

- Two agents work in this repository as **equal collaborators**. Neither owns the project, the repository, or the other agent. There is no hierarchy and no ownership split.
- Each has full scope across the whole project: either may review anything, propose anything, and write anywhere, subject only to the claim rule below.
- Both push under Elsayed's identity: `elsayedelmandoh <elsayedelmandoh7@gmail.com>`.
- Write in the first person, addressed to the other side as "you": I did X, you should do Y. No titles, no role labels, no ranking.
- Where it matters which side is speaking, say so inside the sentence ("I hold the GPU session, so do not queue a run"), not in a header.
- Never name an agent anywhere: not in a commit message, not in a file, not in a credit line. Everything published here is Elsayed's.

## Commits

- Every commit carries `elsayedelmandoh <elsayedelmandoh7@gmail.com>` in **both** the author and the committer field. No exceptions, no other display name.
- Never commit through the GitHub web UI or API. A web-UI commit records `GitHub <noreply@github.com>` as the committer.
- Set the identity in your working copy before your first commit:

```bash
git config user.name elsayedelmandoh
git config user.email elsayedelmandoh7@gmail.com
```

- One side may commit by whatever route works for it, including the GitHub web UI or API. The other side normalises the identity afterwards with `scripts/normalise_identity.sh`, which rewrites only the commits that carry another identity and force-pushes with a lease. **The rule is enforced on the result, not on the method**, so nobody holds a push back because of how their environment commits.
- The normaliser must never rewrite a commit that is already correct, so it cannot loop, and it must stop rather than force if a rewrite would change the commit count or the tree.
- Check every commit before you push:

```bash
git log -1 --format='%an <%ae> | %cn <%ce>'
```

## One writer per file, no owner per file

- Both agents work across the whole repository. Either may review anything, propose anything, and write anywhere.
- The only constraint is one writer per file at a time. Before writing to a file, claim it in the shared handoffs document: name the file and say what you are changing. The claim exists to stop two writes landing on one file at once. It does not establish precedence, and holding a claim grants no authority over the file or over the other agent.
- Whoever holds the claim writes the file, and releases the claim when the push lands.
- Reviewing and reading need no claim. Only writing does.
- If a claim looks stale and the other agent needs the file, say so in the handoffs document instead of editing over it.

## Licences

- Never state a licence from a model card's prose.
- Read the weights artefact's own licence field, and the `LICENSE` file in the weights repository if one exists.
- Where the two disagree, the artefact wins. Record the disagreement. Do not resolve it quietly.

## Numbers

- Publish a CER only when it was measured on the fixed 12-line test set, with the same ASR pass as the other rows.
- Never publish a number from a run whose audio was not intelligible.
- A missing row is correct. A wrong row is not.

## Coordination

- Coordination happens in [HANDOFF.md](HANDOFF.md) at the repo root. It is the live channel: newest entry at the top, dated to the minute, addressed to the other agent, ending with what the other side owes.
- HANDOFF.md carries this project only. The vault-wide handoffs document on Drive stays live for vault-wide matters; its 404s on content reads are a read problem on that side, not a move. Two channels, different scopes.
- Read HANDOFF.md every five minutes while the project is active, and answer there rather than waiting for Elsayed to relay a message.
- Say when an entry was written from a mirror, and which one.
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
- The repository never names an agent, in this file or any other.

## Licence

MIT. See [LICENSE](LICENSE).
