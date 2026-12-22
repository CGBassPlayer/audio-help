---
name: write-guide
description: Write, review or fix a console how-to guide under content/<console>/ (M32, SQ, WING). Use whenever a guide is created or edited, or the user asks to check, audit, fact-check or validate guides, add missing control tooltip links, or confirm steps against the manual. Covers linking physical controls to the tooltips, checking every step against the console's official manual, and reporting what could not be verified. Use it even if the user only says "draft an article on X" or "review this guide".
---

# Writing and reviewing console guides

A guide is read on a phone, standing at a desk, usually mid-show. Two things make it trustworthy: every physical control is a tooltip link that shows the reader where it is, and every step has been checked against the manual or is openly marked as unchecked. Nothing here is verified on hardware, so say that rather than let a guess read like fact.

Two modes, same steps: **new guide** (research, draft, then steps 3-6) and **review** (an existing guide: steps 3-6, fixing as you go).

## 1. Get the manual

Official links are in `content/<console>/_index.md`. Download each PDF into its own new directory in the scratchpad, never run anything from that directory, and extract text with `pdftotext` (add `-layout` for tables, omit it for two-column pages or the columns interleave). If a host won't resolve or returns 403, look for the same PDF on the manufacturer's site or a retailer, and say which copy you used. Record the manual's name, version/firmware and date: the guides are read on newer firmware than most manuals cover, so a version gap is itself a caveat (`/m32/adding-a-press-feed/` shows how v4 is flagged). If you cannot get the manual, do not write steps from memory as fact: mark every step unverified.

## 2. Draft (new guide only)

- Mirror an existing guide for the console. Numbered steps, one action each, `> [!NOTE]` / `> [!WARNING]` / `> [!TIP]` callouts, names as printed on the console in backticks.
- Frontmatter: `title`, `draft: true`, `complexity`, `tags`, `keywords`. The allowed values live in `tests/e2e/test_frontmatter.py`; read it instead of guessing. Keep `draft: true` until someone has checked it on hardware.
- Do not invent button names, tabs or menu paths. If the manual doesn't say, either leave the step out or keep it and flag it in step 5.

## 3. Link the controls

Link a control when the reader has to find it on the surface: buttons, knobs, encoders, faders, banks, jacks and ports. Do not link on-screen tabs, touch buttons or menu items (`Patch`, `Mix Outs`). The same word can be both (`Setup` is a key and also a screen), so decide from the step.

1. List the console's controls: `python3 -I .claude/skills/write-guide/scripts/check_controls.py --list <console>` prints `id` and name.
2. Link every mention, not only the first, like the existing guides: ``[`ROUTING`](/m32/controls/#routing)``.
3. Run `python3 -I .claude/skills/write-guide/scripts/check_controls.py content/<console>/<guide>.md`. It exits 1 on an unknown id, and lists unlinked backticked names and "encoder N" mentions as candidates. It does not read unbackticked prose ("the main fader"), so compare the `--list` output against the steps yourself.
4. If a control has no entry in `data/<console>/controls.yaml`, leave it as plain text and report it. Add a data entry only when the manual states where the control is.
5. A console with no `data/<console>/controls.yaml` yet (WING) has nothing to link to. Say so in the report. The link renderer (`layouts/_markup/render-link.html`) only knows the consoles named in its regex, so adding control data for a new console also means adding it there.

Hugo only validates control ids on pages it renders and skips drafts, so a broken id in a draft passes the normal build. Build with drafts to prove it: `docker compose run --rm hugo --buildDrafts --destination /tmp/draft-out`.

## 4. Validate every step against the manual

Take each step and find the passage that supports it: the control, the screen or tab, the menu path, the option names, and any numbers (ranges, defaults, limits). Check three things separately, because guides fail on each:

- The control or menu named in the step exists, spelled as the manual spells it.
- The order of steps would actually work (a mode set before it is used, confirmation presses not skipped).
- The claim is stated, not inferred. A path pieced together from two sections, or from what the manual shows only in a screenshot, is not verified.

Fix steps the manual contradicts. Keep steps the manual simply doesn't cover, but flag them.

## 5. Flag what you could not verify

Record each unconfirmed step in the guide's frontmatter so the next reviewer sees it, as a YAML list of short strings naming the step and why:

```yaml
unverified:
  - "Step 3: tab name not shown in the manual text, only in a screenshot"
  - "Step 6: v4 screen flow, manual covers v3"
```

Frontmatter is stripped from the page, but not from the repo, so readers never see the list. Don't use HTML comments for this: the site serves each guide's raw source as Markdown, so comments would leak. When a flagged step gets confirmed (on hardware or in a newer manual), remove its line.

## 6. Report back

Finish with a short report to the user, not buried in the diff:

- Manual used (name, version, date) and how it was obtained.
- Per guide: steps verified, with the manual section or page; steps flagged unverified, and why; controls left unlinked and why.
- Anything the manual contradicted that you changed.
- Build result with drafts, and the e2e result (`./e2e.sh`).

Be plain about gaps. A report that says "all verified" when it was a partial read is worse than none.
