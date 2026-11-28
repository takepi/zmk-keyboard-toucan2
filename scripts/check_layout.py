from pathlib import Path
import re, json
p=Path(__file__).resolve().parents[1]
s=p/'boards/shields/toucan'
k=(p/'config/toucan.keymap').read_text()
assert k==(s/'toucan.keymap').read_text()
d=(s/'toucan.dtsi').read_text()
coords=re.findall(r'RC\((\d+),(\d+)\)',d)
assert len(coords)==len(set(coords))==36
assert len(re.findall(r'<&key_physical_attrs',d))==36
assert len(json.loads((p/'config/toucan.json').read_text())['layouts']['Default Layout']['layout'])==36
for os in ('pc','ios'):
 for name in ('base','num','sym','sys'):
  b=re.search(r'\b'+name+'_'+os+r'\s*\{.*?bindings\s*=\s*<(.*?)>',k,re.S)[1]
  assert len(re.findall(r'&\w+',b))==36,(name,os)
assert not re.search(r'&(?:lt|mt)\b',k)
assert 'is_touching_processor' not in d and 'scroller {' not in d
print('PASS: 36 unique positions, 8 internal layers, matching keymaps, no hold-tap or touch layer')
