// Shared practice controls adapted from Lesson 17.
"use strict";
/* ================= helpers ================= */
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function norm(s){return (s||"").toLowerCase().replace(/[’‘']/g,"'").replace(/[.!?]+$/,"").replace(/\s+/g," ").trim();}
function el(tag,cls,txt){const n=document.createElement(tag);if(cls)n.className=cls;if(txt!=null)n.textContent=txt;return n;}

// The access check may replace the page before this deferred script runs.
const practiceData = document.getElementById("practice-data");
const { vocab, matching, bank } = practiceData ? JSON.parse(practiceData.textContent) : {};
const VOCAB_GROUPS = vocab;
const MATCH_EX = window.MATCH_EX = matching;
const BANK_EX = window.BANK_EX = bank;

const seen=new Set();let correctCount=0;
function mark(id,ok){
  if(seen.has(id))return;
  seen.add(id);if(ok)correctCount++;
  document.getElementById("pCorrect").textContent=correctCount;
  document.getElementById("pTotal").textContent=seen.size;
}

/* ================= tabs ================= */
document.querySelectorAll('nav.tabs button').forEach(b=>{
  b.addEventListener('click',()=>{
    document.querySelectorAll('nav.tabs button').forEach(x=>x.setAttribute('aria-selected','false'));
    b.setAttribute('aria-selected','true');
    document.querySelectorAll('.panel').forEach(p=>p.classList.remove('on'));
    document.getElementById(b.dataset.panel).classList.add('on');
    window.scrollTo({top:0,behavior:'smooth'});
    setTimeout(()=>{redrawAllLines();},60);
  });
});
document.querySelectorAll('.subtabs button').forEach(b=>{
  b.addEventListener('click',()=>{
    const group=b.closest('.subtabs');
    group.querySelectorAll('button').forEach(x=>x.setAttribute('aria-selected','false'));
    b.setAttribute('aria-selected','true');
    const panel=b.closest('.panel');
    panel.querySelectorAll('.sub').forEach(s=>s.classList.remove('on'));
    panel.querySelector('#s-'+b.dataset.sub).classList.add('on');
    setTimeout(()=>{redrawAllLines();},60);
  });
});

/* ================= word bank gap fill ================= */
const armed={};
function buildBank(exId,data){
  const bank=document.querySelector('[data-bank="'+exId+'"]');
  const list=document.querySelector('[data-ex="'+exId+'"]');
  bank.innerHTML='';list.innerHTML='';armed[exId]=null;
  shuffle(data.words).forEach(w=>{
    const c=el('button','chip',w);c.type='button';c.setAttribute('aria-pressed','false');c.dataset.word=w;
    c.addEventListener('click',()=>{
      if(c.classList.contains('used'))return;
      const on=c.getAttribute('aria-pressed')==='true';
      bank.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed','false'));
      list.querySelectorAll('.gap').forEach(g=>g.classList.remove('armed'));
      if(!on){c.setAttribute('aria-pressed','true');armed[exId]=w;
        list.querySelectorAll('.gap:not(.ok)').forEach(g=>{if(!g.textContent.trim())g.classList.add('armed');});
      }else armed[exId]=null;
    });
    bank.appendChild(c);
  });
  data.items.forEach((it,i)=>{
    const li=el('li');const stem=el('span','stem');
    stem.appendChild(document.createTextNode(it.pre));
    const gap=el('span','gap');gap.tabIndex=0;gap.dataset.ans=it.ans;
    const put=()=>{
      if(gap.classList.contains('ok'))return;
      if(gap.textContent.trim()){releaseWord(exId,gap.textContent.trim());gap.textContent='';gap.className='gap';return;}
      if(armed[exId]){
        gap.textContent=armed[exId];useWord(exId,armed[exId]);armed[exId]=null;
        bank.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed','false'));
        list.querySelectorAll('.gap').forEach(g=>g.classList.remove('armed'));
      }
    };
    gap.addEventListener('click',put);
    gap.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();put();}});
    stem.appendChild(gap);stem.appendChild(document.createTextNode(it.post));
    const fb=el('span','fb');stem.appendChild(fb);li.appendChild(stem);
    const b=el('button','btn ghost','Check');b.type='button';
    b.addEventListener('click',()=>checkGapBank(exId,li,gap,fb,it.ans,i));
    li.appendChild(b);list.appendChild(li);
  });
}
function useWord(exId,w){const c=document.querySelector('[data-bank="'+exId+'"] .chip[data-word="'+CSS.escape(w)+'"]');if(c)c.classList.add('used');}
function releaseWord(exId,w){const c=document.querySelector('[data-bank="'+exId+'"] .chip[data-word="'+CSS.escape(w)+'"]');if(c){c.classList.remove('used');c.setAttribute('aria-pressed','false');}}
function checkGapBank(exId,li,gap,fb,ans,i){
  const got=gap.textContent.trim();
  if(!got){fb.className='fb info';fb.textContent='Choose a word from the box first.';return;}
  const ok=norm(got)===norm(ans);
  gap.classList.remove('armed','ok','no','shown');gap.classList.add(ok?'ok':'no');
  mark(exId+'-'+i,ok);
  if(ok){fb.className='fb ok';fb.textContent='✓ Correct.';li.classList.add('done');}
  else{fb.className='fb no';fb.textContent='✗ Not this one. Click the gap to remove the word, then try another.';}
}
function showBank(exId){
  document.querySelectorAll('#'+exId+' ol.qs > li:not(.done)').forEach(li=>{
    const gap=li.querySelector('.gap');const cur=gap.textContent.trim();if(cur)releaseWord(exId,cur);
    gap.textContent=gap.dataset.ans;useWord(exId,gap.dataset.ans);gap.className='gap shown';li.classList.add('done','revealed');
    const fb=li.querySelector('.fb');fb.className='fb shown';fb.textContent='Answer shown.';
  });
}

/* ================= matching ================= */
const links={},selL={};
function buildMatch(exId,d){
  const host=document.querySelector('[data-match="'+exId+'"]');
  host.innerHTML='';links[exId]={};selL[exId]=null;
  host.appendChild(document.createElementNS("http://www.w3.org/2000/svg","svg"));
  const L=el('div','col left'),M=el('div','match-mid','→'),R=el('div','col right');
  d.left.forEach(item=>{
    const b=el('button','node');b.type='button';b.dataset.side='L';b.dataset.id=item.id;b.setAttribute('aria-pressed','false');
    b.innerHTML='<span class="key">'+item.id+'</span>'+item.t;
    b.addEventListener('click',()=>pickLeft(exId,item.id));L.appendChild(b);
  });
  d.right.forEach(item=>{
    const b=el('button','node');b.type='button';b.dataset.side='R';b.dataset.id=item.id;
    b.innerHTML='<span class="key">'+item.id+'</span>'+item.t;
    b.addEventListener('click',()=>pickRight(exId,item.id));R.appendChild(b);
  });
  host.appendChild(L);host.appendChild(M);host.appendChild(R);
}
function nodeOf(exId,side,id){return document.querySelector('[data-match="'+exId+'"] .node[data-side="'+side+'"][data-id="'+id+'"]');}
function pickLeft(exId,id){if(links[exId][id]){delete links[exId][id];refreshMatch(exId);return;}selL[exId]=(selL[exId]===id)?null:id;refreshMatch(exId);}
function pickRight(exId,id){const t=Object.keys(links[exId]).find(k=>links[exId][k]===id);if(t)delete links[exId][t];if(selL[exId]){links[exId][selL[exId]]=id;selL[exId]=null;}refreshMatch(exId);}
function refreshMatch(exId){
  const host=document.querySelector('[data-match="'+exId+'"]');
  host.querySelectorAll('.node').forEach(n=>{n.classList.remove('linked');n.setAttribute('aria-pressed','false');});
  host.querySelectorAll('.node[data-side="L"]').forEach(a=>{
    if(a.dataset.checkedTo&&a.dataset.checkedTo!==(links[exId][a.dataset.id]||'')){
      a.classList.remove('ok','no','shown');delete a.dataset.state;delete a.dataset.checkedTo;a.querySelectorAll('.sol').forEach(s=>s.remove());}
  });
  if(selL[exId]){const n=nodeOf(exId,'L',selL[exId]);if(n)n.setAttribute('aria-pressed','true');}
  Object.keys(links[exId]).forEach(l=>{const a=nodeOf(exId,'L',l),b=nodeOf(exId,'R',links[exId][l]);if(a)a.classList.add('linked');if(b)b.classList.add('linked');});
  drawLines(exId);
}
function drawLines(exId){
  const host=document.querySelector('[data-match="'+exId+'"]');
  if(!host||!host.offsetParent)return;
  const svg=host.querySelector('svg');if(!svg)return;svg.innerHTML='';
  if(getComputedStyle(svg).display==='none')return;
  const box=host.getBoundingClientRect();if(!box.width)return;
  svg.setAttribute('viewBox','0 0 '+box.width+' '+box.height);
  const cs=getComputedStyle(document.documentElement);
  const col={ok:'#2e7d4f',no:'#b3352d',shown:(cs.getPropertyValue('--lamp')||'#e0962f').trim()};
  Object.keys(links[exId]).forEach(l=>{
    const a=nodeOf(exId,'L',l),b=nodeOf(exId,'R',links[exId][l]);if(!a||!b)return;
    const ra=a.getBoundingClientRect(),rb=b.getBoundingClientRect();
    const x1=ra.right-box.left,y1=ra.top+ra.height/2-box.top,x2=rb.left-box.left,y2=rb.top+rb.height/2-box.top,mx=(x1+x2)/2;
    const p=document.createElementNS("http://www.w3.org/2000/svg","path");
    p.setAttribute('d','M '+x1+' '+y1+' C '+mx+' '+y1+', '+mx+' '+y2+', '+x2+' '+y2);p.setAttribute('fill','none');
    const st=a.dataset.state;p.setAttribute('stroke',col[st]||(cs.getPropertyValue('--main')||'#7b4fc9').trim());p.setAttribute('stroke-width',st?'2.5':'2');
    if(st==='shown')p.setAttribute('stroke-dasharray','6 4');
    svg.appendChild(p);
  });
}
function rightText(exId,id){const n=nodeOf(exId,'R',id);if(!n)return id;const c=n.cloneNode(true);const k=c.querySelector('.key');if(k)k.remove();return id+' · '+c.textContent.trim();}
function checkMatch(exId,revealAll,d){
  let empty=0;
  d.left.forEach(item=>{
    const a=nodeOf(exId,'L',item.id),chosen=links[exId][item.id],right=d.key[item.id];
    a.querySelectorAll('.sol').forEach(s=>s.remove());
    if(revealAll){
      if(a.dataset.state==='ok')return;
      links[exId][item.id]=right;a.classList.remove('no');a.classList.add('shown');a.dataset.state='shown';a.dataset.checkedTo=right;
      a.appendChild(el('span','sol','→ '+rightText(exId,right)));return;
    }
    if(!chosen){empty++;return;}
    const ok=chosen===right;a.classList.remove('ok','no','shown');a.classList.add(ok?'ok':'no');a.dataset.state=ok?'ok':'no';a.dataset.checkedTo=chosen;
    if(!ok)a.appendChild(el('span','sol bad','✗ Try again: click this item to unlink it.'));
    mark(exId+'-'+item.id,ok);
  });
  refreshMatch(exId);
  const host=document.querySelector('[data-match="'+exId+'"]');let note=host.parentNode.querySelector('.match-note');
  if(!note){note=el('p','match-note');host.parentNode.insertBefore(note,host.nextSibling);}
  note.textContent=revealAll?'Answers shown in yellow (dashed lines).':(empty?empty+' item(s) not linked yet.':'');
  note.hidden=!note.textContent;
}

function redrawAllLines(){Object.keys(links).forEach(drawLines);}
window.addEventListener('resize',()=>{redrawAllLines();});

/* ================= vocabulary flip cards ================= */
function buildVocabGroup(hostSel,title,words){
  const host=document.querySelector(hostSel);if(!host)return;
  const wrap=el('div','vocab-group');wrap.appendChild(el('h3',null,title));
  const grid=el('div','vgrid');
  words.forEach(w=>{
    const card=el('article','wcard');
    const btn=el('button','wtoggle');btn.type='button';btn.setAttribute('aria-pressed','false');btn.setAttribute('aria-label',w.word+' — flip to Vietnamese');
    const inner=el('span','winner'),front=el('span','wfront'),back=el('span','wback');
    front.appendChild(el('span','icon',w.icon));front.appendChild(el('strong',null,w.word));
    front.appendChild(el('span','ipa',w.ipa));front.appendChild(el('span','cue','Click to reveal Vietnamese'));
    back.appendChild(el('strong',null,w.vn));back.appendChild(el('span','def',w.def));back.appendChild(el('span','exsent',w.example));
    inner.appendChild(front);inner.appendChild(back);btn.appendChild(inner);
    btn.addEventListener('click',()=>btn.setAttribute('aria-pressed',String(btn.getAttribute('aria-pressed')!=='true')));
    card.appendChild(btn);
    const s=el('button','sound','▶ Listen');s.type='button';s.dataset.say=w.say||w.word;card.appendChild(s);
    grid.appendChild(card);
  });
  wrap.appendChild(grid);host.appendChild(wrap);
}

/* ================= typed questions (v2: answer shown below, learner text kept) ================= */
function answerHTML(f){
  const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const model=f.dataset.model||'';
  const alts=(f.dataset.answer||'').split('|').map(s=>s.trim()).filter(a=>a&&norm(a)!==norm(model));
  let h='<span class="ab-tag">Answer</span><span class="ab-model">'+esc(model)+'</span>';
  if(alts.length)h+='<span class="ab-alt">also accepted: '+alts.map(esc).join(' · ')+'</span>';
  if(f.dataset.explanation)h+='<span class="ab-why">'+esc(f.dataset.explanation)+'</span>';
  return h;
}
function setFb(el,cls,txt){el.className='feedback '+cls;el.textContent=txt;}
function initQuestions(root){
  (root||document).querySelectorAll('.question').forEach(q=>{
    if(q.dataset.wired)return;q.dataset.wired='1';
    const f=q.querySelector('.response'),feedback=q.querySelector('.feedback'),reveal=q.querySelector('.reveal-answer');
    let box=q.querySelector('.inline-explanation');
    if(!box){box=el('div','inline-explanation');box.hidden=true;q.appendChild(box);}
    box.classList.add('answer-box');box.innerHTML=answerHTML(f);box.hidden=true;
    const resize=()=>{if(f.tagName==='TEXTAREA'){f.style.height='auto';f.style.height=Math.max(60,f.scrollHeight)+'px';}};
    const show=(open)=>{box.hidden=!open;f.dataset.revealed=open?'true':'false';q.classList.toggle('revealed',open);
      if(reveal){reveal.textContent=open?'Hide answer':'Show answer';reveal.setAttribute('aria-expanded',String(open));}};
    q._toggle=()=>show(box.hidden);q._show=show;
    if(reveal)reveal.onclick=()=>show(box.hidden);
    const cb=q.querySelector('.check');
    if(cb)cb.onclick=()=>{
      if(!f.value.trim()){setFb(feedback,'info','Write your answer first.');return;}
      if(!f.dataset.answer){show(true);setFb(feedback,'info','Compare your answer with the model below. Other correct wording is accepted.');return;}
      const ok=f.dataset.answer.split('|').some(a=>norm(a)===norm(f.value));
      f.classList.remove('ok','bad');f.classList.add(ok?'ok':'bad');
      setFb(feedback,ok?'ok':'no',ok?'✓ Correct.':'✗ Not yet. Try again, or click Show answer.');
      mark(f.id,ok);
    };
    f.addEventListener('input',()=>{f.classList.remove('ok','bad');feedback.textContent='';feedback.className='feedback';resize();});
  });
}

/* ================= choice questions ================= */
function initChoices(root){
  (root||document).querySelectorAll('.mcq').forEach(m=>{
    if(m.dataset.wired)return;m.dataset.wired='1';
    const fb=m.querySelector('.fb');
    m.querySelectorAll('.opts button').forEach(b=>{
      b.addEventListener('click',()=>{
        if(m.dataset.done)return;
        const ok=norm(b.dataset.v)===norm(m.dataset.ans);
        mark(m.id,ok);
        if(ok){finishChoice(m,true);}
        else{b.classList.add('no');b.disabled=true;fb.className='fb no';fb.textContent='✗ Not quite — try again.';}
      });
    });
  });
}
function finishChoice(m,byLearner){
  const fb=m.querySelector('.fb'),why=m.querySelector('.why'),blank=m.querySelector('.blank');
  m.dataset.done='1';m.classList.toggle('revealed',!byLearner);
  m.querySelectorAll('.opts button').forEach(b=>{b.disabled=true;if(norm(b.dataset.v)===norm(m.dataset.ans))b.classList.add(byLearner?'ok':'shown');});
  if(blank){blank.textContent=m.dataset.ans;blank.classList.toggle('shown',!byLearner);}
  fb.className='fb '+(byLearner?'ok':'shown');fb.textContent=byLearner?'✓ Correct.':'Answer: '+m.dataset.ans;
  if(why&&why.textContent.trim())why.hidden=false;
}

/* ================= row tools ================= */
function resetBox(host){
  host.querySelectorAll('.question').forEach(q=>{
    const f=q.querySelector('.response');if(!f)return;
    f.value='';f.readOnly=false;f.classList.remove('ok','bad','model-visible');delete f.dataset.student;
    if(q._show)q._show(false);
    const fb=q.querySelector('.feedback');fb.textContent='';fb.className='feedback';
    if(f.tagName==='TEXTAREA')f.style.height='';
  });
  host.querySelectorAll('.mcq').forEach(m=>{
    delete m.dataset.done;m.classList.remove('revealed');const fb=m.querySelector('.fb');fb.textContent='';fb.className='fb';
    const w=m.querySelector('.why');if(w)w.hidden=true;const bl=m.querySelector('.blank');if(bl){bl.textContent=' ';bl.classList.remove('shown');}
    m.querySelectorAll('.opts button').forEach(b=>{b.disabled=false;b.classList.remove('ok','no','shown');});
  });
}
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-checkall],[data-showall],[data-reset],[data-check],[data-show]');if(!b)return;
  if(b.dataset.checkall){document.getElementById(b.dataset.checkall).querySelectorAll('.question .check').forEach(x=>x.click());}
  if(b.dataset.showall){const h=document.getElementById(b.dataset.showall);
    h.querySelectorAll('.question').forEach(q=>{if(q._show)q._show(true);});
    h.querySelectorAll('.mcq').forEach(m=>{if(!m.dataset.done)finishChoice(m,false);});}
  if(b.dataset.reset){const id=b.dataset.reset;
    if(window.BANK_EX&&BANK_EX[id])buildBank(id,BANK_EX[id]);
    else if(window.MATCH_EX&&MATCH_EX[id]){buildMatch(id,MATCH_EX[id]);const n=document.querySelector('#'+id+' .match-note');if(n)n.hidden=true;}
    else resetBox(document.getElementById(id));}
  if(b.dataset.check&&window.MATCH_EX&&MATCH_EX[b.dataset.check])checkMatch(b.dataset.check,false,MATCH_EX[b.dataset.check]);
  if(b.dataset.show){const id=b.dataset.show;
    if(window.MATCH_EX&&MATCH_EX[id])checkMatch(id,true,MATCH_EX[id]);
    if(window.BANK_EX&&BANK_EX[id])showBank(id);}
});

/* bank "check all" */
document.addEventListener('click',e=>{const b=e.target.closest('[data-checkbank]');if(!b)return;
  document.querySelectorAll('#'+b.dataset.checkbank+' ol.qs > li:not(.done)').forEach(li=>{if(li.querySelector('.gap').textContent.trim())li.querySelector('button').click();});});

/* ================= writing helpers ================= */
document.querySelectorAll('.essay').forEach(x=>{
  const out=x.closest('article').querySelector('.actions output');if(!out)return;
  const count=()=>{const n=x.value.trim()?x.value.trim().split(/\s+/).length:0;let s=n+' words';const mn=+x.dataset.min,mx=+x.dataset.max;if(mn){s+=n<mn?' · '+(mn-n)+' more to reach '+mn:(n>mx?' · over '+mx+' — check for extra words':' · ✓ in range '+mn+'–'+mx);}out.textContent=s;};
  x.addEventListener('input',count);count();
});
document.querySelectorAll('.download').forEach(b=>{
  b.addEventListener('click',()=>{
    const t=document.getElementById(b.dataset.target);const a=document.createElement('a');
    const g=s=>{const e=document.getElementById(t.id+s);return e&&e.value.trim()?e.value.trim():'';};let txt=t.value;const pl=g('-plan'),fb=g('-fb'),d2=g('-d2');if(pl)txt='PLAN\n'+pl+'\n\nTEXT\n'+txt;if(fb)txt+='\n\nTEACHER FEEDBACK\n'+fb;if(d2)txt+='\n\nSECOND DRAFT\n'+d2;const url=URL.createObjectURL(new Blob([txt],{type:'text/plain;charset=utf-8'}));
    a.href=url;a.download='Lesson'+document.querySelector('[name=lesson-id]').content+'_'+t.id+'.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  });
});

/* ================= speech ================= */
document.addEventListener('click',e=>{
  const b=e.target.closest('.sound');if(!b||!('speechSynthesis' in window))return;
  speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(b.dataset.say);
  const v=speechSynthesis.getVoices();const voice=v.find(x=>/^en-GB/i.test(x.lang))||v.find(x=>/^en/i.test(x.lang));
  if(voice)u.voice=voice;u.lang='en-GB';u.rate=.88;speechSynthesis.speak(u);
});

/* progress pill lives in the tab bar so it never covers the page */
(function(){const p=document.getElementById('progress'),w=document.querySelector('nav.tabs');
  if(p&&w){p.classList.add('in-nav');p.innerHTML='✓ <b><span id="pCorrect">0</span></b> / <span id="pTotal">0</span><span class="pl"> correct</span>';p.title='Correct answers / answers checked';w.appendChild(p);}})();

/* ===== online 1-1 extras: timers, toggles ===== */
document.querySelectorAll('.timer').forEach(t=>{
  const secs=+t.dataset.secs,out=t.querySelector('output'),st=t.querySelector('[data-start]'),rs=t.querySelector('[data-stop]');let left=secs,iv=null;
  const show=()=>{out.textContent=Math.floor(left/60)+':'+String(left%60).padStart(2,'0');t.classList.toggle('done',left===0);};
  st.addEventListener('click',()=>{
    if(iv){clearInterval(iv);iv=null;st.textContent='▶ Resume';return;}
    if(left===0)left=secs;st.textContent='⏸ Pause';
    iv=setInterval(()=>{left--;show();if(left<=0){clearInterval(iv);iv=null;st.textContent='▶ Start';}},1000);
  });
  rs.addEventListener('click',()=>{clearInterval(iv);iv=null;left=secs;st.textContent='▶ Start';show();});
  show();
});
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-toggle]');if(!b)return;
  b.dataset.toggle.split(',').forEach(id=>{const x=document.getElementById(id);if(x)x.hidden=!x.hidden;});
  if(b.dataset.alt){const t=b.textContent;b.textContent=b.dataset.alt;b.dataset.alt=t;}
});

/* ================= boot ================= */
window.addEventListener('DOMContentLoaded',()=>{
  if (!practiceData?.isConnected) return;
  Object.keys(VOCAB_GROUPS).forEach(sel=>VOCAB_GROUPS[sel].forEach(g=>buildVocabGroup(sel,g.title,g.words)));
  Object.keys(BANK_EX).forEach(id=>buildBank(id,BANK_EX[id]));
  Object.keys(MATCH_EX).forEach(id=>buildMatch(id,MATCH_EX[id]));
  initQuestions(document);initChoices(document);
  setTimeout(()=>{redrawAllLines();},150);
});

/* review test */
document.querySelectorAll('.test').forEach(T=>{
  const items=[...T.querySelectorAll('.ti')],sc=T.querySelector('.score');
  T.querySelector('[data-submit]').addEventListener('click',()=>{let s=0,blank=0;
    items.forEach(li=>{const a=li.dataset.ans.split('|');let v='';
      if(li.dataset.kind==='mc'){const r=li.querySelector('input:checked');v=r?r.value:'';}else v=li.querySelector('input[type=text]').value;
      if(!v.trim())blank++;const ok=!!v.trim()&&a.some(x=>norm(x)===norm(v));li.classList.remove('ok','no');li.classList.add(ok?'ok':'no');
      li.querySelector('.ta').innerHTML=ok?'✓ Correct':'✗ Answer: <b>'+a[0]+'</b>'+(li.dataset.why?' — '+li.dataset.why:'');if(ok)s++;
      li.querySelectorAll('input').forEach(x=>x.disabled=true);});
    const pc=Math.round(s*100/items.length);sc.textContent='Score: '+s+' / '+items.length+' ('+pc+'%)'+(blank?' · '+blank+' left blank':'')+(pc>=80?' — excellent! 🎉':pc>=60?' — good. Revise the red items.':' — revise the lesson and try again.');
    sc.scrollIntoView({behavior:'smooth',block:'center'});});
  T.querySelector('[data-retry]').addEventListener('click',()=>{items.forEach(li=>{li.classList.remove('ok','no');li.querySelector('.ta').textContent='';
    li.querySelectorAll('input').forEach(x=>{x.disabled=false;if(x.type==='text')x.value='';else x.checked=false;});});sc.textContent='';});
});
