from pathlib import Path
import base64,re
p=Path('dist'); h=(p/'index.html').read_text(); css=(p/'style.css').read_text(); js='\n'.join((p/(n+'.js')).read_text() for n in ['model','audio','main']);js=re.sub(r'^import .*?;(?=import|\n|const)', '', js, flags=re.M);js=re.sub(r'\bexport (?=class|const|let|function)', '', js); mapping={f.stem:'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in (p/'assets').glob('*.png')};import json
js=js.replace("'assets/' + k + '.png'",'('+json.dumps(mapping)+')[k]');h=h.replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>').replace('<script type="module" src="main.js"></script>','<script type="module">'+js+'</script>');Path('EmberWatch.html').write_text(h)
