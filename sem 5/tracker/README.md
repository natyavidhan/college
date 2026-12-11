# Sem V PYQ Tracker

A small local web app for working through every past-year question of the four Semester V papers, ticking what you can answer and seeing what is left. It uses the same verified questions as the `*_PYQ_Question_Bank.md` files.

```bash
cd "sem 5/tracker"
python3 app.py            # then open http://127.0.0.1:8040
```

Plain Python 3, no packages and no internet needed. Stop it with Ctrl+C.

## Pages

| URL | What it shows |
|---|---|
| `/` | Datesheet: one row per paper with your exam date, marks covered, ticks, flags and the three topics with the most marks left |
| `/aads` `/se` `/ml` `/dp` | One page per subject, split into syllabus topics |

On a subject page each topic is a section. Open one to see its questions. Repeats are merged, so a question asked in 2016, 2019 and 2024 is one tick, with a chip for each time it was asked. Each chip opens that page of the PDF.

- **Tick** a question when you can answer it. **Revise** flags it for another look before the exam.
- **Sort** the sections by:

  | Sort | Puts first |
  |---|---|
  | Most rewarding | The most total marks asked |
  | Most asked | The most question parts |
  | In most papers | Topics that turn up in the most papers |
  | Best payoff | The most marks per question you learn |
  | 2025 paper(s) | The most marks on the current-syllabus papers |
  | Most marks left | The most marks still unticked |
  | Least done | The lowest share ticked |
  | Syllabus order | The DU syllabus order |

- **Show** All, To do, Flagged or Done. Search matches question text, years, Sr. Nos. and Q numbers (`q3(b)`).
- The strip of small marks on each topic is one mark per year: filled means asked that year, light means not asked, and an outline means there is no paper from that year.
- "Marks covered" counts each question's marks every time it was asked, so it tracks the marks the exams have actually set.

## Where things live

- `progress.json` holds your ticks, flags and exam dates. The app creates it on the first tick. Commit it with your notes if you want a history. Don't hand-edit it while the app is running, because the app will overwrite your edits.
- `source/papers/*.json` has one verified record per question paper, with every part re-read from the scan. `source/topics.json` lists the syllabus units and topics. Theory of Computation is not included.
- `pyqdata.py` loads those files and merges repeats. `app.py` is the server. `static/` holds the page.
- `render_banks.py` rebuilds the Markdown banks from the same records: `python3 render_banks.py` (AADS), or `python3 render_banks.py AADS SE ML DP`. Restart the app after editing a record.
- Each record's PDF sits in its subject's `PYQs` folder, with figure crops in `PYQs/images/`. Each page shows only its own subject's papers.
- Marks shown as `~2.5` are estimates. The paper printed one mark for a group of parts (or none, in the 2021 open-book papers), so the total is split evenly across them.

## On your phone

```bash
python3 app.py --lan    # prints the address to open, e.g. http://192.168.1.106:8040
```

`--lan` does the same as `--host 0.0.0.0`: any device on your Wi-Fi can open the tracker while the laptop is awake. If your phone has Tailscale, the Tailscale address it prints works away from home too.

Anyone on the same network can open it as well, so don't use `--lan` on public or college Wi-Fi.

Every device saves to the same `progress.json`. An open page picks up changes made on another device when you switch back to it, and every 15 seconds while it is on screen. If the topics are sorted by something that changes as you tick (Most marks left, Least done), the order stays put and a Re-sort button appears instead.

To keep it running in the background, install it as a user service. It then starts by itself whenever you log in (so it comes back after a restart) and restarts if it crashes:

```bash
cp pyq-tracker.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now pyq-tracker
systemctl --user restart pyq-tracker         # after editing a record
systemctl --user disable --now pyq-tracker   # stop it for good
journalctl --user -u pyq-tracker             # see what it printed (only failed requests are logged)
```

`pyq-tracker.service` expects this repo at `~/college`. Type the address with `http://`, not `https://`: the app only speaks plain HTTP.

## Options

```bash
python3 app.py --port 9000
```

API, if you want to script against it: `GET /api/subjects`, `GET /api/subjects/<aads|se|ml|dp>`, `GET /api/progress`, and `POST /api/progress` with `{"questions": {"<paper_id>#<label>": {"done": true, "flag": false}}, "exams": {"se": "2026-12-08"}}`.
