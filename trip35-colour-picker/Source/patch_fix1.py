p='C:/Users/JustinAdler/Switchboards/otterhands/agents/clawd-modeler/work/trip35_viewer_picker/site/index.html'
s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
# leather default = the Black preset (as in the earlier switcher), not the raw source grey
rep("GROUPS[g].defHex='#'+lead.getHexString(THREE.SRGBColorSpace)}}",
"GROUPS[g].defHex=GROUPS[g].presets?('#'+GROUPS[g].presets[0][1].map(v=>v.toString(16).padStart(2,'0')).join('')):'#'+lead.getHexString(THREE.SRGBColorSpace)}}")
# lift the model above the picker panel
rep("renderer.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()","renderer.setSize(w,h,false);cam.aspect=w/h;cam.setViewOffset(w,h,0,Math.round(h*0.14),w,h);cam.updateProjectionMatrix()")
open(p,'w',encoding='utf-8').write(s)
