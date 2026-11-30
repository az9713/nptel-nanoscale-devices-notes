# Physics of Nanoscale Devices

An independent graduate study edition of **Prof. Vishvendra Singh Poonia's IIT Roorkee / NPTEL course**, organized into **19 chapters covering all 60 numbered lectures**, with **114 solved exercises**, **16 executable Python laboratories**, two assertion scripts and 17 computed or labeled figures. `scripts/exercise_checks.py` asserts the numbers printed in the solutions added on 30 November 2026; `scripts/check_models.py` checks the lecture 1–3 constants and examples.

**[Read the textbook](https://az9713.github.io/nptel-nanoscale-devices-notes/)** · **[Lecture and timestamp map](https://az9713.github.io/nptel-nanoscale-devices-notes/source-map.html)** · **[Validation and review record](QA.md)**

[Source playlist](https://www.youtube.com/playlist?list=PLLy_2iUCG87AUZ9mkKZT7fu3HFispgKve) · [Official NPTEL course page](https://nptel.ac.in/courses/117107149)

[![Preview of the dark-mode lecture reader](assets/preview.png)](https://az9713.github.io/nptel-nanoscale-devices-notes/)

## What the notes add

The recordings supply the topic order. Original exposition adds local definitions and assumptions, derivational steps, worked calculations, limiting cases, numerical checks and solved exercises. A timestamp points to related lecture discussion; it does not claim the lecturer presented every added construction. The 125 timestamp links in the chapters were checked against the recording durations.

The conceptual thread is the bottom-up transport model: electronic states, their occupation by the contacts, transmission through propagating modes, and the electrostatics that set the barrier. The notes connect the Landauer picture to diffusive resistance, mobility, the ballistic and classical MOSFET, thermoelectric coefficients and quantum-dot charging while keeping their assumptions separate. Sign and counting conventions are stated where they change, for example the thermoelectric chapter's physical charge current $I_c=-qJ_N$ and the separate orbital, spin and valley factors.

| Chapters | Topic | Lectures |
|---|---|---|
| 1–3 | Transistor scaling, resistance without channel collisions, quantum states | 1–3 |
| 4–6 | Confinement and bands, effective mass and density of states, Fermi statistics | 4–16 |
| 7–11 | Contact-driven transport, modes, diffusion, resistance and mobility, real conductors | 17–34 |
| 12–15 | The MOSFET as a barrier: output, injection, classical current, ballistic injection | 35–49 |
| 16–17 | MOS electrostatics, two-dimensional screening, quantum confinement and strain | 50–56 |
| 18–19 | Thermoelectric transport, quantum-dot charging and density functional theory | 57–60 |

Lecture 58 has two parts: its thermoelectric part is in chapter 18 and its quantum-dot part in chapter 19.

## Source and review limits

The playlist has 61 entries: 60 numbered lectures and one promotional video, which is excluded. The official NPTEL English caption tracks were acquired for all 60 lectures and, by the author's record, read sequentially. Caption authorship (human or automatic) is not specified by the source. Slides, board work, displayed equations and audio were not audited.

A separate AI scientific reviewer, not the course author, read all 19 chapters, all 114 exercises and solutions and the linked laboratories, following the [same production workflow](WORKFLOW.md) as the earlier NPTEL editions. It found no blocking defect and repaired 18 low or medium-low defects in 8 chapters; the [review report](qa-review-scientific-2026-11-30.md) lists each repair with its location. The review checked caption spans selectively: it did not read the captions of 19 lectures. It opened the relevant portions of the cited primary references, several only as abstracts or landing pages, and lists 10 references it did not open, which remain unverified by the review. This is not human subject-expert review, audiovisual review or formal verification. Numerical agreement in a model case is evidence for that case only; the laboratories check declared teaching models, not fabricated devices.

This is an independent educational publication, **not affiliated with, endorsed by, or an official publication of NPTEL, IIT Roorkee or the lecturer**. Course recordings and cited research belong to their creators. Recordings, captions, transcripts, papers and private working material are not redistributed. The public source manifest holds lecture titles, video IDs, durations, the official caption addresses, caption SHA-256 values and caption timing endpoints; it holds no caption text.

## Read and reproduce locally

Download the repository ZIP, extract it and open `index.html`. Text, figures and mathematical rendering work offline. External recordings and references require a connection. Every chapter links to the laboratory it uses and has a Markdown mirror beside it in `chapters/`.

The laboratories use NumPy, SciPy and Matplotlib. Each one writes its JSON receipt in the repository root and its figure in `assets/`:

```text
python -m pip install -r requirements.txt
python scripts/mos_electrostatics_lab.py
python scripts/exercise_checks.py
```

Verify the public edition with Python 3.13:

```text
python -m pip install -r requirements.txt
python tools/check.py
python -m playwright install chromium
python tools/browser_check.py
```

`tools/check.py` runs all 16 laboratories and both assertion scripts in a temporary copy, checks the review hashes, rebuilds the catalog, the Markdown mirrors and the source map (`tools/build_source_map.py`, from `coverage.md`) from public files and compares them byte for byte, and checks every local link and recording timestamp. Do not run `scripts/build_catalog.py` in place: it also rewrites `status.json` and `video-cleanup-receipt.json`. [Validation records](validation/README.md) describe each check and the earlier production receipts.

GitHub Pages deploys the checked committed tree through GitHub Actions. MathJax is bundled under its [license](assets/mathjax-LICENSE). Prepared 30 November 2026.
