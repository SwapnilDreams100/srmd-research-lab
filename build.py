"""Builds public/index.html from src/index.template.html + the skill files in skill/.
Run: python3 build.py   (no dependencies)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
sk = lambda p: open(os.path.join(H, 'skill', 'deep-research-council', p)).read()
emb = json.dumps({'skill': sk('SKILL.md'), 'persona': sk('references/persona-guide.md'), 'report': sk('references/report-template.md')}).replace('<', '\\u003c')
t = open(os.path.join(H, 'src', 'index.template.html')).read()
os.makedirs(os.path.join(H, 'public'), exist_ok=True)
open(os.path.join(H, 'public', 'index.html'), 'w').write(t.replace('__EMBED__', emb))
print('built public/index.html')
