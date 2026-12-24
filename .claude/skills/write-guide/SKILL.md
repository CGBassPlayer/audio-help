---
name: write-guide
description: Write, review or fix a console how-to guide under content/<console>/ (M32, SQ, WING). Use whenever a guide is created or edited, or the user asks to check, audit, fact-check or validate guides, add missing control tooltip links, improve search keywords, or confirm steps against the manual. Covers linking physical controls to the tooltips, checking every step against the console's official manual and its latest major firmware, and reporting what could not be verified. Use it even if the user only says "draft an article on X" or "review this guide".
---

# Writing and reviewing console guides

A guide is read on a phone, standing at a desk, usually mid-show. Two things make it trustworthy: every physical control is a tooltip link that shows the reader where it is, and every step has been checked against the manual or is openly marked as unchecked. Nothing here is verified on hardware, so say that rather than let a guess read like fact.

Two modes, same steps: **new guide** (all steps) and **review** (an existing guide: step 1, the search keywords in step 2, then steps 3-7, fixing as you go).

## 1. Get the latest firmware version and the manual

**Write for the latest major firmware only.** Look up the current version on the manufacturer's product or download page before drafting; don't go from memory. Then compare it with the version the manual covers. Someone at a desk follows the steps in front of them, so steps from old firmware send them to screens that are no longer there.

If the manual covers an older major version, or doesn't say which one:

1. Look online for the current way to do it: a newer manual, the manufacturer's release notes and support pages first, then recent videos or forum posts that name the firmware version.
2. If an official source for the current version covers the step, use it. It counts as verified against that source.
3. If only an unofficial source covers it, use the current steps, but list them in `unverified:` with the source's URL.
4. If nothing covers it, list the step in `unverified:` as coming from an outdated manual (step 5). If that would be most of the guide, don't write the guide. Report the topic and what you searched instead.

Keep old firmware out of the guide itself: no steps for older versions, and no callouts such as "written from the older manual" or "on v3, do this instead". If the version matters to the reader, name the current one (`> This guide assumes the v4 firmware.`). When reviewing, bring an old-firmware guide up to date or flag it, and remove those callouts.

### The manual

Official links are in `content/<console>/_index.md`. Download each PDF into its own new directory in the scratchpad, never run anything from that directory, and extract text with `pdftotext` (add `-layout` for tables, omit it for two-column pages or the columns interleave). If a host won't resolve or returns 403, look for the same PDF on the manufacturer's site or a retailer, and say which copy you used. Record the manual's name, firmware version and date. If you cannot get the manual, do not write steps from memory as fact: mark every step unverified.

## 2. Draft (new guide only)

- Mirror an existing guide for the console. Numbered steps, one action each, `> [!NOTE]` / `> [!WARNING]` / `> [!TIP]` callouts, names as printed on the console in backticks.
- Frontmatter: `title`, `draft: true`, `complexity`, `tags`, `keywords`. The allowed values live in `tests/e2e/test_frontmatter.py`; read it instead of guessing. Put the tag for the main subject first; it counts most when picking related guides. Keep `draft: true` until someone has checked it on hardware.
- Write only what the reader needs to do the task: steps, warnings, and what must be true first. No jokes, stories, opinions, product trivia or reasons they might want the feature. Name a section after what it does (`Using a Matrix`), not how hard it is (`The Complicated Way`). When reviewing, cut these.
- Do not invent button names, tabs or menu paths. If the manual doesn't say, either leave the step out or keep it and flag it in step 5.

### Search keywords

Console pages have a search box that matches a guide's title, `keywords` and tags, but not its text. Someone who doesn't know the console's name for a thing can only find the guide if `keywords` has the words they would type. Think through each of these and keep what fits, usually 5 to 10 words or short phrases:

- The problem, as they would say it mid-show: `"can't hear myself"`, `no sound`, `faders not working`.
- The goal in plain words: `talk to band`, `mute all`, `record show`.
- Other names for the same thing: slang, abbreviations, and what other brands call it (`vca` for a DCA, `submix` for a subgroup, `snapshot` for a scene).
- The gear or place involved: `wedge`, `flash drive`, `press box`, `ipad`.

Skip words already in the title or tags, misspellings (search handles typos), and anything the guide doesn't help with, since a wrong match costs the reader time. If the same guide exists for another console, start from its keywords and change the ones that are specific to that console.

Keep the list on one line, with no commas inside a phrase, and quote phrases that contain an apostrophe. Then try three or four likely searches on the console's page in the preview (`docker compose up`, which includes drafts). The guide should come up first or close to it. If another guide wins, check whether that one is really the better answer before adding words.

## 3. Link the controls

Link a control when the reader has to find it on the surface: buttons, knobs, encoders, faders, banks, jacks and ports. Do not link on-screen tabs, touch buttons or menu items (`Patch`, `Mix Outs`). The same word can be both (`Setup` is a key and also a screen), so decide from the step.

1. List the console's controls: `python3 -I .claude/skills/write-guide/scripts/check_controls.py --list <console>` prints `id` and name.
2. Link every mention, not only the first, like the existing guides: ``[`ROUTING`](/m32/controls/#routing)``.
3. Run `python3 -I .claude/skills/write-guide/scripts/check_controls.py content/<console>/<guide>.md`. It exits 1 on an unknown id, and lists unlinked backticked names and "encoder N" mentions as candidates. It does not read unbackticked prose ("the main fader"), so compare the `--list` output against the steps yourself.
4. If a control has no entry in `data/<console>/controls.yaml`, leave it as plain text and report it. Add a data entry only when the manual states where the control is.
5. A console with no `data/<console>/controls.yaml` has nothing to link to. Say so in the report. The link renderer (`layouts/_markup/render-link.html`) only knows the consoles named in its regex, so adding control data for a new console also means adding it there.

Hugo only validates control ids on pages it renders and skips drafts, so a broken id in a draft passes the normal build. Build with drafts to prove it: `docker compose run --rm hugo --buildDrafts --destination /tmp/draft-out`.

## 4. Validate every step against the manual

Take each step and find the passage that supports it: the control, the screen or tab, the menu path, the option names, and any numbers (ranges, defaults, limits). Check four things separately, because guides fail on each:

- The control or menu named in the step exists, spelled as the manual spells it.
- The order of steps would actually work (a mode set before it is used, confirmation presses not skipped).
- The source covers the latest major firmware. A match in an outdated manual is not verification.
- The claim is stated, not inferred. A path pieced together from two sections, or from what the manual shows only in a screenshot, is not verified.

Fix steps the manual contradicts. Keep steps the manual simply doesn't cover, but flag them.

## 5. Flag what you could not verify

Record each unconfirmed step in the guide's frontmatter so the next reviewer sees it, as a YAML list of short strings naming the step and why:

```yaml
unverified:
  - "Step 3: tab name not shown in the manual text, only in a screenshot"
  - "Step 6: manual covers v3, nothing found online for v4"
  - "Step 7: v4 steps from an unofficial source, https://example.com/post"
```

Frontmatter is stripped from the page, but not from the repo, so readers never see the list. Don't use HTML comments for this: the site serves each guide's raw source as Markdown, so comments would leak. When a flagged step gets confirmed (on hardware or in a newer manual), remove its line.

## 6. Record what it was checked against

Add `validated_against` to the guide's frontmatter, so it is easy to see which guides need another look when new firmware comes out:

```yaml
validated_against: "1.6.0"
```

- It is the firmware version your source covers, not the newest one available. A guide checked against the 1.6.0 manual says `"1.6.0"` even if 1.6.4 is out. With several sources, use the oldest version among them. Keep the quotes, or YAML reads `4.10` as `4.1`.
- It covers every step that is not listed in `unverified:`. If nothing could be checked against the latest major firmware, leave it out, and remove an old one. A missing field means "never checked on current firmware".

Find what needs rechecking, then compare it with the latest version from step 1. Recheck a guide when there is a new major version (for the SQ, the first two digits, such as 1.5 to 1.6) or when the release notes mention a screen it uses:

```sh
grep -H "^validated_against" content/<console>/*.md   # checked, with version
grep -L "^validated_against" content/<console>/*.md   # never checked (ignore _index.md and controls.md)
```

## 7. Report back

Finish with a short report to the user, not buried in the diff:

- Latest major firmware and where you found it. Manual used (name, firmware version, date) and how it was obtained. Any online sources used, with links.
- Per guide: steps verified, with the manual section or page; steps flagged unverified, and why; controls left unlinked and why.
- `validated_against` per guide, and which guides don't have it.
- Keywords added or removed, and the searches you tried.
- Anything the manual contradicted that you changed.
- Build result with drafts, and the e2e result (`./e2e.sh`).

Be plain about gaps. A report that says "all verified" when it was a partial read is worse than none.
