import io, sys
p = 'index.html'
s = io.open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit('anchor count %d for: %s' % (n, old[:40]))
    s = s.replace(old, new, 1)

rep('#世界 #五子棋 #CS）', '#世界 #五子棋 #CS #大富翁）')
rep('a.cs-link{color:#5b2c87;text-decoration:underline;font-weight:bold}',
    'a.cs-link{color:#5b2c87;text-decoration:underline;font-weight:bold}\na.mono-link{color:#9a6b12;text-decoration:underline;font-weight:bold}')
rep('a.go-link{color:#ffcf7a}a.cs-link{color:#c09aff}',
    'a.go-link{color:#ffcf7a}a.cs-link{color:#c09aff}a.mono-link{color:#f0cf8a}')
rep('含 #画板 #狼人杀 #世界 #五子棋 #CS 会生成链接', '含 #画板 #狼人杀 #世界 #五子棋 #CS #大富翁 会生成链接')
rep('(#board #wolf #world #go #cs make links)', '(#board #wolf #world #go #cs #monopoly make links)')
rep('send #board #wolf #world #go #cs to generate room links.',
    'send #board #wolf #world #go #cs #monopoly to generate room links.')
rep('、<b>#CS</b> 生成链接', '、<b>#CS</b>、<b>#大富翁</b> 生成链接')
rep('  const csUrl=`cs.html?room=${rid}&name=${nameQ}`;',
    '  const csUrl=`cs.html?room=${rid}&name=${nameQ}`;\n  const monoUrl=`monopoly.html?room=${rid}&name=${nameQ}`;')
rep('class="cs-link" href="${csUrl}">#CS</a>`);',
    'class="cs-link" href="${csUrl}">#CS</a>`);\n  out=out.replace(/#大富翁|#monopoly\\b/gi,`<a target="_blank" class="mono-link" href="${monoUrl}">#大富翁</a>`);')
rep('user-select:none">index · V.T-20261129-2240</div>', 'user-select:none">index · V.T-20261129-2310</div>')
io.open(p, 'w', encoding='utf-8').write(s)

v = 'VersionRecord.txt'
t = io.open(v, encoding='utf-8').read()
old = 'index.html  V.T-20261129-2240  2026-11-29 22:40  多标签：自发消息本地回显 + 心跳探活 + pagehide 主动断开'
if t.count(old) != 1:
    raise SystemExit('version record anchor missing')
t = t.replace(old, 'index.html  V.T-20261129-2310  2026-11-29 23:10  #大富翁 关键词生成 monopoly.html 链接（含提示文案与跳转色）')
t = t.rstrip('\n') + '\nmonopoly.html  V.T-20261129-2310  2026-11-29 23:10  新增大富翁：32 格江南府城棋局，2-4 人热座，买地/升级/租金/命运机会/牢房/破产终局\n'
io.open(v, 'w', encoding='utf-8').write(t)
print('patched ok')
