from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
for n in (7,8):
    data=json.loads((root/f'content/lesson-{n}.json').read_text(encoding='utf-8'))
    for line in data['lines']:
        assert ''.join(c['text'] for c in line['characters'])==line['text']
    path=root/f'lessons/lesson-{n}/reading.html'
    html=path.read_text(encoding='utf-8')
    payload=json.dumps(data,ensure_ascii=False).replace('</','<\/')
    replacement='<script id="lesson-data" type="application/json">'+payload+'</script>'
    html,count=re.subn(r'<script id="lesson-data" type="application/json">.*?</script>',lambda _:replacement,html,flags=re.S)
    assert count==1
    path.write_text(html,encoding='utf-8')
    print('Updated',path)
