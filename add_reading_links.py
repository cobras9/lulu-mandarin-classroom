from pathlib import Path
import re
root=Path(__file__).resolve().parent
style='<style>.lesson-reading-link{margin-left:auto;display:inline-flex;align-items:center;justify-content:center;padding:10px 15px;border-radius:11px;background:#43aa8b;color:white!important;text-decoration:none;font-weight:750;white-space:nowrap}.lesson-reading-link:hover{background:#2f8e71}.lesson-reading-link:focus-visible{outline:3px solid orange;outline-offset:2px}@media(max-width:480px){.lesson-reading-link{padding:8px 10px;font-size:14px}}</style>'
link='<a class="lesson-reading-link" href="./reading.html" aria-label="開啟本課直式注音課文">📖 課文閱讀</a>'
for n in (7,8):
 p=root/f'lessons/lesson-{n}/index.html'
 if not p.exists():
  print('Missing:',p,'; skipping')
  continue
 s=p.read_text(encoding='utf-8')
 if 'lesson-reading-link' in s:
  print('Already updated:',p)
  continue
 original=s
 s=s.replace('</head>',style+'</head>',1)
 # Insert into existing top toolbar/header, preserving the rest of the page.
 if n==8 and '<button id="toggle"' in s:
  s=s.replace('<button id="toggle"',link+'<button id="toggle"',1)
 elif '<div class="actions">' in s:
  s=s.replace('<div class="actions">','<div class="actions">'+link,1)
 elif '<header' in s:
  s=re.sub(r'(<header[^>]*>)',lambda m:m.group(1)+link,s,count=1)
 else:
  s=s.replace('<body>','<body><div style="display:flex;justify-content:flex-end;padding:12px">'+link+'</div>',1)
 if s==original or 'href="./reading.html"' not in s:raise RuntimeError('Could not update '+str(p))
 p.with_suffix('.html.bak').write_text(original,encoding='utf-8')
 p.write_text(s,encoding='utf-8')
 print('Updated:',p)
