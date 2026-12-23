"""Quiz with a 3D host and a 3D player. rounds: [dict(card=fn(state)->PIL, a='Japan', wrong='China' or None)]"""
import random
import core

NUM = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight']


def episode(out, rounds, host, player, places, hook, ask, end, rnd=None, music='neseli', article=False):
    rnd = rnd or random.Random(); ep = core.Ep(out, 'en', music); n = len(rounds); A = lambda w: w
    fail = set(rnd.sample(range(1, n), 1)) if n > 3 else set()     # the player gets one round wrong
    rights = ["Easy! {a}!", "That's {a}!", "I know this one. {a}!", "{a}! Final answer!", "Has to be {a}!", "Oh! {a}!", "No doubt. {a}!", "Got it! {a}!"]
    praise = ['Correct!', 'Yes!', 'Nailed it!', 'Right again!', 'Boom!']
    rnd.shuffle(rights)
    for i, q in enumerate(rounds):
        pl = places[i * len(places) // n]; g = i + 1; c = {s: ep.pic(q['card'](s)) for s in (None, 3, 2, 1, 'ok')}
        lead = f'{hook} ' if i == 0 else (f'Last one, level {NUM[i]}! ' if i == n - 1 else rnd.choice([f'Level {NUM[i]}! ', f'{rnd.choice(praise)} Level {NUM[i]}! ' if i - 1 not in fail else f'Level {NUM[i]}! ']))
        if i == 0: ep.say(pl, host, player, hook, [c[None]], g); lead = f'{ask} '
        ep.say(pl, host, player, f'{lead}Three. Two. One!', [c[None], c[3], c[2], c[1]], g)
        if i in fail and q.get('wrong'):
            ep.say(pl, player, host, f"Hmm. {q['wrong']}?", [c[1]], g); ep.say(pl, host, player, f"Nope! It's {q['a']}!", [c['ok']], g)
        else: ep.say(pl, player, host, rights[i % len(rights)].format(a=q['a']), [c['ok']], g)
    ep.say(places[-1], host, player, end, None); return ep
