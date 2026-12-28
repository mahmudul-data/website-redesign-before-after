# Website update, before and after

**Sample project - fictional data**

**[Open the live demo](https://chand-01.github.io/website-redesign-before-after/)**

![Cover](images/cover.png)

The same small company site twice: as many older sites look, and rebuilt. Both versions were made for this sample, the workshop is fictional.

| Home page | Old | New |
|---|---|---|
| Performance | 88 | 99 |
| Accessibility | 66 | 100 |
| Best practices | 86 | 100 |
| SEO | 82 | 100 |
| Largest content visible after | 3.6 s | 1.4 s |
| Download | 481 KB | 65 KB |

Lighthouse 12, mobile profile, simulated slow 4G, median of three runs on my own computer. Raw values: [measurements.json](measurements.json). Scores change a little from run to run.

## What changed
- The page fits phones
- The first screen says what you get and has one button
- Prices and opening hours are easy to find, with an "open now" line
- The form has labels, a date picker and clear messages
- SVG drawings instead of large pictures, and no slider library

## Run it
Start `python -m http.server` in this folder and open `http://localhost:8000`. The old site is in `before/`, the new one in `after/`.

The old version contains jQuery 1.12.4 (MIT license). Fonts: Archivo and Figtree, SIL Open Font License.

## Screenshots
<img src="images/comparison.png" alt="Comparison">

<img src="images/before_phone.png" alt="Before phone" width=300>

<img src="images/after_phone.png" alt="After phone" width=300>

---
Made by Mahmudul Alam, Data, Excel & Automation Specialist | Web Developer. More samples: [portfolio](https://github.com/Chand-01/portfolio)
