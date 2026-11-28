import json, re, sys, difflib, unicodedata
def norm(t):
    t = unicodedata.normalize('NFC', t.lower())
    t = re.sub(r'[^\wáéíóúüñ ]', ' ', t)
    return t.split()
NUM = {'1989': 'mil novecientos ochenta y nueve', '2007': 'dos mil siete', '1988': 'mil novecientos ochenta y ocho',
       '876': 'ochocientos setenta y seis', '2024': 'dos mil veinticuatro', '599': 'quinientos noventa y nueve',
       '2000': 'dos mil', '3': 'tres', '5': 'cinco', '3.5': 'tres punto cinco', '3,5': 'tres punto cinco'}
j = json.load(open(sys.argv[1], encoding='utf-8'))
txt = j['text']
for k, v in sorted(NUM.items(), key=lambda kv: -len(kv[0])):
    txt = re.sub(r'\b%s\b' % re.escape(k), v, txt)
a = norm(open(sys.argv[2], encoding='utf-8').read()); b = norm(txt)
sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
print('guion', len(a), 'render', len(b), 'ratio %.4f' % sm.ratio())
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != 'equal':
        print(op, '| guion:', ' '.join(a[max(0,i1-3):i2+3]), '| render:', ' '.join(b[max(0,j1-3):j2+3]))
w = [x for x in j['words'] if x['type'] == 'word']
gaps = sorted([(w[i+1]['start'] - w[i]['end'], w[i]['end'], w[i]['text'], w[i+1]['text']) for i in range(len(w)-1)], reverse=True)[:6]
print('pausas mayores', [(round(g,2), round(t,2), x, y) for g, t, x, y in gaps])
print('primera', w[0]['start'], 'ultima', w[-1]['end'])
