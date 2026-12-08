import struct,json,sys
b=open(sys.argv[1],'rb').read()
n=struct.unpack('<I',b[12:16])[0]
j=json.loads(b[20:20+n])
mats=j['materials']
for i,m in enumerate(mats): print(i,m.get('name'),m['pbrMetallicRoughness'])
print()
for nd in j['nodes']:
    if 'mesh' in nd:
        me=j['meshes'][nd['mesh']]
        print(nd.get('name'),[mats[p['material']]['name'] for p in me['primitives'] if 'material' in p])
