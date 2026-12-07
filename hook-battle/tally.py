"""Count one round of a hook battle.

Usage: python3 tally.py round1.txt '[["H6","H4"],["H8","H5"]]'
Needs viewers.txt beside it (one line per viewer: id|segment|profile).
A round file has one line per viewer: id, then one vote per match in order,
each A, B or N (neither), optionally with a reason code: A/curio B/me N.
Writes round1.json and prints each match. A tie goes to whoever won more skeptics.
"""
import sys, json, collections
seg = {int(l.split('|')[0]): l.split('|')[1] for l in open('viewers.txt') if l.strip()}
def tally(path, pairs):
    rows = [l.split() for l in open(path) if l.strip() and not l.startswith('#')]
    assert len(rows) == 100, len(rows)
    res = []
    for m, (a, b) in enumerate(pairs):
        c = collections.Counter(); why = {a: collections.Counter(), b: collections.Counter()}
        bySeg = collections.defaultdict(collections.Counter)
        for r in rows:
            v = r[1 + m]; pick = v.split('/')[0]; code = v.split('/')[1] if '/' in v else ''
            c[pick] += 1; bySeg[seg[int(r[0])]][pick] += 1
            if pick in 'AB': why[a if pick == 'A' else b][code] += 1
        A, B, N = c['A'], c['B'], c['N']
        if A == B:  # tie: skeptics decide
            A2 = bySeg['skeptic']['A']; B2 = bySeg['skeptic']['B']
            win = a if A2 >= B2 else b
        else:
            win = a if A > B else b
        res.append(dict(pair=[a, b], votes={a: A, b: B, 'neither': N}, winner=win,
                        why={k: dict(v.most_common()) for k, v in why.items()},
                        by_segment={s: dict(v) for s, v in bySeg.items()}))
    return res
if __name__ == '__main__':
    path, pairs = sys.argv[1], json.loads(sys.argv[2])
    out = tally(path, pairs)
    json.dump(out, open(path.replace('.txt', '.json'), 'w'), indent=1)
    for r in out:
        print(r['pair'], r['votes'], '->', r['winner'])
        print('   why', r['why']); print('   seg', r['by_segment'])
