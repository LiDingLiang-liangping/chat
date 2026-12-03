# -*- coding: utf-8 -*-
import io, sys, hashlib
NL = chr(10)
p = 'wolf.html'
s = io.open(p, encoding='utf-8').read()
n = 0
def rep(a, b):
    global s, n
    c = s.count(a)
    if c != 1:
        print('ABORT: match count = ' + str(c) + ' for ' + a[:50])
        sys.exit(1)
    s = s.replace(a, b)
    n += 1

rep('$("tabObs").onclick=()=>switchTab("obs");' + NL, '')
rep('if(myRole==="wolf"&&me.alive){' + NL + '      if(me.wolfDone)', 'if(CAMP[myRole]==="wolf"&&me.alive){' + NL + '      if(me.wolfDone)')
rep('msg.act==="wolfkill"&&p.role==="wolf"', 'msg.act==="wolfkill"&&CAMP[p.role]==="wolf"')
rep('if(t&&(!t.alive||t.role==="wolf"))return;' + NL + '    p.wolfDone=true', 'if(t&&(!t.alive||CAMP[t.role]==="wolf"))return;' + NL + '    p.wolfDone=true')
rep('isWolf:t.role==="wolf"}', 'isWolf:CAMP[t.role]==="wolf"}')
rep(u'（${t.role==="wolf"?"狼":"好人"}）', u'（${CAMP[t.role]==="wolf"?"狼":"好人"}）')
rep('$("teamMate").textContent=myRole==="wolf"?', '$("teamMate").textContent=CAMP[myRole]==="wolf"?')
rep(u'空刀，无法使用解药</button>' + "'", u'空刀，无需使用解药</button><button data-act="witchnosave" data-id="">不使用解药</button>' + "'")
rep('if(w)endGame(w);else resolveNight();},400);', u'if(w)endGame(w);else{announce("☀️ 天亮了（白狼王自爆，夜晚直接结束）。");startDaySpeak();}},400);')
old_kill = ('function killPlayer(p,cause){' + NL +
'  if(!p.alive)return;' + NL +
'  p.alive=false;' + NL +
'  deadList.push({name:p.name,role:p.role,cause});' + NL +
u'  announce(`☠ ${p.name}（${ROLE_NAMES[p.role]}）死于：${cause}`,"player");' + NL +
'  syncPublic();' + NL + '}')
new_kill = ('function killPlayer(p,cause){' + NL +
'  if(!p)return;' + NL +
'  const cur=players.find(x=>x.id===p.id)||p;   // syncPublic rebuilds players' + NL +
'  if(!cur.alive)return;' + NL +
'  cur.alive=false;' + NL +
'  deadList.push({name:cur.name,role:cur.role,cause});' + NL +
u'  announce(`☠ ${cur.name}（${ROLE_NAMES[cur.role]}）死于：${cause}`,"player");' + NL +
'  syncPublic();' + NL +
'  myPlayer=players.find(x=>x.id===meId)||myPlayer;' + NL + '}')
rep(old_kill, new_kill)
rep('const w=players.filter(p=>p.alive&&p.role==="wolf").length;' + NL + '  const g=players.filter(p=>p.alive&&p.role!=="wolf").length;',
    'const w=players.filter(p=>p.alive&&CAMP[p.role]==="wolf").length;' + NL + '  const g=players.filter(p=>p.alive&&CAMP[p.role]!=="wolf").length;')
rep('  deadList=pub.dead;' + NL + '  renderStats();', '  deadList=pub.dead;' + NL + '  myPlayer=players.find(p=>p.id===meId)||myPlayer;' + NL + '  renderStats();')
rep('    renderStats();renderRoster();updateMyState();updateTabs();' + NL + '  }else if(msg.type==="confirmStart"){',
    '    myPlayer=players.find(p=>p.id===meId)||myPlayer;' + NL + '    renderStats();renderRoster();updateMyState();updateTabs();' + NL + '  }else if(msg.type==="confirmStart"){')
rep(u'wolf · V.T-20261117-2058', u'wolf · V.T-20261203-1331')

io.open(p, 'w', encoding='utf-8').write(s)
h = hashlib.sha256(s.encode('utf-8')).hexdigest()
print('replacements=' + str(n) + ' sha256=' + h)
if h != '979d76307df911285eb77cd71d529361407a910f7a4b4f2d5c5b6144b8574504':
    sys.exit(1)

vr = 'VersionRecord.txt'
t = io.open(vr, encoding='utf-8').read()
old = u'wolf.html   V.T-20261117-2058  2026-11-17 20:58 '
new = u'wolf.html   V.T-20261203-1331  2026-12-03 13:31  修复脚本中断（tabObs）；白狼王能刀人/不被刀/查验判狼/看见同队/自爆后误报平安夜；夜间双杀第二人不死的结算错误；女巫空刀卡到超时'
if t.count(old) != 1:
    print('VersionRecord ABORT'); sys.exit(1)
io.open(vr, 'w', encoding='utf-8').write(t.replace(old, new))
print('version record updated')
