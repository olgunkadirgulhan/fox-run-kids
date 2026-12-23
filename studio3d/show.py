"""Food quiz in 3D: a bear host and a hungry pig in the kitchen, zoomed food pictures."""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core, quiz


def render(p, mp4, big, names):
    if not core.on(p['n']): return None
    rnd = random.Random(p['seed']); qs = p['qs']; th = dict(bar='#ff7a2f', hink='#ffffff', bg='#fff7ea', ok='#2f9e44', dim='#f0dfc6', ink='#3a1d0c')
    def mk(q):
        src = big(q['e']).convert('RGBA'); opts = [names[c] for c in q['opts']]
        def z(k):
            cw, ch = src.width / k, src.height / k * .55; x = min(max(0, src.width * q['fx'] - cw / 2), src.width - cw); y = min(max(0, src.height * q['fy'] - ch / 2), src.height - ch)
            return src.crop((int(x), int(y), int(x + cw), int(y + ch)))
        Z = q['z']; steps = {None: z(Z), 3: z(Z), 2: z(1 + (Z - 1) * .72), 1: z(1 + (Z - 1) * .5), 'ok': src}
        return lambda s: core.card(f"LEVEL {q['lv']} OF {len(qs)}", steps[s], opts, names[q['e']], s, th)
    R = [dict(card=mk(q), a=names[q['e']], wrong=names[next(c for c in q['opts'] if c != q['e'])]) for q in qs]
    hook = rnd.choice(['I zoomed in way too close. What food is this?', 'Only real foodies pass level six.', 'Hungry? Guess these six foods!'])
    ep = quiz.episode(Path(mp4).with_suffix(''), R, 3, 53, ['mutfak', 'kafe'], hook, 'Look closely.', 'How many did you get? Comment your score!', rnd, 'dans')
    return core.make(ep, mp4)
