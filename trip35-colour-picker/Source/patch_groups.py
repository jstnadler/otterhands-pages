# Patch viewer (picker v1) -> v2: Leather / Body / Trim pickers with reset. Rewrites the colour UI + colour script block.
import re
p='C:/Users/JustinAdler/Switchboards/otterhands/agents/clawd-modeler/work/trip35_viewer_picker/site/index.html'
s=open(p,encoding='utf-8').read()
# 1. HTML: replace #cols row
a=s.index('<div id="cols">'); b=s.index('<div id="bar">')
html='''<div id="cols"></div>
'''
s=s[:a]+html+s[b:]
# 2. CSS: replace the old picker css, add row css
a=s.index('  #pick{'); b=s.index('  #msg{')
css='''  .row{display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:center}
  .row .lbl{font-size:12px;opacity:.8;min-width:52px;text-align:right}
  input[type=color]{width:38px;height:30px;padding:0;border:2px solid #4a515a;border-radius:6px;background:none;cursor:pointer}
  input[type=color].on{border-color:#fff}
  .hex{width:78px;background:#2f343b;color:#e8e8e8;border:1px solid #4a515a;border-radius:6px;padding:6px 8px;font:inherit;text-transform:uppercase}
  .hex.bad{border-color:#d06060}
  .rst{padding:5px 9px;font-size:12px}
  .cname{font-size:12px;opacity:.75;min-width:96px}
  #cols{flex-direction:column;bottom:52px;gap:6px}
'''
s=s[:a]+css+s[b:]
s=s.replace("#cols{position:fixed;left:0;right:0;bottom:56px;display:flex;gap:10px;","#cols{position:fixed;left:0;right:0;bottom:56px;display:flex;gap:10px;",1)
# 3. script block
a=s.index("const LEATHER="); b=s.index("document.querySelectorAll('[data-v]')")
js=r'''// Colour groups. Mesh names come from the GLB (list: scripts/list_parts.py). Glass, lens chrome, black plastic stay untouched.
const GROUPS={
  leather:{label:'Leather',parts:['leatherette_band','leatherette_rear_upper','leather_texture_front','leather_texture_back'],
    presets:[['Black (original)',[40,40,42]],['Tan',[152,104,62]],['Burgundy',[110,28,40]],['Navy',[28,44,84]],['Forest green',[36,76,52]],['Grey',[120,122,126]],['Cream',[214,200,170]]]},
  body:{label:'Body',parts:['top_plate_cap','front_apron','bottom_plate','bottom_end_latch_tab','top_left_window_bezel']},
  trim:{label:'Trim',parts:['accessory_shoe','top_knob','top_knob_recess','top_left_button','front_round_fitting','rear_thumb_wheel','strap_eyelets','bottom_tripod_socket','bottom_rewind_plate']}
};
const orig={}; // mesh name -> original linear colour, saved once at load
function meshesOf(g){const out=[];window.__model?.traverse(o=>{if(o.isMesh&&GROUPS[g].parts.includes(o.name))out.push(o)});return out}
function saveOriginals(){for(const g in GROUPS){const ms=meshesOf(g);
  ms.forEach(o=>{const m=Array.isArray(o.material)?o.material[0]:o.material;orig[o.name]=m.color.clone()});
  const lead=ms.reduce((a,o)=>orig[o.name].r>a.r?orig[o.name]:a,orig[ms[0].name]); GROUPS[g].ref=lead; // lightest part = reference shade
  GROUPS[g].defHex='#'+lead.getHexString(THREE.SRGBColorSpace)}}
// Apply a colour to a group. Body/Trim keep each part's original shade relative to the lightest one,
// and keep metalness/roughness, so a painted-metal body still reads as metal.
function applyGroup(g,hexStr){
  const target=new THREE.Color(hexStr);                 // sRGB hex -> linear
  const gr=GROUPS[g];
  meshesOf(g).forEach(o=>{
    const mats=Array.isArray(o.material)?o.material:[o.material];
    mats.forEach(x=>{
      if(g==='leather'){x.color.copy(target)}
      else{const k=Math.max(orig[o.name].r,1e-4)/Math.max(gr.ref.r,1e-4);x.color.setRGB(Math.min(1,target.r*k),Math.min(1,target.g*k),Math.min(1,target.b*k))}
    });
  });
}
const cols=document.getElementById('cols'), ui={};
function setGroup(g,hex,name){
  const u=ui[g]; if(!/^#[0-9a-f]{6}$/i.test(hex)){u.hex.classList.add('bad');return}
  u.hex.classList.remove('bad'); hex=hex.toLowerCase(); applyGroup(g,hex);
  u.pick.value=hex; if(document.activeElement!==u.hex)u.hex.value=hex.toUpperCase();
  [...u.sws].forEach(b=>b.classList.toggle('on',b.dataset.hex===hex)); u.pick.classList.toggle('on',![...u.sws].some(b=>b.dataset.hex===hex)&&hex!==GROUPS[g].defHex);
  u.name.textContent=name||(hex===GROUPS[g].defHex?'Original':'Custom '+hex.toUpperCase()); window['__'+g]=hex;
}
function buildUI(){
  for(const g in GROUPS){
    const row=document.createElement('div');row.className='row';row.id='row-'+g;
    row.innerHTML=`<span class="lbl">${GROUPS[g].label}</span>`;
    const sws=[];
    (GROUPS[g].presets||[]).forEach(([n,r])=>{const b=document.createElement('button');b.className='sw';b.title=n;b.setAttribute('aria-label',n);
      const h='#'+r.map(v=>v.toString(16).padStart(2,'0')).join('');b.dataset.hex=h;b.style.background=h;b.onclick=()=>setGroup(g,h,n);row.appendChild(b);sws.push(b)});
    const pick=document.createElement('input');pick.type='color';pick.id='pick-'+g;pick.setAttribute('aria-label','Pick any '+GROUPS[g].label+' colour');pick.value=GROUPS[g].defHex;
    const hex=document.createElement('input');hex.className='hex';hex.id='hex-'+g;hex.maxLength=7;hex.spellcheck=false;hex.value=GROUPS[g].defHex.toUpperCase();hex.setAttribute('aria-label',GROUPS[g].label+' hex code');
    const rst=document.createElement('button');rst.className='rst';rst.textContent='Reset';rst.title='Back to the original colour';
    const name=document.createElement('span');name.className='cname';
    pick.addEventListener('input',()=>setGroup(g,pick.value));
    hex.addEventListener('input',()=>{let v=hex.value.trim();if(v&&v[0]!=='#')v='#'+v;setGroup(g,v)});
    rst.onclick=()=>{hex.value=GROUPS[g].defHex.toUpperCase();setGroup(g,GROUPS[g].defHex)};
    row.append(pick,hex,rst,name);cols.appendChild(row);ui[g]={pick,hex,sws,name};
  }
  for(const g in GROUPS)setGroup(g,GROUPS[g].defHex,g==='leather'?GROUPS[g].presets[0][0]:null);
}
window.__setGroup=setGroup;
'''
s=s[:a]+js+s[b:]
# 4. loader hook
assert s.count("setView('three'); setColour(0);")==1
s=s.replace("setView('three'); setColour(0);","setView('three'); window.__model=m; saveOriginals(); buildUI();")
open(p,'w',encoding='utf-8').write(s); print('ok')
