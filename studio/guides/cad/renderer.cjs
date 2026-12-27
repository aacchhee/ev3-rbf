// Orthographic software renderer for static LDraw teaching plates.
const fs=require('node:fs'),path=require('node:path'),z=require('node:zlib');
const source=require(process.env.EV3_CAD_SOURCE || '../../../build/cad.json');
const palette={0:'303c49',1:'1662c8',2:'00a06c',4:'d32222',7:'a2a6af',14:'ffc929',15:'edf1f4',16:'adb5bd',19:'cab680',25:'fc9637',28:'897d62',47:'dee8ee',71:'abb3bd',72:'69737e',80:'999fa5',135:'a5acb6',179:'adb4bc',256:'252c34',32:'19272d',324:'d95930',494:'c4c5c6',334:'cba254',10:'99c9b7',8:'535866',151:'d8dce2'};
const identity=[1,0,0,0,1,0,0,0,1];
function dot(a,b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
const diff=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]];
const cross=([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x];
function unit(v){const l=Math.sqrt(dot(v,v))||1;return v.map(n=>n/l)}
function rot(m,[x,y,z]){return [m[0]*x+m[1]*y+m[2]*z,m[3]*x+m[4]*y+m[5]*z,m[6]*x+m[7]*y+m[8]*z]}
function mul(a,b){return a.map((_,i)=>{const r=i-i%3,c=i%3;return a[r]*b[c]+a[r+1]*b[c+3]+a[r+2]*b[c+6]})}
const parsed={},cache={};
function shape(name,col) {
  const key=name+'-'+col;
  if(cache[key])return cache[key];
  const faces=[];
  function walk(filename,color,mat,pos){
    if(!source[filename])throw Error(filename);
    const list=parsed[filename]??=source[filename].map(line=>{
      const args=line.trim().split(/\s+/);
      const ref=args[0]==='1'?args.pop().replaceAll('\\','/').toLowerCase():null;
      return [ref,...args.map(Number)];
    });
    for (const [ref,type,ink,...v] of list) {
      // A clear LCD cover would hide the display in this opaque renderer.
      const c=ref==='99148p01.dat' && ink===47 ? 72 : ink===16||ink===24 ? color : ink;
      const point=index=>add(pos,rot(mat,v.slice(index,index+3)));
      if(type===1) walk(ref,c,mul(mat,v.slice(3)),point(0));
      if(type===3||type===4) {
        const a=point(0),b=point(3),d=point(6);
        faces.push([c,a,b,d]);
        if(type===4)faces.push([c,a,d,point(9)]);
      }
    }
  }
  walk(name+'.dat',col,identity,[0,0,0]);
  return cache[key]=faces;
}
const colors={};
function rgb(c){return colors[c]??=(palette[c]||'b4bbc7').match(/../g).map(n=>parseInt(n,16))}
function int(n){const b=Buffer.alloc(4);b.writeUInt32BE(n);return b}
function chunk(name,bytes=Buffer.alloc(0)){
 const buf=Buffer.concat([Buffer.from(name),bytes]);
 return Buffer.concat([int(bytes.length),buf,int(z.crc32(buf))]);
}
// With an outline width, new pieces get a violet contour and earlier ones turn paler.
function render(parts,eye,size,file,ss=2,up=[0,-1,0],previous=0,outline=0){
  const f=unit(eye),r=unit(cross(up,f)),d=cross(r,f);
  // LDraw has positive Y down. Right-handed view.
  const camera=[...r,...d,...f];

  let xmin=Infinity,xmax=-Infinity,ymin=Infinity,ymax=-Infinity;
  const instances=parts.map(([id,col,pos=[0,0,0],mat=identity])=>{
    const faces=shape(id,col),m=mul(camera,mat),t=rot(camera,pos);
    for(const F of faces) for(let i=1;i<=3;i++){
      const [x,y]=add(rot(m,F[i]),t);
      if(x<xmin)xmin=x;if(x>xmax)xmax=x;
      if(y<ymin)ymin=y;if(y>ymax)ymax=y;
    }
    return {faces,m,t};
  });
  const scale=(size-12)*ss/Math.max(xmax-xmin,ymax-ymin);
  const w=Math.ceil((xmax-xmin)*scale/ss)+12,h=Math.ceil((ymax-ymin)*scale/ss)+12;
  const W=w*ss,H=h*ss;
  const depth=new Float32Array(W*H).fill(-1e6),paint=new Uint32Array(W*H).fill(0xffffff);
  const normals=new Int8Array(W*H*3);
  const lamp=unit([-.45,-.82,.65]);
  // Assembly sequences keep new pieces at full contrast. Track which ones
  // survive the depth test so a hidden addition can get a different camera.
  const owners=new Uint16Array(W*H);
  let partIndex=0;
  for(const {faces,m,t} of instances){
    partIndex++;
    function project(v){
      const [x,y,z]=rot(m,v);
      return [(x+t[0]-xmin)*scale+6*ss,(y+t[1]-ymin)*scale+6*ss,(z+t[2])*scale];
    }
    for(const [color,p,q,o] of faces) {
      const a=project(p),b=project(q),c=project(o);
      const u=diff(b,a),v=diff(c,a),n=cross(u,v);
      if(Math.abs(n[2])<1e-5) continue;
      const normal=unit(n[2]<0?n.map(x=>-x):n);
      const sun=dot(normal,lamp);
      const light=.74+.32*Math.max(0,sun)+.11*normal[2]-.085*normal[1]-.055*normal[0];
      const shine=34*Math.pow(Math.max(0,dot(normal,[-.24,-.38,.893])),12);
      const [R,G,B]=rgb(color).map(v=>Math.min(252,Math.round(v*light+shine)));
      const shade=(R<<16)|(G<<8)|B;
      const x0=Math.ceil(Math.min(a[0],b[0],c[0])),x1=Math.floor(Math.max(a[0],b[0],c[0]));
      const y0=Math.ceil(Math.min(a[1],b[1],c[1])),y1=Math.floor(Math.max(a[1],b[1],c[1]));
      for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){
        const s=((x-a[0])*v[1]-(y-a[1])*v[0])/n[2],l=((y-a[1])*u[0]-(x-a[0])*u[1])/n[2];
        if(s< -1e-7||l< -1e-7||s+l>1.0000001)continue;
        const off=y*W+x,z=a[2]+s*u[2]+l*v[2];
        if(z<=depth[off])continue;
        depth[off]=z;paint[off]=shade;
        owners[off]=partIndex;
        for(let i=0;i<3;i++)normals[off*3+i]=normal[i]*125;
      }
    }
  }
  const edges=[1,-1,W,-W];
  // Two parts of the same colour in one plane would look like a single part.
  const level=125*125*.97;
  function seam(p,q,cosine){
    if(cosine<level || owners[p]===owners[q] || !owners[p] || !owners[q])return false;
    return [16,8,0].every(shift=>Math.abs((paint[p]>>shift&255)-(paint[q]>>shift&255))<4);
  }
  const contour=outline?border():null;
  function border(){
    const reach=outline*ss,mask=new Uint8Array(W*H),around=[];
    for(let y=-reach;y<=reach;y++)for(let x=-reach;x<=reach;x++)if(x*x+y*y<=reach*reach)around.push([x,y]);
    for(let y=1;y<H-1;y++)for(let x=1;x<W-1;x++){
      const at=y*W+x;
      if(owners[at]<=previous || edges.every(e=>owners[at+e]>previous))continue;
      for(const [i,j] of around){
        const X=x+i,Y=y+j;
        if(X>=0&&Y>=0&&X<W&&Y<H&&owners[Y*W+X]<=previous)mask[Y*W+X]=1;
      }
    }
    return mask;
  }
  const rows=Buffer.alloc(h*(1+w*3));
  const visible=Array(instances.length).fill(0);
  let k=0;
  for(let y=0;y<h;y++){
    rows[k++]=0;
    for(let x=0;x<w;x++){
      let R=0,G=0,B=0;
      for(let i=0;i<ss;i++)for(let j=0;j<ss;j++){
        const at=(y*ss+j)*W+x*ss+i;
        if(contour?.[at]){R+=82;G+=64;B+=190;if(owners[at])visible[owners[at]-1]++;continue;}
        const ink=paint[at];
        let edge=0;
        if(ink!==0xffffff) for(const e of edges) {
          const v=at+e;
          if(depth[at]-depth[v]>3.5)edge=.78;
          else if (Math.abs(depth[at]-depth[v])<4 && !edge) {
            let cosine=0;
            for(let axis=0;axis<3;axis++)cosine+=normals[3*at+axis]*normals[3*v+axis];
            if(cosine<9900 || seam(at,v,cosine))edge=.44;
          }
        }
        if(owners[at]){
          visible[owners[at]-1]++;
          if(owners[at]<=previous){
            const grey=Math.round(outline ? 190+.16*(ink&255)-55*edge : 148+.3*(ink&255)-65*edge);
            R+=grey;G+=grey+7;B+=grey+14;
            continue;
          }
        }
        const line=(ink>>16)<75?136:18;
        R+=(ink>>16)*(1-edge)+line*edge;G+=((ink>>8)&255)*(1-edge)+(line+10)*edge;B+=(ink&255)*(1-edge)+(line+19)*edge;
      }
      for(const value of [R,G,B])rows[k++]=Math.round(value/ss/ss);
    }
  }
  const png=Buffer.concat([
    Buffer.from('89504e470d0a1a0a','hex'),
    chunk('IHDR',Buffer.concat([int(w),int(h),Buffer.from([8,2,0,0,0])])),
    ...require('./credits.cjs').texts(file).map(text=>chunk('tEXt',text)),
    chunk('IDAT',z.deflateSync(rows,{level:7})),chunk('IEND')
  ]);
  fs.writeFileSync(file,png);
  return previous>0||outline ? visible.slice(previous).map(n=>Math.round(n/ss/ss)) : [];
}
module.exports={render,shape,rot,mul,add,diff,identity};
