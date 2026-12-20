# usage: python3 show.py N  (prints the old draft + syllabus data for L18-L28)
import json,sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
n=sys.argv[1]; d=draft(n); s=syl(n)
print('TITLE',d['title'],'|',d['h1'],'|',d['h1sub'],'|',d['src'],'|',d['main'],'|nav',d['nav'][1][1])
print('SYL',s['topic_vn'],'|',s['grammar'],'|core',s['vocab_core'],'|ext',s['vocab_extension'])
print('PRODUCTS',s['writing_product'],'|',s['speaking_product'])
for e in s['exercises']: print(' ',e['code'],e['task'])
print('WARMUP'); [print(' ',w['stem'],w['opts'],w['ans']) for w in d['warmup']]
print('VOCAB'); [print(' ',w['word'],w['ipa'],w['vn'],'|',w['def'],'|',w['example']) for g in d['vocab'] for w in g['words']]
print('GTABLES'); [print(' ',r) for t in d['grammar_tables'] for r in t]
print('GMCQ'); [print(' ',g['stem'],g['opts'],g['ans']) for g in d['grammar_mcq']]
print('GQ'); [print(' ',g['pre'],'=>',g['ans']) for g in d['grammar_q']]
for L in d['listening']:
  print('LIS',L['h3'],'|',L['label'],'|',L['page'],'|',L['strap'])
  for q in L['q']: print('  Q',q['pre'],'__',q['post'],'=',q['ans'])
  for q in L['mcq']: print('  M',q['stem'],q['opts'],q['ans'])
for i,r in enumerate(d['reading']):
  print('READ',i+1,r['title'],'|',re.sub('<[^>]+>','',r['source']))
  if i<2:
    for p in r['paras']: print('  P:',p)
for w in d['writing']: print('WTASK',re.sub('<[^>]+>',' ',w['task']))
for sp in d['speaking']: print('SPK',sp['h4'],sp['items'])
