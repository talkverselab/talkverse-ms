"""말레이어(ms) 음성 설정 — 12-21 문법 세션. 본문 칸 이름은 id 앱에서 물려받아 'id'."""
def voices(nat, extra):
    v = {'am': f'A young {nat} man in his twenties, clear and gentle voice', 'af': f'A young {nat} woman in her twenties, clear and soft voice',
         'man_y': f'A {nat} man around twenty, natural and clear voice', 'man_m': f'A {nat} man in his forties, steady and calm voice',
         'man_o': f'A {nat} man in his seventies, aged and gentle voice', 'woman_y': f'A {nat} woman around twenty, natural and clear voice',
         'woman_m': f'A {nat} woman in her forties, composed and kind voice', 'woman_o': f'A {nat} woman in her seventies, aged and warm voice'}
    v.update({k: d.format(nat=nat) for k, d in extra.items()})
    return {k: {'desc': d} for k, d in v.items()}


LC = 'ms'; TK = 'id'; WL = 'ms'; WHISPER = True; PASS = 0.80; CHW = 1.0; END = '.'; REFLEN = (35, 95)
KEEP = r'[^a-z0-9]'
CAST = {'Ayu': 'ayu', 'Hafiz': 'hafiz', 'Nadia': 'nadia', 'Amir': 'amir', 'Mak Cik Rosnah': 'rosnah', 'Puan Rosnah': 'rosnah', 'Prof. Rosnah': 'rosnah', 'Pak Cik Hamid': 'hamid'}
TITLES = [(r'^(Mak Cik|Puan|Kak)', 'woman_m'), (r'^(Pak Cik|Encik|Abang|Tauke)', 'man_m'), (r'^(Tok|Atuk)', 'man_o'), (r'^(Nenek|Opah)', 'woman_o')]
GENDER = {'Pelayan': 'm', 'Pemandu': 'm', 'Peniaga': 'f', 'Rakan sekerja': 'm', 'Pegawai': 'm', 'Juruwang': 'f', 'Ahli farmasi': 'f', 'Pelancong': 'm'}
VOICES = voices('Malaysian Malay', {'ayu': 'A Malaysian woman in her early twenties, bright, sweet and playful voice', 'hafiz': 'A Malaysian man in his mid twenties, relaxed, friendly and slightly deep voice',
    'nadia': 'A Malaysian woman in her twenties, quick, lively and clever voice', 'amir': 'A Malaysian man in his early twenties, warm, easygoing and clear voice',
    'rosnah': 'A Malaysian woman in her fifties, warm, brisk and motherly voice', 'hamid': 'A Malaysian man in his sixties, cheerful, slightly husky and kind voice'})
FILL = {'{name}': {'m': {'text': 'Alex', 'rd': '알렉스', 'ko': '알렉스'}, 'f': {'text': 'Stella', 'rd': '스텔라', 'ko': '스텔라'}},
        '{country}': {'text': 'Kanada', 'rd': '까나다', 'ko': '캐나다'}, '{city}': {'text': 'Toronto', 'rd': '또론또', 'ko': '토론토'}, '{lang}': {'text': 'bahasa Inggeris', 'rd': '바하사 잉그리스', 'ko': '영어'}}
