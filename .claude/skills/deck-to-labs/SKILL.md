---
name: deck-to-labs
description: Turn a teacher's PowerPoint deck into interactive labs and publish them on GitHub Pages. Use whenever a .pptx is supplied, or a new lab, animation, simulation or 3D model is asked for.
---

# Deck to labs

Go from the deck to a live link without stopping for approval. The checks below stand in for the teacher's review, so do not skip one. Stop and ask only if the deck is unreadable or publishing it would expose something private.

## 1. Read the deck
Run `python3 -I scripts/read_deck.py deck.pptx`, and look at rendered slides for diagrams. Note:
- the level, exam board and the notation used
- worked examples, which become test cases
- the mistakes named in speaker notes, which become feedback in the lab
- homework and its answers, which must not appear in any example, question or test
- every person and school named, to pass to `check-public.mjs`

If an answer in the deck looks wrong, work it out separately and tell the teacher. Do not copy the error.

## 2. Choose the labs
Pick two or three concepts per deck where changing something teaches more than reading about it. Check `labs.json` first, and extend an existing lab before making a similar one. For each, write one line: the variable, what visibly changes, and the mistake it exposes. A lab that only calculates an answer is not enough.

Use 3D only where shape or space matters. Otherwise 2D is clearer and runs better on cheap laptops.

## 3. Build
Copy the shape of the closest lab in `labs/`.
- Put the maths or science in `model.js`, and test it in `tests/models.test.mjs` against the deck's worked examples and at both ends of every range.
- Let students predict before they see the answer: keep answers in `working`, or behind a button.
- Write three or four questions with new numbers. Give each a `trap` for every likely mistake, saying what went wrong.
- Work out every answer and trap value again, separately from the code.
- Where a model is simplified, say so in the lab.
- Add the lab to `labs.json`.

## 4. Check
Run these side by side where you can, and fix every failure:
1. `npm test`
2. `node tests/browser.mjs --shots /tmp/shots`
3. `node tests/browser.mjs --covers --only <new slugs>`
4. `node scripts/check-public.mjs <every name from step 1>`

Then look at the screenshots, including part-way through each animation and at the extremes. The tests cannot see a wrong diagram. Ask of each picture: would a subject teacher object? Check apparatus is set up properly, colours match their names, labels do not overlap, and nothing sits outside its frame.

## 5. Publish
Commit without any attribution, and push to `main`. GitHub then runs a job named "pages build and deployment". Wait for it to finish for your commit:

```
gh api "repos/{owner}/{repo}/actions/runs?head_sha=$(git rev-parse HEAD)" --jq '.workflow_runs[] | [.name, .status, .conclusion] | @tsv'
```

No run at all means Pages is off or the repository is private. Only the teacher can change those, under Settings. Cloud sessions cannot read the Pages settings themselves.

If the site can be reached, run `node tests/browser.mjs --base <site address>` against it. Do not say a lab is live until the job has succeeded or this test has passed.

## 6. Report
Give the teacher, in this order:
1. The link to each new lab.
2. Anything to check before using it in class: simplifications, doubtful science, and mistakes found in the deck.
3. Concepts in the deck that did not get a lab, with the best one to do next.
