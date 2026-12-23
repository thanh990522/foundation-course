#!/bin/bash
# usage: tools/lesson_builder/run.sh N   (builds lessons/LessonNN_*.html from content_NN.py, prints word counts, runs the browser check)
cd "$(dirname "$0")" || exit 1
REPO="$(cd ../.. && pwd)"
mkdir -p out
python3 build_lesson.py content_$1.py "$REPO" || exit 1
python3 - $1 <<'PY'
import sys,re,importlib.util; sys.path.insert(0,'.')
s=importlib.util.spec_from_file_location('c',f'content_{sys.argv[1]}.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C)
wc=lambda t:len(re.sub('<[^>]+>',' ',t).split())
print('P1',sum(wc(p) for p in C.P1),'P2',sum(wc(p[1]) for p in C.P2),'P3',sum(wc(p[1]) for p in C.P3),'| vocab',sum(len(g[1]) for g in C.VOCAB),'icons',len({w[5] for g in C.VOCAB for w in g[1]}),
 '| W1',sum(wc(p) for p in C.W1['model']),'W2',sum(wc(p) for p in C.W2['model']),'| cue',wc(C.CUE['model']),'| scripts',len(C.LIS1_SCRIPT),len(C.LIS2_SCRIPT))
words=[w[0] for g in C.VOCAB for w in g[1]]; assert len(set(words))==len(words),'dup vocab'
assert all(w in words for w in C.MATCH['left']), 'match word not in vocab'
# IELTS format of Writing / Speaking models (CLAUDE.md §2b)
n=int(sys.argv[1]); lo1,hi1,lo2,hi2=(100,120,180,220) if n>=29 else (80,100,150,180); iel=[]
w1=sum(wc(p) for p in C.W1['model']); w2=sum(wc(p) for p in C.W2['model'])
if not lo1<=w1<=hi1: iel.append(f'W1 {w1} words')
if not lo2<=w2<=hi2: iel.append(f'W2 {w2} words')
# Task 1 = IELTS Academic chart description (teacher 21/12/2026): chart + 4 paragraphs (introduction / Overall / details / details)
import chart as CH; ch=C.W1.get('chart') or {}
if ch.get('kind') not in ('bar','line','table','pie','process','map','mixed'): iel.append('W1 needs chart=dict(kind bar / line / table / pie / process / map / mixed)')
elif ch['kind'] in ('bar','line') and any(len(v)!=len(ch['cats']) or max(v)>ch['max'] for _,v in ch['series']): iel.append('W1 chart: one value per category, all values <= max')
elif ch['kind']=='pie' and any(len(v)!=len(ch['cats']) or abs(sum(v)-100)>0.01 for _,v in ch['pies']): iel.append('W1 pie: one value per part, each pie = 100')
if len(C.W1['model'])!=4 or not C.W1['model'][1].startswith('Overall') or C.W1['model'][0].startswith('Dear'): iel.append('W1 = introduction / "Overall, …" overview / details 1 / details 2')
if CH.TASK_EN not in C.W1['task']: iel.append('W1 task needs "Summarise the information by selecting and reporting the main features …"')
if [r[0].split('<')[0] for r in C.W1['outline']]!=['Introduction','Overview','Details 1','Details 2']: iel.append('W1 outline = Introduction / Overview / Details 1 / Details 2')
if ch: okn=CH.chart_numbers(ch)|set(map(float,C.W1.get('extra',[])))|({sum(v)/2 for _,v in ch.get('series',[])} if ch['kind']!='table' else set()); odd=sorted({x for p in C.W1['model'] for x in CH.model_numbers(p) if x not in okn}); print('W1 numbers not in the chart (check by hand: totals, differences, category limits):', odd or 'none')
import theory as TY; k2=TY.qkind(C.W2['task']); m2=' '.join(C.W2['model'])
if k2 in ('opinion','prefer','views'):
    if len(C.W2['model'])!=5 or not C.W2['model'][-1].startswith('In conclusion'): iel.append('W2 = intro / body 1 / body 2 / other view / "In conclusion" paragraph')
else:  # L30+ essay types (CLAUDE.md §2b): 4–5 paragraphs, conclusion paragraph, the phrases of the type
    if not 4<=len(C.W2['model'])<=5 or not C.W2['model'][-1].startswith('In conclusion'): iel.append(f'W2 {k2}: 4–5 paragraphs, last = "In conclusion, …"')
    need={'discuss':['On the one hand','On the other hand','In my opinion'],'advdis':['advantage','disadvantage'],'outweigh':['advantage','disadvantage','outweigh'],
          'problem':['solution','should'],'posneg':['positive','Of course','However'],'twopart':[]}[k2]
    miss=[w for w in need if w not in m2]
    if miss: iel.append(f'W2 {k2} model needs {miss}')
if len(C.W2['outline'])!=len(C.W2['model']): iel.append('W2 outline rows = model paragraphs')
print('W2 type:', k2, '·', TY.ESSAY[k2], '| W1 kind:', ch.get('kind'))
if 'Give reasons for your answer and include any relevant examples from your own knowledge or experience.' not in C.W2['task']: iel.append('W2 task needs the IELTS sentence "Give reasons for your answer …"')
if any(len(r)<4 or not r[3] for r in C.W1['outline']+C.W2['outline']): iel.append('every outline row needs keywords (4th item)')
sp1=[wc(x[4]) for x in C.SP1]; sp3=[wc(x[4]) for x in C.SP3]; cue=wc(C.CUE['model'])
if min(sp1)<20: iel.append(f'SP1 samples need 20+ words {sp1}')
if not C.CUE['card'].startswith('Describe') or not C.CUE['explain'].startswith('and explain') or len(C.CUE['points'])!=3: iel.append('cue card = "Describe …" + 3 points + "and explain …"')
if not 140<=cue<=180: iel.append(f'cue model {cue} words (140–170)')
if min(sp3)<38 or max(sp3)>65: iel.append(f'SP3 samples 38–65 words {sp3}')
if getattr(C,'PICTURE',None) or getattr(C,'PIC_QA',None): iel.append('no picture tasks in Speaking')
# L30+: question-type blocks (qtypes.py): Listening 10 typed + 7 choice, Reading 6 typed + 25 choice
if C.LIS1.get('blocks'):
    import qtypes as QT
    L1=sum(QT.count(b) for b in C.LIS1['blocks']); L2=sum(QT.count(b) for b in C.LIS2['blocks'])
    RB=[C.R1_BLOCKS,C.R2_BLOCKS,C.R3_BLOCKS]; rt=sum(QT.count(b) for bs in RB for b in bs if QT.typed(b)); rc=sum(QT.count(b) for bs in RB for b in bs if not QT.typed(b))
    if (L1,L2,rt,rc)!=(10,7,6,25): iel.append(f'question counts L1 {L1} L2 {L2} reading typed {rt} choice {rc} (need 10 / 7 / 6 / 25)')
    print('Question types · Listening:', ' + '.join(f"{b['type']} {QT.count(b)}" for b in C.LIS1['blocks']+C.LIS2['blocks']),
          '· Reading:', ' | '.join(' + '.join(f"{b['type']} {QT.count(b)}" for b in bs) for bs in RB))
print('IELTS check:', 'OK' if not iel else 'FIX ' + ' | '.join(iel))
PY
# L30+: syllabus coverage, typed answers in the transcript / passage and within the word limit, spread of the correct letters (qa.py)
[ "$1" -ge 30 ] && python3 qa.py "$1"
f=$(ls "$REPO"/lessons/Lesson$1_*.html)
node check.js "$f" out/l$1 2>&1 | python3 -c "
import sys,json;t=sys.stdin.read();i=t.index('{');j=t.index('\nmobile')
d=json.loads(t[i:j]);print({k:v for k,v in d.items()});ok=d.get('testItems')==40 and d.get('score','').startswith('Score: 40 / 40');print('Test check:','OK (40 / 40)' if ok else 'FIX testItems %s · %s'%(d.get('testItems'),d.get('score')));print(t[j:].split('errors:')[0].strip());e=t.split('errors:')[1];print('non-CORS errors:',[x for x in e.split('\n') if x.strip() and 'CORS' not in x and 'ERR_FAILED' not in x and x.strip() not in ('[',']')])"
