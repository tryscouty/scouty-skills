"""Count a crowd simulation: who watched, who did nothing, who liked, saved, shared, commented or replied,
and how far the video would travel in the sandbox's wave model.

Usage: python3 crowd.py RUN_DIR [RUN_DIR ...]
RUN_DIR holds video.json (with length_s) and wave1.txt, wave2.txt, wave3.txt. One line per viewer:
  id|segment|seconds_watched|actions|comment text
actions, space separated, any of: like save share comment reply:<id> clike:<id> (or "-" for nothing).
<id> is the viewer id of the comment being replied to or liked. Viewers in a later wave saw the
earlier waves' top comments before they reacted.

The wave model (fixed before any run; not any platform's real algorithm):
  momentum M = (likes + comment likes + 2*saves + 3*(comments + replies) + 4*shares) / viewers
  hold H     = share of viewers who watched at least half the video
  score S    = M * (0.5 + H)
  k          = S / 1.0, kept between 0.3 and 3: how much bigger (or smaller) the next wave is
  reach      = 50 * (1 + k1 + k1*k2) simulated viewers after three waves
Waves 2 and 3 are sampled with 25 people each and their counts scaled by k, so the crowd stays
readable. Compare reach between two videos run the same way (yours vs one of your usual posts);
a single number on its own means little.
"""
import json, os, sys, collections

W = {'like': 1, 'clike': 1, 'save': 2, 'comment': 3, 'reply': 3, 'share': 4}


def load(path):
    rows = []
    for l in open(path):
        if not l.strip() or l.startswith('#'): continue
        i, seg, sec, acts, *txt = l.rstrip('\n').split('|')
        acts = [] if acts.strip() in ('', '-') else acts.split()
        rows.append(dict(id=int(i), seg=seg, sec=float(sec), acts=acts, text=(txt[0] if txt else '').strip()))
    return rows


def wave_stats(rows, length):
    c = collections.Counter(); lurk = 0
    for r in rows:
        if not r['acts']: lurk += 1
        for a in r['acts']: c[a.split(':')[0]] += 1
    n = len(rows); M = sum(W[k] * v for k, v in c.items()) / n; H = sum(1 for r in rows if r['sec'] >= length / 2) / n
    S = M * (0.5 + H)
    return dict(viewers=n, did_nothing=lurk, likes=c['like'], saves=c['save'], shares=c['share'], comments=c['comment'],
                replies=c['reply'], comment_likes=c['clike'], hold=round(H, 2), momentum=round(M, 2), score=round(S, 2),
                k=round(min(3, max(.3, S / 1.0)), 2))


def run(d):
    v = json.load(open(os.path.join(d, 'video.json'))); L = v['length_s']
    waves = [load(os.path.join(d, 'wave%d.txt' % i)) for i in (1, 2, 3) if os.path.exists(os.path.join(d, 'wave%d.txt' % i))]
    st = [wave_stats(w, L) for w in waves]
    reach = 50.0; mult = 1.0
    for s in st[:2]: mult *= s['k']; reach += 50 * mult
    allr = [r for w in waves for r in w]; byid = {r['id']: r for r in allr}
    score = collections.Counter(); reps = collections.defaultdict(list)
    for r in allr:
        for a in r['acts']:
            if a.startswith('clike:'): score[int(a[6:])] += 1
            if a.startswith('reply:'): score[int(a[6:])] += 1; reps[int(a[6:])].append(r['id'])
    top = sorted([r for r in allr if 'comment' in r['acts']], key=lambda r: (-score[r['id']], r['id']))[:5]
    threads = sorted(reps.items(), key=lambda kv: -len(kv[1]))[:3]
    return dict(label=v.get('label', d), waves=st, reach=round(reach), spreading=[s['k'] > 1 for s in st[:2]],
                did_nothing_pct=round(100 * sum(1 for r in allr if not r['acts']) / len(allr)),
                top_comments=[dict(id=r['id'], seg=r['seg'], text=r['text'], likes_and_replies=score[r['id']]) for r in top],
                threads=[dict(on=byid[k]['text'], replies=[byid[x]['text'] for x in v]) for k, v in threads])


if __name__ == '__main__':
    out = [run(d) for d in sys.argv[1:]]
    if len(out) > 1:
        base = min(o['reach'] for o in out)
        for o in out: o['reach_vs_lowest'] = round(o['reach'] / base, 2)
    print(json.dumps(out, indent=1, ensure_ascii=False))
