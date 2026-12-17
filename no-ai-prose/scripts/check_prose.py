#!/usr/bin/env python3
"""List AI writing patterns in English prose, one line per finding.

Usage: check_prose.py FILE [FILE ...]     or pipe the text in:  ... | check_prose.py

Output: FILE:LINE  LEVEL  pattern  "matched text". The pattern names are those of SKILL.md, which
says what to write instead. Exit code 1 means a NEVER finding is left, 0 means none, 2 means a file
could not be read. Code, YAML metadata, URLs, maths, citations and text in double quotes are skipped.
Findings are places to look at: the script cannot judge meaning or see patterns without fixed wording.
"""
import re
import sys

NEVER, AVOID = "NEVER", "AVOID"
WORD = r"[\w'’-]+"

# (level, pattern name as in SKILL.md, regex). A space in a regex also matches a line break, \x20 does not.
RULES = [
    (NEVER, "em dash", r"[\u2014\u2015]|(?<=[\w)\"'’])\x20(?:\u2013|--?)\x20(?=[A-Za-z(\"'])|(?<=[A-Za-z])--(?=[A-Za-z])"),
    (NEVER, "semicolon", r";(?=\s|$)"),
    (NEVER, "chat leftover",
     r"\bgreat question\b|\bI hope this (?:helps|email finds|message finds)\b|\b(?:certainly|absolutely|of course|sure)!"
     r"|\byou[’']re absolutely right\b|\b(?:let me know if you(?:[’']d| would) like|would you like) me to (?:adjust|change|continue|elaborate|expand|refine|revise|rewrite)\b"
     r"|\bas an AI(?:,| (?:language )?model\b| assistant\b)|\bas of my (?:last|latest|knowledge)\b|\bknowledge cutoff\b|\bbased on (?:the )?available information\b"
     r"|\[(?:your|insert|company|recipient)\b[^\]\n]{0,30}\](?!\()"),
    (NEVER, "run-up",
     r"\bhere[’']s (?:the (?:thing|catch|kicker|problem)|why|what|where)\b|\blet[’']s (?:dive|explore|unpack|break (?:it|this|that) down|take a look)\b"
     r"|\b(?:it is|it[’']s) (?:worth|important to|crucial to|essential to) (?:not(?:e|ing)|mention(?:ing)?|remember(?:ing)?|understand(?:ing)?|highlight(?:ing)?|point(?:ing)? out|keep(?:ing)? in mind)\b"
     r"|\bworth noting\b|\bit should be noted\b|\bneedless to say\b|\bthe (?:truth|reality|thing) is(?:,| that\b)|\bmake no mistake\b"
     r"|(?:^|(?<=[.!?]\x20))think about it[.:]|\bwithout further ado\b|(?:^|(?<=[.!?]\x20))honestly[?,]"
     r"|\b(?:thrilled|excited|delighted|proud) to (?:announce|share|introduce|unveil|present)\b"),
    (NEVER, "importance flag",
     r"\b(?:this|which) (?:really |actually |also )?matters\b|(?:^|(?<=[.!?]\x20)|(?<=,\x20))that (?:really |actually |also )?matters\b|\bwhy (?:" + WORD + r" ){1,4}matters?\b|\bmatters (?:most|because|here)\b"),
    (NEVER, "empty closer",
     r"\bin (?:conclusion|summary),|\bto (?:sum up|summarize|summarise),|\ball in all\b|\bat the end of the day,|(?<=[.!?]\x20)ultimately,|^ultimately,"
     r"|\b(?:that|this)(?: is|[’']s) the (?:real )?(?:win|magic|power|beauty|payoff)(?=[.,:!]| of\b| here\b)|\blet that sink in\b|\bread that again\b"
     r"|\bthe future (?:looks|is) bright\b|\bexciting times\b|\bonly time will tell\b|\bpossibilities are endless\b|\bstep in the right direction\b"),
    (AVOID, "empty contrast",
     r"\bnot (?:just|only|merely|simply)\b|\b(?:rather than|instead of) (?:just|simply|merely)\b|(?:\b(?:is|are|was|were)|[’']s|[’']re) (?:much |far )?more than (?:just )?an?\b"
     r"|\b(?:is|are|was|were)(?:n[’']t| not)\b[^.!?\n]{1,60}[.,:] (?:it|they|this|that)(?:[’']s|[’']re| is| are| was| were)\b"
     r"|\bnot (?:an?|the|about|because|by|in|from|for)\b[^.!?]{1,50}\bbut\b|, not (?!only\b|necessarily\b|yet\b|least\b|even\b|all\b|always\b)" + WORD + r"(?: " + WORD + r")?"
     r"|\bno " + WORD + r"(?:,| and| or) no " + WORD + r",? (?:just|only)\b|\bless " + WORD + r"(?: " + WORD + r"){0,4}, more\b"),
    (AVOID, "phantom objection",
     r"\bto be clear\b|\bdon[’']t get me wrong\b|\b(?:some|you|one|critics) (?:might|may|could) (?:say|argue|think|wonder|ask|object|be (?:wondering|tempted))\b"
     r"|\bI[’']m not saying\b|\b(?:this|that)(?: is|[’']s) not to say\b|\ba tempting (?:approach|option|fix|solution)\b"),
    (AVOID, "dramatic fragment",
     r"(?:^|(?<=[.!?]\x20))the (?:catch|result|problem|twist|best part|kicker|upshot|takeaway|payoff|good news|bad news|reason|fix|answer)[?:]"
     r"|\bno " + WORD + r"(?: " + WORD + r")?[,.] no " + WORD + r"|\bfull stop\."),
    (AVOID, "-ing rider",
     r", (?:thereby |thus |further )?(?:highlighting|underscoring|emphasi[sz]ing|ensuring|reflecting|showcasing|demonstrating|fostering|symboli[sz]ing"
     r"|enabling|allowing|reinforcing|cementing|solidifying|empowering|paving|contributing to|making (?:it|them|this))\b"),
    (AVOID, "deep saying",
     r"\bat (?:its|their) core\b|\bat the heart of\b|\bthe real (?:question|value|story|power|challenge|issue)\b|\badds? another (?:layer|dimension)\b"
     r"|\bthe (?:currency|lifeblood|backbone|cornerstone|fabric) of\b|\bin essence\b|\bwhen it comes to\b|\bdouble-edged sword\b|\bfundamentally\b"),
    (AVOID, "inflation",
     r"\btestament to\b|\bpivotal\b|\bgame[-\x20]chang\w+|\bgroundbreaking\b|\bcutting-edge\b|\brevolutioni[sz]\w+|\btransformative\b|\bseamless\w*|\beffortless\w*"
     r"|\bworld-class\b|\bbreathtaking\b|\bnestled\b|\bvibrant\b|\bpowerful\b|\bempower\w*|\bsupercharge\w*|\bunlock\w* (?:the|new|your)\b|\belevat\w+ (?:the|your|our)\b"
     r"|\bplay(?:s|ed|ing)? an? (?:key|crucial|vital|central|important|pivotal|significant|critical) role\b|\bmark(?:s|ed) an? (?:major|significant|new|turning|important)\b"
     r"|\bparadigm shift\b|\bnext level\b|\blooking ahead\b|\bwhat comes next\b|\bin today[’']s\b|\bever-(?:evolving|changing|growing)\b"
     r"|\b(?:evolving|digital|competitive|broader|current) landscape\b|\b(?:implications|stakes|consequences) are (?:significant|profound|high|real|far-reaching)\b"),
    (AVOID, "stock word",
     r"\b(?:additionally|moreover|furthermore|notably|crucial\w*|vital|delv\w+|underscor\w+|showcas\w+|leverag\w+|foster\w*|garner\w*|bolster\w*|tapestry|realm"
     r"|intricate|intricac\w+|interplay|multifaceted|meticulous\w*|nuanced|comprehensive\w*|robust\w*|holistic\w*|dependable|thoughtful\w*|meaningful\w*"
     r"|steady(?![-\x20]state)|quietly|genuinely|truly|load-bearing|streamlin\w+|utili[sz]\w+|facilitat\w+|enhanc\w+|deep dive|myriad|plethora)\b"),
    (AVOID, "dodged is",
     r"\b(?:serv|stand|function|act|operat)(?:e?s|ed|ing)? as (?:an?|the)\b|\bboast(?:s|ed|ing)?\b|\brepresents? an?\b"),
    (AVOID, "vague authority",
     r"\b(?:experts|studies|researchers|critics|observers|analysts|research|industry reports|many people) (?:say|says|agree|argue|suggests?|shows?|believe|ha(?:s|ve) shown|indicates?)\b"
     r"|\b(?:it is|it[’']s|is|are) (?:widely|generally|commonly) (?:believed|accepted|known|considered|regarded|recogni[sz]ed)\b"),
    (AVOID, "stacked hedge",
     r"\b(?:may|might|could|can) (?:potentially|possibly|perhaps|arguably|conceivably)\b|\bit (?:could|might|may) be argued\b"),
    (AVOID, "acting thing",
     r"\bswallow(?:s|ed)?\b|\bearns? its\b|\bpulls? its weight\b|\bheavy lifting\b|\btells? (?:an?|the) (?:" + WORD + r" )?story\b"
     r"|\b(?:data|numbers|results|evidence|code|tests?|logs?|script|model|function) (?:tells?|says?|wants?|knows?|refuses?|insists?|decides?)\b"),
    (AVOID, "decoration", r"^(?:#{1,6}|[-*+])\x20.*[\U0001F300-\U0001FAFF☀-➿].*$"),
    (AVOID, "text about itself",
     r"\bthis (?:document|article|section|guide|post|page|report|readme|essay|update) (?:explains|describes|covers|will|provides|outlines|aims|discusses|explores|walks)\b"
     r"|\bin this (?:document|article|section|guide|post|essay)\b|\bas (?:mentioned|noted|discussed|described|outlined) (?:above|earlier|below|previously)\b|\bthe (?:table|list) below\b"),
]
# Chat tool debris sits in links and markup, so it is searched before anything is skipped.
DEBRIS = re.compile(r"turn\d+(?:search|view|news)\d+|oaicite|oai_citation|contentReference|utm_source=(?:chatgpt|openai|claude)\S*", re.I)
BOLD_LABEL = re.compile(r"^[ \t]*(?:[-*+]|\d+\.) \*\*[^*\n]+\*\*", re.M)
HEADING = re.compile(r"^#{1,6}[ \t]+(.+)", re.M)
SMALL_WORDS = {"a", "an", "and", "at", "by", "for", "in", "of", "on", "or", "the", "to", "with"}
IN_PARAGRAPH = r"(?:[^%s\n]|\n(?!\s*\n)){0,400}"  # any characters but %s, without crossing a blank line
ROUND, QUOTE, CURLY = IN_PARAGRAPH % "()", IN_PARAGRAPH % '"', IN_PARAGRAPH % "”"
SKIPPED = re.compile("|".join((
    r"\A---\n(?=[\w-]+:).*?\n---\n",                                             # YAML metadata
    r"^[ \t>]*(?P<fence>```+|~~~+)[^`\n]*\n.*?^[ \t>]*(?P=fence)",                 # code blocks
    r"<!--.*?-->", r"`[^`\n]+`",                                                  # comments, inline code
    r"\$\$.*?\$\$", r"\$(?=[^\s\d])[^$\n]+(?<=\S)\$(?!\d)",                      # maths
    r"\]\([^)\n]*\)", r"https?://\S+", r"&(?:#\w+|\w{2,});",                      # links, HTML entities
    r"\[[^\[\]\n]*[@\d][^\[\]\n]*;[^\[\]\n]*\]",                                # [@a; @b], [1; 2]
    rf"\((?=[^()]*\d){ROUND};{ROUND}\)",                                         # (Smith 2020; Jones 2021), (n = 12; p < 0.05)
    rf"(?<!\w)\"(?=\S){QUOTE}(?<=\S)\"", rf"“{CURLY}”",                          # quoted words
)), re.S | re.M)
COMPILED = [(level, name, re.compile(rx.replace(" ", r"(?:[ \t]+|[ \t]*\n[ \t]*)"), re.M | re.I))
            for level, name, rx in RULES]


def check(text):
    """Return [(line, level, pattern, matched text)], sorted by line."""
    found = [(m.start(), NEVER, "chat leftover", m.group()) for m in DEBRIS.finditer(text)]
    prose = SKIPPED.sub(lambda m: re.sub(r"[^\n]", "\0", m.group()), text)
    for level, name, rx in COMPILED:
        found += [(m.start(), level, name, m.group()) for m in rx.finditer(prose)]
    for m in HEADING.finditer(prose):
        words = re.findall(r"[^\W\d_][\w'’-]*", m.group(1))
        if len(words) > 3 and all(w[0].isupper() or w in SMALL_WORDS for w in words):
            found.append((m.start(), AVOID, "decoration", m.group()))
    labels = list(BOLD_LABEL.finditer(prose))
    if len(labels) >= 3:
        found.append((labels[0].start(), AVOID, "decoration", f"{len(labels)} list items with a bold label"))
    return sorted((text.count("\n", 0, pos) + 1, level, name, " ".join(hit.split())) for pos, level, name, hit in found)


def main(paths):
    never = avoid = 0
    for path in paths or ["-"]:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as error:
            print(f"cannot read {path}: {error}", file=sys.stderr)
            return 2
        for line, level, name, hit in check(text):
            never, avoid = never + (level == NEVER), avoid + (level == AVOID)
            print(f'{path}:{line}  {level}  {name}  "{hit}"')
    print(f"{never} NEVER, {avoid} AVOID")
    return 1 if never else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
