"""Count a comment simulation (run it in the folder that holds commenters.txt and likes.txt) and, optionally, score it against real comments.

Usage:
  python3 sim.py                      # predicted top comments + theme shares
  python3 sim.py real_comments.json   # also score against real comments ([[likes, text], ...])

Themes come from one fixed rule set (theme() below), applied the same way to the simulated
and the real comments, so the comparison does not depend on anyone's judgement after the fact.
"""
import json, re, sys, collections

RULES = [  # first match wins
    ('ask', r'\?|^(how|what|can|could|does|do|any|where|which|is|are|will|should|pls|please)\b|part ?2'),
    ('save', r'\bsav(e|ed|ing)\b|come back to this|bookmark'),
    ('thanks', r'\bthank|\bty\b|tysm'),
    ('critique', r'overused|cringe|clickbait|sounds? the same|every video|red flag|boring|20(2[0-5])|generic|annoying|scroll the second|deliver|just being'),
    ('result', r'\b(i|my)\b.*\b(used|tried|trying|got|worked|views|failed|report)\b'),
    ('joke', r'hooked me|\blol\b|lmao|haha|😂|💀|sign to go|hungry|stayed for|until now|didn\'t read|okay i\'m watching|all 10'),
    ('praise', r'love|best|amazing|helpful|great|good|so real|so true|simply|saved my|actually work|how is this free'),
]


def theme(text):
    t = text.lower().strip()
    for name, rx in RULES:
        if re.search(rx, t): return name
    return 'other'


def load_sim():
    C = {}
    for l in open('commenters.txt'):
        if l.startswith('#') or not l.strip(): continue
        i, seg, who, text = l.rstrip('\n').split('|', 3); C[int(i)] = dict(seg=seg, who=who, text=text, theme=theme(text), likes=0)
    for l in open('likes.txt'):
        if l.startswith('#') or not l.strip(): continue
        i, rest = l.split(':'); picks = [int(x) for x in rest.split()]
        assert len(picks) <= 3 and int(i) not in picks and len(set(picks)) == len(picks), l
        for p in picks: C[p]['likes'] += 1
    return C


def shares(themes):
    c = collections.Counter(themes); n = sum(c.values())
    return {k: round(100 * v / n) for k, v in c.most_common()}


if __name__ == '__main__':
    C = load_sim()
    top = sorted(C.items(), key=lambda kv: (-kv[1]['likes'], kv[0]))
    out = {'top5': [dict(id=i, likes=c['likes'], text=c['text'], theme=c['theme']) for i, c in top[:5]],
           'theme_share': shares([c['theme'] for c in C.values()]),
           'theme_share_likes': shares([c['theme'] for c in C.values() for _ in range(c['likes'])])}
    if len(sys.argv) > 1:
        R = json.load(open(sys.argv[1]))
        rt = [theme(t) for _, t in R]
        rtop = sorted(R, key=lambda x: -x[0])[:5]
        out['real'] = {'n': len(R), 'theme_share': shares(rt),
                       'theme_share_likes': shares([theme(t) for lk, t in R for _ in range(max(1, lk))]),
                       'top5': [dict(likes=lk, text=t[:140], theme=theme(t)) for lk, t in rtop]}
        p, r = out['theme_share'], out['real']['theme_share']
        out['overlap_pct'] = sum(min(p.get(k, 0), r.get(k, 0)) for k in set(p) | set(r))
        out['top_theme_match'] = out['top5'][0]['theme'] == out['real']['top5'][0]['theme']
    print(json.dumps(out, indent=1, ensure_ascii=False))
