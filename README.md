# Physical-AI

Projects from the Physical AI coding sessions at Innovation School, Maker's Asylum. Each project has its own folder in [`projects/`](projects), and the
[dashboard](https://makersasylumprograms.github.io/Physical-AI/) updates itself a minute or two after files are added.

## Add your project

You only need a browser and a GitHub account.

1. **Make a folder on your computer**, named after your project, like `Plant-Watcher`. To start from a ready-made one, copy the layout of [`projects/_template`](projects/_template).
2. **Put your files in it.** Add a `README.md` with a short description, and a photo named `cover.jpg` for the dashboard.
3. **[Open the upload page](../../upload/main/projects)**, drag the whole folder in and press **Commit changes**.

If you aren't in the Maker's Asylum GitHub team, GitHub makes you a copy and asks you to open a pull request. Someone from the team then approves it.

### Or let an AI prepare it

Give [`AGENTS.md`](AGENTS.md) to any AI assistant, along with your project files, and say "Prepare my project using this file". It asks for anything missing, writes the README and gives you a folder to upload in step 3. Check the result before you upload it.

If your AI can open links, you can paste this instead of the file: `https://raw.githubusercontent.com/MakersAsylumPrograms/Physical-AI/main/AGENTS.md`

### What the README needs

Copy this and change it:

```markdown
# Plant Watcher

A camera that spots when a plant is wilting and waters it.

Made by: Asha and Rohan
Program: Physical AI
Category: AI & sensing
Live link:
```

The first paragraph is what people see on the dashboard. `Live link` is only for projects that run online.

**Categories:** AI & sensing, Assistive tech, Health, Environment, Games & sport, Robots & vehicles, Badges & kits, Tools & electronics, Lights & art.

No README yet? Upload anyway. The project appears under "Needs a write-up" until you add one.

### Before you upload

- **This repo is public.** Don't upload Wi-Fi passwords, API keys, phone numbers or email addresses. Check your code for them first.
- **Students under 18:** use first names only, and ask before sharing a photo that shows someone's face.
- **Big files:** the browser takes files up to 25 MB, and 100 files at a time. Put videos on YouTube or Drive and link to them.

## For whoever looks after this repo

- The dashboard is built by `scripts/build.py` and published by GitHub Actions on every change to `main`.
- **One-time setup:** in Settings → Pages, set **Source** to **GitHub Actions**.
- To try it on your computer: `pip install -r scripts/requirements.txt`, `python scripts/build.py`, then `python -m http.server -d _site`.

## Licence

Everything uploaded here is under the [GPL-3.0 licence](LICENSE), unless a project's folder says otherwise.
