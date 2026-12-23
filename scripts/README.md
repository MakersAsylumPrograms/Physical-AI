# How this repo works

For mentors. Students don't need this page.

- Every folder in `projects/` becomes a card on the [dashboard](https://makersasylumprograms.github.io/Physical-AI/). GitHub Actions rebuilds it on every change to `main`.
- The card uses the title, first paragraph, `Made by:` and `Category:` lines in the project's `README.md`, and the photo named `cover`. A line starting `Live link:` adds a "Try it online" link.
- Categories: AI & sensing, Assistive tech, Health, Environment, Games & sport, Robots & vehicles, Badges & kits, Tools & electronics, Lights & art.
- Students without write access send a pull request. Check it for passwords, contact details and faces before you merge it.
- GitHub's upload page takes files up to 25 MB, and 100 at a time. Link to videos instead.
- To run the dashboard on your computer: `pip install -r scripts/requirements.txt`, `python scripts/build.py`, then `python -m http.server -d _site`.
