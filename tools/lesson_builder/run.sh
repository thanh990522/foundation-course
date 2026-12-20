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
PY
f=$(ls "$REPO"/lessons/Lesson$1_*.html)
node check.js "$f" out/l$1 2>&1 | python3 -c "
import sys,json;t=sys.stdin.read();i=t.index('{');j=t.index('\nmobile')
d=json.loads(t[i:j]);print({k:v for k,v in d.items()});print(t[j:].split('errors:')[0].strip());e=t.split('errors:')[1];print('non-CORS errors:',[x for x in e.split('\n') if x.strip() and 'CORS' not in x and 'ERR_FAILED' not in x and x.strip() not in ('[',']')])"
