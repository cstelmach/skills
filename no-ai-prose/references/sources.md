# Sources

For people who change this skill. Writing or checking a text does not need this file.

The wording is original. The ideas draw on these works, all read on 2026-12-17:

| Source | Used for |
|---|---|
| [Humanizer 5.0.0](https://github.com/blader/humanizer) (MIT) | structure patterns, protection of facts and voice |
| [stop-slop](https://github.com/hardikpandya/stop-slop) (MIT), [slopbeth](https://github.com/ehmo/slopkit) (MIT), [slop-sweep](https://github.com/xlambert/slop-sweep) | stock phrases, acting things, the advice not to swap one formula for another |
| [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) | stock words, vague authority, chat leftovers |
| [Graphite, AI Tells: Opus 5.5 update](https://graphite.io/research/ai-tells-opus-5-5-update) | importance flags and contrasts of current models. Graphite is a marketing company |
| [Clark, Martin and Mahowald 2026](https://arxiv.org/abs/2610.29162) | acting things and shorthand, with two of their examples |
| [Rana 2026](https://arxiv.org/abs/2601.08070) | why each pattern stands next to its replacement: naming a forbidden word can prompt a model to use it (measured on one 7B model) |

## Adding a pattern

Word habits change with each model generation, sentence habits last longer. A new pattern with fixed wording needs
a row in `SKILL.md`, a rule in `scripts/check_prose.py` and a sample in `scripts/test_check_prose.py`. The tests fail
when names or levels differ:

```bash
cd no-ai-prose/scripts && python3 -m pytest test_check_prose.py
```
