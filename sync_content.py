from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
for n in (7,8):
 data=json.loads((root/f'content/lesson-{n}.json').read_text())
 for line in data['lines']:assert ''.join(c['text'] for c in line['characters'])==line['text']
 p=root/f'lessons/lesson-{n}/reading.html';s=p.read_text();block='<script id="lesson-data" type="application/json">'+json.dumps(data,ensure_ascii=False)+'</script>'
 s,count=re.subn(r'<script id="lesson-data" type="application/json">.*?</script>',lambda _:block,s,flags=re.S);assert count==1;p.write_text(s)
