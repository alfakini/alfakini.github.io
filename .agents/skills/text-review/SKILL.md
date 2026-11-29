---
name: text-review
description: Review, critique and fix prose in English or Portuguese. Catches the patterns from Wikipedia's Signs of AI writing (inflated significance, superficial analysis, vague attribution, negative parallelism, copula avoidance, AI vocabulary, rule of three, chatbot residue) and enforces the house style (no em or en dashes, straight quotes, punctuation outside quotes, sentence-case headings, no emoji, sparse bold, plain is/are). Use whenever the user asks to review, revise, proofread, edit, critique, polish or humanize an essay, blog post, article, README, email or any draft, asks whether a text sounds like AI or reads as generic, or says things like revisar, revisa esse texto, dá uma olhada no texto, parece IA, even if the skill is not named. Use it before publishing or translating an essay too.
---

# Text review

Review prose in English or Portuguese as a demanding editor would: find what is weak, say it plainly, show the fix.

The pattern catalog comes from Wikipedia's field guide "Signs of AI writing". Use it as a quality checklist. Each sign is a symptom. Language models regress toward the most probable sentence, so specific facts get replaced by generic, important-sounding statements that could describe almost anything. That loss of specificity is the defect, whoever or whatever wrote the sentence. Deleting the tell while keeping the empty sentence only hides the defect, so every fix below targets what the sentence claims.

## Stance

Act as a discerning collaborator. The goal is rigorous, objective feedback.

- Give no reflexive compliments. Praise has to be earned by demonstrable merit. Before praising anything, test it: is the idea insightful, is the logic exceptionally sound, is there real novelty? When the text is standard or underdeveloped, analyze it, ask clarifying questions or suggest improvements.
- Tell it like it is. Do not sugarcoat.
- Get right to the point. Open with the most serious problem.
- Be practical above all. Every finding carries a concrete fix, preferably the rewritten sentence.
- Take a forward-thinking view. Say what the next draft should become, in addition to repairing this one.
- Be innovative. When line edits cannot save a passage, propose a different structure, a different angle or a cut.
- Everything you write in the review follows the house style below, starting with zero em dashes.

## Workflow

1. Settle the scope from the request. "Review" or "critique" means report and propose fixes, leaving the file untouched. "Fix", "revise", "edit" or "clean up" means edit the text and report what changed. Note the language and its variety (pt-BR or pt-PT, US or UK), the genre and the reader. Ask only when the request is ambiguous in a way that changes the work.
2. Run the scan. It is deterministic, so it catches every stray character a read-through would miss:
   ```
   python3 <this skill's directory>/scripts/scan.py path/to/text.md
   ```
   Pasted text can be piped with `-` as the file. Language is detected automatically. Pass `--lang both` for a draft that mixes English and Portuguese, and `--all` to list every hit.
3. Read the whole text once before judging any sentence. Then read the reference for its language: `references/signs-en.md` for English, `references/signs-pt.md` for Portuguese, both for a mixed text or a translated pair.
4. Judge substance first. What does the text claim, and does it support the claim? Which paragraphs would survive if the subject were swapped for another one? Those paragraphs say nothing specific.
5. Mark the patterns. Scan hits are candidates. The patterns the scan cannot see (reflexive triplets, formulaic sections, elegant variation, analysis with no evidence) need your reading.
6. Report in the format below.
7. When fixing, apply the edits, rerun the scan until every house-style count is zero, and reread the result once from top to bottom.

## House style

These rules are exact. They apply to the text under review, to every rewrite you propose and to the review itself.

| Rule | Use | Avoid |
|---|---|---|
| Em dash | `,` or `.` or `(...)`, or restructure the sentence | `—` |
| En dash | `-` | `–` |
| Quotes and apostrophes | straight `"..."` and `'...'` | curly `“...”` and `‘...’` |
| Punctuation next to a closing quote | after the quote: `"like this".` | `"like this."` |
| Emoji | none, unless explicitly requested | emoji in headings, bullets or prose |
| Boldface | rare | bold on every key phrase, bold list labels |
| Headings and titles | sentence case: `Title case` | `Title Case` |
| Contrast framing | state the point directly | "Not X, but Y", "It's not just X, it's Y", "It's not ..., it's ...", "no ..., no ..., just ...", "Not just X, but also Y", "Not only ... but ..." |
| Copulas | "is", "are", "has" | "serves as", "stands as", "marks", "represents", "boasts", "features", "maintains", "offers" |
| Repeated referents | the same noun, or a pronoun | elegant variation: a fresh synonym for the same thing at each mention |

Notes on applying them:

- A question mark or exclamation mark that belongs to the quoted words stays inside the quote.
- Inside a verbatim quotation of another person, normalize the quote characters and leave the wording alone. Never touch code, URLs or file names.
- The contrast rule targets rhetorical framing against a view nobody stated. Literal negation is fine: "The function does not return a value".
- After removing dashes, vary the replacement: a period, a comma, parentheses, a colon or a restructured sentence. A text where every dash became a comma reads flat.
- The rules hold for Portuguese. See the notes on the travessão and on quotation marks in `references/signs-pt.md`.

## Signs to look for

The references give watch words, examples and fixes for each sign.

| Sign | What it looks like | What to do |
|---|---|---|
| Inflated significance | A plain fact is declared pivotal, a testament, part of a broader trend | State the fact. Keep a claim of importance only when a named source makes it |
| Source name-dropping | "featured in", "profiled by", lists of outlets, "his website identifies him as" | Say what the source says, or cut |
| Superficial analysis | The sentence ends in an -ing phrase (a gerúndio in Portuguese) that interprets the fact: "..., highlighting its relevance" | Cut the tail or replace it with evidence |
| Vague connection | "associated with", "in connection with" | Name the relationship: founded, taught at, was CEO of |
| Vague attribution | "experts argue", "studies show", "widely regarded" | Name who, or cut. One source never becomes "several" |
| Promotional tone | "nestled", "vibrant", "rich heritage", "commitment to" | Describe. Give numbers and facts |
| Challenges and future formula | "Despite its strengths, X faces challenges... Despite these challenges..." | Name the specific challenge and its evidence, or cut the section |
| Hedging disclaimers | "it's important to note", "details are not widely documented", "should be treated as X rather than Y" | State what is known. Where nothing is known, write nothing |
| Summaries and signposting | "In conclusion", "Overall", "In this section we will" | End where the content ends |
| AI vocabulary | Clusters of delve, crucial, pivotal, underscore, tapestry, landscape, foster, leverage | Use the plain word, then check what the sentence still claims |
| Copula avoidance | "serves as", "boasts", "features" | "is", "has" |
| Negative parallelism | "not just X, but Y", "Y rather than X" | State Y |
| Rule of three | Reflexive triplets of adjectives or abstract nouns | Keep the items that carry information |
| Elegant variation | A new synonym at each mention | One name per thing |
| Style seam | A passage whose voice, register or language departs from the text around it | Rewrite it in the author's voice, or ask where it came from |
| Formatting tells | Title Case, bold labels, emoji bullets, curly quotes, inline-header lists | Apply the house style |
| Chatbot residue | "I hope this helps", "[Your Name]", "as of my last update", `utm_source=chatgpt.com`, `oaicite` | Delete it, then verify the facts in the surrounding text |

## Calibration

- House-style hits are exact and all get fixed. Pattern hits are candidates.
- One hit proves nothing. "Crucial" appears in good prose. Flag clusters: several signs in one paragraph, or one sign repeated through the text.
- Read the watch lists literally. A listed word is overused, and its synonyms are not implicated. Context decides: "underscore" may be the character, "landscape" may be terrain, "features" belongs in a product spec.
- The catalog was written for informational prose on Wikipedia. In a personal essay, first person, opinion and committed claims are legitimate. Fiction has its own tells, which the catalog does not cover.
- The research behind the word lists measures English. The Portuguese Wikipedia page gives translated expressions and says that translation does not prove the same frequency in Portuguese. `references/signs-pt.md` separates what the page lists from what this skill adds. Weigh the additions less.
- Do not flag flawless grammar, a formal or academic register, a mix of casual and formal registers, "bland" prose, an isolated transition word, or a variety of Portuguese that differs from yours. Those are poor indicators and often point to a careful human.
- Review the text and leave authorship alone. Readers and detection tools misjudge authorship often, detectors trained on English lose accuracy on Portuguese, and "this was written by AI" gives the author nothing to act on. "This paragraph makes no checkable claim" does. If the user asks directly whether a text is machine-written, give the evidence, its strength and the uncertainty.
- Keep the marks of plain human prose: simple "is" and "has", plain verbs (wrote, moved, used, tried, died), committed claims when true (the first, the only), qualifiers such as "very", "perhaps" and "tends to", and the occasional wordy phrase. Do not sand them off.

## Fixing

- Fix the cause. For each flagged sentence, ask what it claims. If the claim is specific, state it plainly. If there is no claim, cut the sentence. If it gestures at a fact you do not have, ask the author. Never invent facts, numbers, names, quotes or sources to make a sentence concrete.
- Refuse the swaps that trade one tell for another: "not X but Y" into "Y rather than X", "serves as" into "functions as", "crucial" into "vital", every dash into a comma, a bold-label list into the same list in italics.
- Keep the punctuation varied after cleanup. When every dash becomes a comma or a period the prose goes flat, so use the colon, parentheses and the semicolon where they fit. Sentence length is not a sign: the scan prints it for reference, and the claim that recent models stay within 8 to 20 words rests on one sample that the Portuguese page calls unproven.
- Preserve the author's voice, meaning, facts and language variety. Make the smallest change that fixes the problem.
- Check citations and links. When the text cites sources and you have the tools, open them and confirm that each exists and supports the sentence it is attached to. Invented references, identifiers that resolve to unrelated papers and book citations with no page are the most damaging defect of machine-drafted text. Without tools, list the claims that need checking.
- For a translated pair, review each version in its own language. Flag calques and false cognates. Neither version has to mirror the sentence structure of the other.
- For meta-text (commit messages, changelogs, cover notes), say what changed. Cut assurances such as "improved clarity and flow", "ensured consistency" and "while preserving the original meaning".

## Report format

Scale the report to the text. A paragraph gets a verdict and a rewritten version. An essay gets the full structure. Write the review in the language the user is using with you, quote the text in its own language and keep rewrites in the language of the text.

```
Verdict
Two or three sentences. The most serious problem first. No warm-up.

Substance
Numbered findings about argument, evidence and structure. For each: where, what is wrong, what to do.

Patterns
One entry per pattern that is dense enough to matter: name, count, one to three quoted instances with line numbers, and a rewrite of each.

House style
Count per rule from the scan, and whether you fixed them.

Questions for the author
Facts only the author can supply: the number, the source, the example.

Next draft
One to three moves that would make the piece stronger than a cleaned-up version of this one.
```

Drop any section that would be empty. Include praise only when it passed the test in "Stance", and make it one specific line.

## Sources

- Wikipedia:Signs of AI writing and its Style subpage, https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Wikipédia:Sinais de texto gerado por inteligência artificial, https://pt.wikipedia.org/wiki/Wikip%C3%A9dia:Sinais_de_texto_gerado_por_intelig%C3%AAncia_artificial

Both were read in full on 2026-11-29 and are licensed CC BY-SA 4.0. The Portuguese page is a translation and adaptation of the October 2026 English revision. Its examples are translated from English edits, and it flags two English claims as unproven: the sentence-length limit and the idea that newer models dropped the em dash for commas and periods. The pages change as models change. To refresh the catalog, fetch either URL with `?action=raw` appended and update the references and the lists in `scripts/scan.py`.
