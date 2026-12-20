# How New Species Form

A short illustrated book for one curious computer scientist. Start with [PLAN.md](PLAN.md). It holds the prompts, uploads and current state. [STYLE.md](STYLE.md) is the editorial reference. [WORK.md](WORK.md) tells the assistant how to do each kind of task.

## First session

In Terminal, change into this folder and run `make zip`. Use Python 3.9+ and Make. The theme was tested with Hugo 0.152.2. No Python packages required. Pick GPT-6.2 Medium for the first session. Upload **project.zip** alone and paste the prompt printed below the upload list. In a fresh chat each time, the ZIP supplies the memory.

The first result is a reading plan with exact source requests. No need to assemble a library in advance. Download the returned update.zip. From the same project directory run

```sh
make apply
make zip
```

By default apply reads $HOME/Downloads/update.zip. To select a different file use `make apply ZIP="$HOME/Downloads/update (1).zip"`. Use the exact download from the current round. In Safari, keep downloaded ZIPs compressed. No need to unpack updates.

## Daily use

- `make` shows progress, current task, uploads and the prompt. `make zip` also refreshes project.zip. Use `make zip | pbcopy` on macOS to copy the full instruction card after checking the current task.
- Attach only the indicated extra PDFs or notes, separately. See work/reading.md for the latest title-level requests. A chapter usually needs just project.zip. Read the short result, apply and repeat. One active session at a time.
- `make preview` runs a local Hugo server. `make site` writes public/. Hugo is optional during writing. Override the placeholder base URL with `hugo --baseURL https://your-host.example/book/` when publishing. Publish only public/.
- Edit chapters, notes or the plan freely **between** rounds. Run `make zip` again afterwards. Add a task by copying a task block into PLAN.md and giving it a new ID. The first unchecked task wins. To give feedback, add a note to its prompt or attach a .txt in chat.
- Keep your own Git history or backups. The updater checks the base of changed files, blocks path traversal and limits updates to the plan, Markdown in work/ and content/, and SVGs in static/figures/. It never deletes files or installs scripts. It is for trusted project replies only. Read the changes before publishing. If an edit conflicts, preserve it and rerun the task on a fresh snapshot. The helper doesn't merge text.
- project.zip includes the project text and drawings only, including internal notes. Keep PDFs, private notes and credentials outside this folder. The outer starter ZIP is for setup only.

## If the assistant needs help packaging

Ask it to use a file-capable session with Python and Make, extract the original project.zip into a fresh folder, apply its proposed edits there and run `make finish`. That command is for the extracted session copy only. The local original receives `make apply`. If Make is unavailable in chat, `python3 tools/round.py finish` works too. Do not run a second finish on the same copy.
