// Cycles lightmaps contain all scene lighting, including the direct light.
// Tell independent glTF viewers to use those colors without relighting.
const fs=require('node:fs');
const source=fs.readFileSync(process.argv[2]);
const size=source.readUInt32LE(12), gltf=JSON.parse(source.subarray(20,20+size));
const key='KHR_materials_unlit';
gltf.extensionsUsed.push(key);
for (const mat of gltf.materials) {
  mat.extensions={[key]:{}};
}
gltf.extensionsUsed=gltf.extensionsUsed.filter(x=>x!=='KHR_materials_specular');
const text=Buffer.from(JSON.stringify(gltf));
const json=Buffer.alloc(Math.ceil(text.length/4)*4,32);
text.copy(json);
const data=Buffer.concat([source.subarray(0,20),json,source.subarray(20+size)]);
data.writeUInt32LE(data.length,8);
data.writeUInt32LE(json.length,12);
fs.writeFileSync(process.argv[3],data);
