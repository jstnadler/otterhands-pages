# Patch viewer v1 (7 swatches) -> v2 (adds free colour picker + hex box). Exact-text replacements, each must match once.
p='C:/Users/JustinAdler/Switchboards/otterhands/agents/clawd-modeler/work/trip35_viewer_picker/site/index.html'
s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("  #cname{font-size:13px;min-width:90px}",
"""  #cname{font-size:13px;min-width:90px}
  #pick{width:38px;height:30px;padding:0;border:2px solid #4a515a;border-radius:6px;background:none;cursor:pointer}
  #pick.on{border-color:#fff}
  #hex{width:78px;background:#2f343b;color:#e8e8e8;border:1px solid #4a515a;border-radius:6px;padding:6px 8px;font:inherit;text-transform:uppercase}
  #hex.bad{border-color:#d06060}""")
rep('<span id="cname"></span></div>',
'<span id="cname"></span><span class="lbl">Any colour</span><input type="color" id="pick" value="#986840" aria-label="Pick any colour"><input id="hex" value="#986840" maxlength="7" spellcheck="false" aria-label="Hex colour code"></div>')
rep("function setColour(i){\n  const [name,rgb]=COLOURS[i];\n  const c=new THREE.Color().setRGB(rgb[0]/255,rgb[1]/255,rgb[2]/255,THREE.SRGBColorSpace);",
"""const pick=document.getElementById('pick'), hex=document.getElementById('hex');
const toHex=r=>'#'+r.map(v=>v.toString(16).padStart(2,'0')).join('');
function applyRGB(rgb){
  const c=new THREE.Color().setRGB(rgb[0]/255,rgb[1]/255,rgb[2]/255,THREE.SRGBColorSpace);
  window.__model?.traverse(o=>{if(o.isMesh&&LEATHER.includes(o.name)){(Array.isArray(o.material)?o.material:[o.material]).forEach(x=>x.color.copy(c))}});
}
function setCustom(h){
  if(!/^#[0-9a-f]{6}$/i.test(h)){hex.classList.add('bad');return}
  hex.classList.remove('bad'); h=h.toLowerCase();
  applyRGB([1,3,5].map(k=>parseInt(h.slice(k,k+2),16)));
  [...sws.children].forEach(b=>b.classList.remove('on')); pick.classList.add('on');
  pick.value=h; if(document.activeElement!==hex) hex.value=h.toUpperCase(); cname.textContent='Custom '+h.toUpperCase(); window.__colour='custom:'+h;
}
pick.addEventListener('input',()=>setCustom(pick.value));
hex.addEventListener('input',()=>{let v=hex.value.trim(); if(v&&v[0]!=='#')v='#'+v; setCustom(v)});
window.__setCustom=setCustom;
function setColour(i){
  const [name,rgb]=COLOURS[i];
  pick.classList.remove('on'); pick.value=toHex(rgb); hex.value=toHex(rgb).toUpperCase(); hex.classList.remove('bad');
  const c=new THREE.Color().setRGB(rgb[0]/255,rgb[1]/255,rgb[2]/255,THREE.SRGBColorSpace);""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
