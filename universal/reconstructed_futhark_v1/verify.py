"""Compare the generated output with the reviewed benchmark; no fit."""
import json
from model import ROOT,syndrome
r=json.loads((ROOT/'reference.json').read_text())
x=json.loads((ROOT/'generated.json').read_text())
s=x['states']
assert [v['mask'] for v in s]==r['masks']
assert all(v['syndromes']==[t,t] and syndrome(v['mask'])==t for v,t in zip(s,r['syndromes']))
assert [v['aett'] for v in s]==[1]*8+[2]*8+[3]*8
assert x['min_decode_gap']=='3/20'
print('24/24 glyphs, order, 48 frame/glyph cases, gap 3/20')
