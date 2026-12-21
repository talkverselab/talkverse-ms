"""받아쓰기 숫자 → 말레이어 읽기 후보(12-21 문법 세션, id cefa0c9 qa.py 숫자 맞춤과 같은 방식)."""
import itertools, re
O = 'kosong satu dua tiga empat lima enam tujuh lapan sembilan'.split()


def say(n):
    if n < 10: return O[n]
    if n == 10: return 'sepuluh'
    if n == 11: return 'sebelas'
    if n < 20: return O[n - 10] + ' belas'
    if n < 100: return O[n // 10] + ' puluh' + (' ' + O[n % 10] if n % 10 else '')
    for v, w, one in ((10 ** 6, ' juta', 'sejuta'), (1000, ' ribu', 'seribu'), (100, ' ratus', 'seratus')):
        if n >= v:
            k, r = divmod(n, v)
            h = one if k == 1 else say(k) + w
            return h + (' ' + say(r) if r else '')


def reads(s):
    c = {' '.join(O[int(x)] for x in s)}
    if len(s) <= 9:
        c.add(say(int(s)))
        if len(s) in (3, 4):
            c.add(say(int(s[:-2])) + ' ' + say(int(s[-2:])))
        if len(s) == 3:
            c.add(say(int(s[0])) + ' ' + say(int(s[1:])))
    return sorted(c)


def variants(raw):
    t = re.sub(r'(?<=\d)[.,:](?=\d)', '', raw)
    parts = re.split(r'(\d+)', t)
    nums = [i for i, x in enumerate(parts) if x.isdigit()]
    if not nums or len(nums) > 4:
        return [raw]
    out = []
    for combo in itertools.product(*[reads(parts[i]) for i in nums]):
        q = list(parts)
        for i, r in zip(nums, combo):
            q[i] = ' ' + r + ' '
        out.append(''.join(q))
    return out[:256] + [raw]
