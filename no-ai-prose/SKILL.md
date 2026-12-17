---
name: no-ai-prose
description: >-
  Write and check English prose so it is free of typical AI writing patterns. Use it whenever you write or
  edit English text that people will read (README, docs, report, email, application, abstract, post, web
  copy), even when nobody mentions AI, and for requests such as "remove the AI patterns", "this sounds like
  ChatGPT", "humanize this" or "de-slop this". You read a short list of patterns before writing, then check
  the finished text against it with a small script and one reread. Not for chat replies, code, or notes
  between agents (specs, progress logs).
---

# No AI prose

AI prose tires readers because it takes the most likely phrase over the one this reader needs. Read the list,
write, then check the text against the list. Do not skip the check: writers miss their own habits while writing.

## 1. Before you write

Settle who reads the text and what they should know or do afterwards. Put what they need most first, usually
the result, the request or what the thing is for. Then give them everything they need to act: when to use it,
the reason for a change, the link, the date, the next step. A text without patterns that leaves the reader
with open questions has failed too.

Read both tables below. Then write the way you would explain it to that person face to face: whole
sentences, common words, the real number, name or example. Keep the tone the occasion asks for: a thank-you
thanks people directly, an announcement may sound proud, a complaint may be angry. Take every detail from the
source or from the person, and never invent one. When one is missing, ask, or name the gap when you hand over.

## 2. The patterns

### Never: fix every one

| Pattern | Looks like | Write instead |
|---|---|---|
| em dash | `—`, or ` – `, `--` and ` - ` used as a pause | a full stop, a comma, brackets, or a colon before an explanation |
| semicolon | two sentences joined by `;` | two sentences, or a comma with "and", "but" or "because" |
| chat leftover | `Great question!`, `I hope this helps`, `as of my last update`, `[Your Name]`, `utm_source=chatgpt.com` | nothing, or the real detail from the source |
| run-up | `Here's the thing`, `Let's dive in`, `It's worth noting that`, `We're excited to announce` | the point itself, as the first words |
| importance flag | `This matters because`, `Why X matters`, `What matters most` | the consequence: what happens, to whom, how much |
| empty closer | `In conclusion`, `Ultimately,`, `That's the real win`, `The future looks bright`, a last line that repeats the paragraph | stop after the last new fact |

### Avoid: keep one only if you can name what the reader would lose without it

"It sounds better" names nothing. The rows marked * have no fixed wording, so only your reread finds them.

| Pattern | Looks like | Write instead |
|---|---|---|
| empty contrast | `not just X but Y`, `It isn't X. It's Y.`, `more than a X`, `rather than simply`, `X, not Y`, `no X and no Y, just Z` | only the half that is true. Keep the contrast when the reader really believes the other half |
| phantom objection | `To be clear`, `Some might say`, `A tempting approach would be` | the claim alone, or the objection with the name of who raised it |
| forced triad * | `fast, simple and reliable`, three examples where one explains it | as many items as there are |
| dramatic fragment | `The catch?`, `No setup. No config.`, a row of very short sentences | one full sentence that links the facts |
| repeated shape * | every paragraph runs claim, example, lesson, or neighbouring sentences open alike | merge two, reorder one, let one end on its fact |
| -ing rider | `, highlighting the need for`, `, ensuring that` | cut it, or a new sentence that says who does what |
| deep saying | `at its core`, `the real question is`, `adds another layer`, `the backbone of` | the plain claim behind the image |
| inflation | `pivotal`, `seamless`, `powerful`, `game-changing`, `plays a key role`, `looking ahead` | the measured or observed effect |
| stock word | `delve`, `leverage`, `crucial`, `robust`, `comprehensive`, `dependable`, `meaningful`, `quietly`, `Additionally` | the everyday word. Keep literal and technical uses |
| dodged is | `serves as a`, `stands as a`, `boasts`, `represents a` | "is" or "has" |
| vague authority | `experts agree`, `studies show`, `is widely regarded as` | the source and what it found. Without a source, ask, or cut the whole claim and say so. Never leave it as a bare fact |
| stacked hedge | `could potentially`, `it might be argued that` | one hedge that fits the real doubt |
| shifting name * | `the tool`, then `the platform`, then `the solution` for one thing | one name, repeated |
| acting thing | `the parser swallows the error`, `the data tells a story`, `the decision emerged` | who or what does it, with a literal verb |
| shorthand * | stacked nouns (`reader-patience budget`), nouns as verbs (`footnote it`), labels you made up, dropped articles | the words you would say aloud, with a new term explained once |
| decoration | a bold label on every bullet, emoji, Title Case Headings, a heading repeated in its first sentence, bullets or tables for two facts | sentences, with lists only for items people scan or follow |
| text about itself | `This document explains`, `as mentioned above`, `the table below`, what the text said before it was edited | the subject |

## 3. After you write

1. Run the script, with the path to this skill's folder. Without a file, pipe the text in.

   ```bash
   python3 <skill folder>/scripts/check_prose.py FILE
   ```

   It prints line, level, pattern and the matched words. It skips code, links, citations and quoted words.
2. Reread the whole text once as its reader, for the rows marked *, for patterns the script missed, and for
   anything you would still have to ask.
3. Rewrite the sentence around its point. Swapping in a synonym, a colon for each dash or a string of short
   sentences for each semicolon only plants the next pattern.
4. If there was a source or an earlier version, compare the two. No fact, number, name, quote, condition or
   doubt may be added, lost or made stronger. "May reduce" stays "may reduce", and a correlation stays one.
   When a rule and the meaning collide, the meaning wins.
5. Run the script again and reread the changed passages. Then stop. No `NEVER` finding may remain except in
   what the next section protects, and each `AVOID` finding you keep needs its reason.

## What stays as it is

- Quotations, titles, names, code, commands, paths, citations and legal wording, also in quoted blocks, which
  the script does not skip.
- Semicolons between items in brackets, or in a list whose items contain commas.
- Passages that discuss a pattern instead of using it.
- A person's own voice. Their writing sample or style guide beats both tables. In a text a person wrote,
  change only the passages with a pattern. Odd details, humour and mixed feelings are not patterns.

## What you hand over

- If you wrote the text, hand it over with no remark about this check inside it. Name missing details beside it.
- If the text already existed, edit the named file directly, or return the finished text if it was pasted. Add
  a few lines on what changed and what you kept on purpose.
- If only a check was asked for, list the findings with line, pattern and a suggested wording. Change nothing.

The phrase lists are English. In another language use the patterns by their meaning, and say that the
wording lists did not apply. A clean result says the listed patterns are gone. It says nothing about who
wrote the text, what a detector would report, or whether a watermark is present.

## Example

Before:

> `We're excited to announce a seamless new export. It's not just faster, it's a game-changer for your team; large files now finish in 11 minutes instead of 14, highlighting our commitment to performance.`

After:

> The new export finishes large files in 11 minutes. It used to take 14.
