# usage: python3 voa_fetch.py [FROM_LESSON]  -> saves voa/NN_p1.txt, voa/NN_p2.txt (line 1 page URL, line 2 mp3 URLs, then the transcript)
# for every plan/audio_links.json entry with a voa_page. Check the result by hand: some pages have no 'wsw' block.
import json,re,html,subprocess,sys,pathlib
HERE=pathlib.Path(__file__).parent
d=json.load(open(HERE.parents[1]/'plan'/'audio_links.json',encoding='utf-8'))
OUT=str(HERE/'voa')+'/'
FROM=int(sys.argv[1]) if len(sys.argv)>1 else 18
for x in d:
    if x['lesson']<FROM or not x.get('voa_page'): continue
    tag=f"{x['lesson']}_{'p1' if 'Part 1' in x['part'] else 'p2'}"
    raw=subprocess.run(['curl','-sL','-m','40',x['voa_page']],capture_output=True).stdout.decode('utf-8','replace')
    mp3=sorted(set(re.findall(r'https://voa-audio[^"\' ]+?\.mp3',raw)))
    s=raw[raw.find('wsw'):]
    s=re.sub(r'<script.*?</script>','',s,flags=re.S); s=re.sub(r'<br\s*/?>|</p>','\n',s); s=re.sub(r'<[^>]+>','',s); s=html.unescape(s)
    a=s.find('Pop-out player'); b=s.find('Quiz -'); 
    if b<0: b=s.find('Share\n',a)
    body='\n'.join(l.strip() for l in s[a+14:b].split('\n') if l.strip())
    open(OUT+tag+'.txt','w').write(x['voa_page']+'\n'+' '.join(mp3)+'\n'+body)
    print(tag, len(raw), 'lines', body.count('\n'), mp3[:1])
