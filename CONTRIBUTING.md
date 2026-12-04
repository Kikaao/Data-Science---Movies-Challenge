# How we work

## Branches (no review needed)
- Don't commit directly on `main`.
- One branch per task, named `yourname/topic`, e.g. `giota/genre-roi`.
- Before you start: `git checkout main`, then `git pull`, then `git checkout -b yourname/topic`.
- When your task is done and the notebook runs top to bottom, merge it yourself:
  ```powershell
  git checkout main
  git pull
  git merge yourname/topic
  git push
  ```
- If `git merge` shows a conflict, fix it (or ask in the chat) before you push. Never force-push.
- Tick your task off in `TASKS.md`.

## Look at each other's work
- Run `git pull` often and have a look at what the others pushed (`git log --stat`).
- Say in the group chat when you merge something big.

## Files
- Don't edit anything in `data/raw/`. Do cleaning in code, so it can be reproduced.
- Notebooks go in `notebooks/` named `name_topic.ipynb`. Work in your own notebook so we don't clash.
- Before committing a notebook, restart the kernel and run all cells top to bottom.
- Figures for the report go in `report/figures/`.
- Use relative paths (`../data/raw/movies.csv`) so notebooks run on every machine.
- Only change what your task needs. Don't reformat or refactor other people's notebooks.
- Keep code simple and readable, and explain each choice in a markdown cell. Everyone must be able to explain their own code.
- Don't add new packages to `requirements.txt` without telling the group.
- Don't commit passwords, keys or tokens.
- If something is unclear, ask in the chat instead of guessing.

## Commits
- Short message that says what changed, e.g. `Add budget outlier check`.
