# EcoTech Balance 3 v1.0.8 — port approved Balance 2 face to Balance 3.
# Both watches use 480x480 round screens. Keep pixels, functions and AOD unchanged.
# Only device targets, runtime target and package labels differ.
from pathlib import Path
import subprocess, sys, json, shutil
from PIL import Image

subprocess.run([sys.executable,'scripts/build_ecotech_v107.py'],check=True)

root=Path('zepp-project')
app_file=root/'app.json'
app=json.loads(app_file.read_text(encoding='utf-8'))
assert app['app']['appId']==7761543
assert app['app']['version']['name']=='1.0.7'
assert app['targets']['default-target']['designWidth']==480

app['app']['appName']='ECOTECH Balance 3'
app['app']['version']={'code':9,'name':'1.0.8'}
app['app']['description']='EcoTech Balance 3 native time/AOD/battery %'
app['i18n']['ru-RU']['name']='ЭКОТЕХ Balance 3'
app['i18n']['en-US']['name']='ECOTECH Balance 3'
app['runtime']['apiVersion']['target']='4.4'
app['targets']['default-target']['platforms']=[
  {'name':'Amazfit Balance 3','deviceSource':11141376}, # China
  {'name':'Amazfit Balance 3','deviceSource':11141377}, # Global
  {'name':'Amazfit Balance 3','deviceSource':11141379}
]
app_file.write_text(json.dumps(app,ensure_ascii=False,indent=2),encoding='utf-8')

js=(root/'watchface/default-target/index.js').read_text(encoding='utf-8')
assert js.count('type:ui.data_type.BATTERY')==1
assert js.count('ui.widget.IMG_TIME')==2
assert js.count('hit(')==4
assert 'new Battery()' not in js
assert (root/'app.js').exists()
for image_name in ('background.png','aod_bg.png'):
  image=Image.open(root/'assets/default-target/images'/image_name)
  assert image.size==(480,480),image_name

previews=Path('previews')
for mode in ('normal','aod'):
  shutil.copyfile(
    previews/f'ECOTECH_Balance2_1.0.7_{mode}.png',
    previews/f'ECOTECH_Balance3_1.0.8_{mode}.png'
  )
print('EcoTech Balance 3 v1.0.8: native battery and clocks, official deviceSources, AOD, layout intact')
