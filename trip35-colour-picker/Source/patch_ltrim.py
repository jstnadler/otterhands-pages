p='C:/Users/JustinAdler/Switchboards/otterhands/agents/clawd-modeler/work/trip35_viewer_picker/site/index.html'
s=open(p,encoding='utf-8').read()
a="  body:{label:'Body'"
assert s.count(a)==1
s=s.replace(a,"  ltrim:{label:'Leather trim',parts:['black_trim_rings','door_hinge_catch_strips','door_catch_block']},\n"+a)
s=s.replace("min-width:52px;text-align:right","min-width:84px;text-align:right")
open(p,'w',encoding='utf-8').write(s)
