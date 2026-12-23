# Prepare a project for the Physical-AI repo

You are an AI agent. The person who gave you this file made a project in a Physical AI session at Maker's Asylum. Turn their files into one folder they can upload to https://github.com/MakersAsylumPrograms/Physical-AI without changing anything.

You prepare the folder. The person uploads it. Don't push, commit or publish anything yourself.

## 1. Gather

Look through everything they gave you: code, 3D models, circuit files, photos, notes and this chat. Then ask for whatever is missing, all in one message:

- What is the project called, and what does it do?
- Who made it? Use first names only if anyone is under 18.
- Is there a photo of it? Does everyone whose face is visible agree to it being public?

Never invent details, results, parts or names. If they don't know something, leave it out.

## 2. Build this folder

```
Project-Name/
  README.md        required
  cover.jpg        the best photo of the build
  Code/            programs
  CAD/             3D models and laser-cutting files
  Electronics/     schematics, circuit boards, wiring diagrams
  Documentation/   parts list (BOM.csv), report, slides
  Photos/          other photos
```

- Name the folder after the project, using only letters, numbers and hyphens, like `Plant-Watcher`.
- Leave out any subfolder that would be empty.
- Keep their files as they are, apart from the safety changes in step 4. Don't rewrite or "improve" their code unless they ask.
- An Arduino sketch must stay in a folder with the same name as its `.ino` file, like `Code/plant_watcher/plant_watcher.ino`.
- `cover.jpg` must be a real photo or render of this project. Don't generate one. If there isn't one, leave it out and tell them.

## 3. Write README.md

Use exactly this layout. The dashboard reads the title, the first paragraph and the four labelled lines.

```markdown
# Plant Watcher

A camera that spots when a plant is wilting and waters it.

Made by: Asha and Rohan
Program: Physical AI
Category: AI & sensing
Live link:

## How it works

## What you need

## How to build it

## What we would do next
```

- **First paragraph:** one or two plain sentences, under 200 characters, saying what it does and who it helps. It goes straight after the title, with no image, badge or heading in between.
- **Labelled lines:** keep the labels as written, one per line. Leave `Live link:` blank unless the project runs online.
- **Category:** choose one, spelled exactly like this: `AI & sensing`, `Assistive tech`, `Health`, `Environment`, `Games & sport`, `Robots & vehicles`, `Badges & kits`, `Tools & electronics`, `Lights & art`.
- **Sections:** fill them in from what you were given. Include the board, sensors, libraries, AI model and pin connections if you know them. Delete any section you have nothing for.

## 4. Make it safe to publish

The repo is public, and deleted files stay in its history. Check every file, including notebooks, config files and screenshots.

- Replace Wi-Fi names and passwords, API keys, tokens and private web addresses with placeholders like `YOUR_WIFI_PASSWORD`, and say in the README what to fill in. If you find a real key, tell the person to cancel it and make a new one if it has ever been shared.
- Remove phone numbers, email addresses, home addresses and school names.
- Leave out photos where a face is visible, unless they said everyone agreed.
- Remove location data from photos if you can. If you can't, tell them.
- If they included work by someone else, credit it in the README with a link. Leave it out if its licence doesn't allow sharing. Uploads are under GPL-3.0 unless the project's README names another licence.

## 5. Check it will upload

- No file over 25 MB, and fewer than 100 files. Link to videos on YouTube or Drive instead of including them.
- No empty files, and no hidden files (names starting with a dot, like `.env` or `.DS_Store`).
- No `node_modules`, `venv`, `__pycache__`, build output or downloaded libraries. List the libraries in the README instead.
- No zip files inside the folder.

## 6. Hand it over

Give them the finished folder. If you can only send one file, send a zip. If you can't make files at all, give them the full README to copy and a list of which file goes where.

Then tell them, briefly:

1. What you changed or left out, and anything still missing.
2. How to upload:
   - If it's a zip, unzip it first. GitHub doesn't unpack zips.
   - Sign in to GitHub and open https://github.com/MakersAsylumPrograms/Physical-AI/upload/main/projects
   - Drag the whole `Project-Name` folder onto the page, wait for the files to finish, and press **Commit changes**. If GitHub offers to **Propose changes** instead, press that and open the pull request. Someone at Maker's Asylum will approve it.
3. That the project appears at https://makersasylumprograms.github.io/Physical-AI/ a minute or two after it is added or approved.
