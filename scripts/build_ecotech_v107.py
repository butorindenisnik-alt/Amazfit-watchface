# EcoTech Balance 2 v1.0.7 — native battery percent binding.
# In v1.0.6 the Battery.getCurrent()/onChange-driven text can remain stuck at 100%.
# Display battery data using the native Zepp OS TEXT_IMG widget, like DEAL GNB v1.1.15.
from pathlib import Path
import json, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

subprocess.run([sys.executable,'scripts/build_ecotech_v106.py'],check=True)

root=Path('zepp-project')
js_path=root/'watchface/default-target/index.js'
app_path=root/'app.json'
assets=root/'assets/default-target/images'
js=js_path.read_text(encoding='utf-8')

old_label=" w.battery=label(212,333,56,29,20,LIGHT,'--%',N)"
old_listener=" safe(()=>{const s=new Battery();const change=()=>upd(w.battery,s.getCurrent()+'%');change();s.onChange(change)})"
old_import="import { Time, Battery, Step, HeartRate } from '@zos/sensor'"

for segment in (old_label, old_listener, old_import):
    assert js.count(segment)==1, ('Unexpected EcoTech v1.0.6 battery implementation', segment)

# Matching 20px ivory text, no changes to the brand artwork or AOD.
digits_path=assets/'ecotech_battery'
digits_path.mkdir(parents=True,exist_ok=True)
font_file='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
if not Path(font_file).exists():
    font_file='/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf'
assert Path(font_file).exists(), 'Battery font missing'
font=ImageFont.truetype(font_file,20)
for num in range(10):
    glyph=Image.new('RGBA',(14,29),(0,0,0,0))
    draw=ImageDraw.Draw(glyph)
    bounds=draw.textbbox((0,0),str(num),font=font)
    draw.text(((14-(bounds[2]-bounds[0]))/2-bounds[0],
               (29-(bounds[3]-bounds[1]))/2-bounds[1]),
              str(num),font=font,fill=(241,249,252,255))
    glyph.save(digits_path/(str(num)+'.png'))

native_battery=""" const batteryDigits=[0,1,2,3,4,5,6,7,8,9].map(n=>'images/ecotech_battery/'+n+'.png')
 ui.createWidget(ui.widget.TEXT_IMG,{
   x:px(211),y:px(333),w:px(43),h:px(29),
   type:ui.data_type.BATTERY,
   font_array:batteryDigits,h_space:0,
   align_h:ui.align.RIGHT,show_level:N
 })
 label(254,333,14,29,20,LIGHT,'%',N)"""
js=js.replace(old_label,native_battery)
js=js.replace(old_listener," // Battery percent is rendered and updated by the firmware.")
js=js.replace(old_import,"import { Time, Step, HeartRate } from '@zos/sensor'")
assert js.count('type:ui.data_type.BATTERY')==1
assert 'new Battery()' not in js and 'w.battery' not in js
assert js.count('ui.widget.IMG_TIME')==2
assert js.count('hit(')==4
assert 'upd(w.date' in js and 'upd(w.sec' in js
js_path.write_text(js,encoding='utf-8')

app=json.loads(app_path.read_text(encoding='utf-8'))
assert app['app']['appId']==7761543
app['app']['version']={'code':8,'name':'1.0.7'}
app['app']['description']='Native battery %, normal/AOD native time; EcoTech design unchanged'
# Standalone builders occasionally emit a minimal app/i18n-only manifest.
# Populate the official Zepp watchface target config explicitly for reproducible CI.
app.setdefault('configVersion','v3')
app['app']['appType']='watchface'
app['app']['icon']='images/background.png'
app['permissions']=['data:user.hd.step','data:user.hd.heart_rate']
app['runtime']={'apiVersion':{'compatible':'2.0','target':'4.2','minVersion':'2.0'}}
app['targets']={'default-target':{
    'module':{'watchface':{
        'path':'watchface/default-target/index','main':1,'editable':0,'lockscreen':1
    }},
    'platforms':[
        {'name':'Amazfit Balance 2','deviceSource':9568512},
        {'name':'Amazfit Balance 2','deviceSource':9568513},
        {'name':'Amazfit Balance 2','deviceSource':9568515}
    ],
    'designWidth':480
}}
app.setdefault('defaultLanguage','ru-RU')
app.setdefault('debug',False)
app_path.write_text(json.dumps(app,ensure_ascii=False,indent=2),encoding='utf-8')
# Zepp OS requires an app entrypoint even for watchface-only apps.
(root/'app.js').write_text('App({globalData:{},onCreate(){},onDestroy(){}})\\n',encoding='utf-8')


# Native-data change only: keep v1.0.6 approved 480x480 artwork and previews.
previews=Path('previews')
shutil.copyfile(previews/'ECOTECH_Balance2_1.0.6_normal.png',
                previews/'ECOTECH_Balance2_1.0.7_normal.png')
shutil.copyfile(previews/'ECOTECH_Balance2_1.0.6_aod.png',
                previews/'ECOTECH_Balance2_1.0.7_aod.png')

print('EcoTech v1.0.7: native battery percent replaces frozen JS value, artwork/AOD unchanged')
