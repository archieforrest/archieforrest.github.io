# Portfolio guide: Archibald Forrest

**Read this first** if you are picking up work on this site, whether you're Archie or an AI assistant. It explains how the site is built, how Archie likes things done, and what's still left.

- **Live site:** https://www.archibaldforrest.design
- **Repo:** `archieforrest/archieforrest.github.io` (GitHub Pages)
- **Domain:** bought on Porkbun and pointed at GitHub Pages. The `CNAME` file (included in the site folder) holds it. **Never delete `CNAME`.**
- **Tech:** plain HTML and CSS with a little JavaScript. There is no build step or framework. Edit the files and upload them.

---

## 1. Folder layout

```
index.html                 Home page (hero, work grid, skills, about, resume, contact)
projects/
  project.css              Shared styles for every project page
  position.html            One page per project (see list in section 8)
  ...
js/
  jspdf.umd.min.js         PDF library
  resume-pdf.js            Builds the "Download PDF" resume from the home page
images/
  hero.jpg, portrait.jpg   Home page photos
  hobby-1..3.jpg           "Shaped by the outdoors" section in About (1 = tall left photo, 2 = top right, 3 = bottom right)
  work-1..7.jpg            Home page project covers (4:5, in grid order)
  <project-slug>/          Gallery images for each project: 1.jpg, 2.jpg ...
docs/<project-slug>/       PDFs (booklets, tech packs)
models/powder-to-purpose/  3D model goes here (chair.glb)
_source/                   Not published. Source code for graphics + helper scripts
_config.yml                Keeps this guide off the live site
PORTFOLIO-GUIDE.md         This file
```

GitHub Pages skips any folder whose name starts with `_`, so `_source/` never appears on the live site.

---

## 2. Style and voice (Archie's preferences)

**Look**
- Minimal, true black and white: `--bg:#fff`, `--ink:#000`, `--muted:#6b6b6b`, `--line:rgba(0,0,0,.12)`.
- Font stack: `"Helvetica Neue", Helvetica, "Inter Tight", Arial`. Apple devices show Helvetica; other devices fall back to Inter Tight.
- The home hero photo is black and white, with a dark fade so the white text stays readable. Archie chose this on purpose. The outdoors section (About) is a split layout Archie picked: text on the left (headline is a pull quote from his text), photo grid on the right; the running photo row is taller so the high five shows.
- Primary buttons are black. (A green "Send message" button was tried and rejected.)

**Writing**
- **Sentence case everywhere** for titles, labels, tags, tools and so on ("Copic markers", "Low-fi wireframing"). Project names keep their own capitalization.
- Archie often sends rough notes and asks for them to be rephrased. Make them grammatical and polished, but **keep his meaning**. Don't invent facts, claims or numbers.
- If you add wording that is your own (a summary or takeaway line, for example), tell Archie so he can approve or change it.
- When a project has an Overview / Process / Outcome structure, keep it.

**Privacy**
- Before publishing a PDF or photo, check it for other people's personal info (emails, phone numbers) and ask Archie whether to remove it. Example: the designer email in the Oliver Pond tech pack was blanked out at his request.

---

## 3. How the project pages work

Every page in `projects/` uses the same template:

- **Left column (`aside.info`, sticky):** back link, photo counter, title, summary, tags, optional buttons (`.ext-links`), a details table (`.meta`: Year / Course (school projects only, e.g. "Product Studio II, University of Utah") / Role / Tools / Collaborators), the story (Overview / Inspiration / Process / Outcome), and a "Next project" link.
- **Right column (`main.gallery`):** images, top to bottom.

**Next-project order** (same as the home grid, ordered for soft goods and product development roles): Ultralight Done Right → Oliver Pond Denim → Powder to Purpose → Position (in progress, so not first) → Kitchen Timer Redesign → MTN Project App Redesign → back to Ultralight Done Right.

**Hidden project:** What Does It Mean to Sit? is taken off the home grid but not deleted. Its card is commented out in `index.html` (search for `HIDDEN PROJECT`), and its page, images and links still work at `projects/what-does-it-mean-to-sit.html`. To restore it, remove the two comment lines around the card and set MTN's "Next project" link back to it.

### Image "slots"
```html
<figure><div class="slot natural" data-file="images/slug/3.jpg">
  <img src="../images/slug/3.jpg" alt="Describe the image" loading="lazy" onerror="this.remove()">
</div></figure>
```
- If the file is missing, the grey box shows its file name as a placeholder.
- Size classes on `.slot`:
  - (none): 4:3 crop
  - `tall`: 4:5
  - `wide`: 16:9
  - **`natural`**: the photo's own proportions, with no crop. **This is the default Archie prefers.**
  - `framed`: adds a thin grey border. Use it for white drawings and flats so they don't blend into the page.
- Side-by-side pair: `<figure class="duo">` with two slots (3:4 each). Add `natural` to the slots and `top` to the figure to keep both images' full proportions.
- **Section labels** split the gallery into chapters:
  `<p class="gallery-label">Final Design</p>`
- Usual order: **final product first**, then the process sections, then booklets/PDFs last.

### Other building blocks
- **Booklets / PDFs:** `.booklets` > `figure.booklet` with `data-pdf` and `data-title`. On desktop they open in a full-screen reader; on phones they open in a new tab. For one landscape document, use `class="booklets single"` with `class="booklet landscape"`. Copy the reader HTML and script from `powder-to-purpose.html` if a page doesn't have them yet.
- **Video:** see `position.html` (`sewing.mp4`). It autoplays muted and loops, and shows controls if autoplay is blocked.
- **Figma prototype:** set `FIGMA_URL` near the bottom of `mtn-project-app-redesign.html`.
- **3D model:** `powder-to-purpose.html` has a `<model-viewer>` that loads `models/powder-to-purpose/chair.glb` (exported from Rhino as glTF Binary). It shows a placeholder until the file exists. The live chair.glb was simplified (about 944k → 387k triangles), quantized (no meshopt or Draco, so no extra decoder is needed) and given a matte medium-grey material (baseColor 0.12), because Rhino's export came out pure black metal and showed no shading. Keep new models under about 10 MB.
- **Stats:** `.stats` > `.stat` (used for the MTN results).

### Home page notes
- **Work grid covers:** `images/work-1.jpg` … `work-7.jpg`, cropped or padded to **4:5**. The numbers are fixed per project (work-1 Position, work-2 Powder to Purpose, work-3 Ultralight, work-4 MTN, work-5 Oliver Pond, work-6 Sit, work-7 Kitchen Timer), so reordering the grid means moving the `<a>` cards in `index.html`, not renaming images. White-background cutouts are centered on a white 4:5 canvas rather than cropped.
- **Logo intro:** on the first visit per browser session, the Topo A draws itself line by line, the name fades in, and the white screen lifts away (about 2 seconds); the hero animation is delayed to play right after. It's skipped on later visits in the same session and for anyone with reduced motion turned on. To show it off on demand, open `www.archibaldforrest.design/?intro`, which always plays it. The code is in `index.html`: search for `Logo intro` (CSS), `af-intro` (the script in `<head>`), and `class="intro"` (the overlay). Timing is controlled by `--d` (hero delay) and the `lift` animation start.
- **Resume PDF:** "Download PDF" is generated live from the `#resume .cv-block` sections on the home page (`js/resume-pdf.js`). Edit the resume on the page and the PDF updates automatically. The PDF header lists email, phone, Salt Lake City and www.archibaldforrest.design (no social links, at Archie's request).
- **Contact form:** posts to FormSubmit (`formsubmit.co/Archieforrest2004@gmail.com`). The first submission triggers a confirmation email that Archie has to approve.
- **Logo:** the "Topo A" mark (geometric version), three nested peaks plus a crossbar. Files: `images/logo.svg` (header, heavier lines tuned for ~30 px), `images/logo-large.svg` (lighter lines for big uses), `images/favicon.svg` (browser tab, switches to white in dark mode), plus `favicon-32.png` and `apple-touch-icon.png` (iPhone home screen).

---

## 4. Adding photos (the standard process)

1. Run `python3 _source/tools/process_photo.py input.jpg images/<slug>/N.jpg`. This:
   - fixes phone rotation
   - **removes location data**
   - flattens PNG transparency onto white
   - resizes the longest side to 2000 px, or `2400` for detailed drawings
   - saves a JPEG at quality 82
2. Number files in each project folder (`1.jpg`, `2.jpg` …). Don't reuse a number that's already live with a different picture; pick the next free number.
3. Add a slot with a real `alt` description, under the right `gallery-label`.
4. Cropping that Archie has okayed: tighten to the content (trim extra white space around collages, crop notebook pages to just the paper). Otherwise show the full image.

**PDFs:** GitHub rejects files over 25 MB through the website (100 MB hard limit). Shrink big exports with `python3 _source/tools/compress_pdf.py in.pdf docs/<slug>/name.pdf`. Make the card cover from page 1.

**Previews:** `python3 _source/tools/build_preview.py projects/page.html out.html projects/project.css` builds a single file with all images and styles inlined, so you can check a page anywhere.

---

## 5. MTN Project graphics

The User Testing, Results, Timeline, Personas and Competitive Analysis images (`images/mtn-project-app-redesign/4–9.jpg`) are generated from code in `_source/mtn-graphics/`. They're styled to match the app mockups:

- dark charcoal background with faint topo lines
- app blue `#1197F0`
- bold italic headings, Inter font

To change a word or number, edit the text in `make.py` (testing rounds and results), `tl.py` (timeline), `pers.py` (personas) or `comp.py` (competitive analysis). Then run `python3 render.py` from that folder. It overwrites the JPGs.

---

## 6. Publishing updates

1. In the repo on github.com, go to **Add file → Upload files**.
2. Drag in the **contents** of the site folder (not the folder itself).
3. Commit. The site updates in a minute or two.
4. **Uploading never deletes old files.** If you rename or remove a file locally, delete the old copy on GitHub too.
   - GitHub's website accepts at most 100 files per upload. The site is over that, so upload in batches (for example `images/` first, then everything else).
5. The free **GitHub Desktop** app is easier for repeat updates. Copy new files over the local copy and commit; deletions are tracked automatically.
6. Keep **Enforce HTTPS** on in the repo's Pages settings.

---

## 7. Links used on the site

- LinkedIn: https://www.linkedin.com/in/archie-forrest-55804026b/
- Instagram: https://www.instagram.com/archieforrest_/
- Position: https://www.instagram.com/positionclimbing/ · https://positionclimbing.com/password (the password page is intentional; leave it)
- Oliver Pond: https://www.instagram.com/oliverpondny/ · https://oliverpond.com
- MTN Figma prototype: set in `FIGMA_URL`

---

## 8. Status and to-do list (as of December 1, 2026)

| Project | Status |
|---|---|
| Position | ✅ Done (photos, posters, sewing video, links) |
| Powder to Purpose | ✅ Done (including 3D model) |
| Ultralight Done Right | ✅ Done (final pack, storytelling, concepts, patterning, zine + tech pack) |
| MTN Project App Redesign | ✅ Done (mockups, Figma, timeline, competitive analysis, personas, testing) |
| Oliver Pond Denim | ✅ Done |
| What Does It Mean to Sit? | ✅ Done, but **hidden from the home grid** (page still live by direct link) |
| Kitchen Timer Redesign | ✅ Done (final rendering, in-hand sketch, original timer, ideation, refinement) |

**Other open items**
- [ ] Delete the stale files listed in section 6
