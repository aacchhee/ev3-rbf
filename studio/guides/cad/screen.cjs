// Offline screening only. A reviewer must still check that a pin or hole is legible.
const {chromium}=require('playwright'),fs=require('node:fs'),path=require('node:path');
const root=path.join(__dirname,'../lessons/ev3lessons');
(async()=>{
 const browser=await chromium.launch({channel:process.env.BROWSER_CHANNEL||undefined,args:['--disable-background-networking']});
 try {
   const page=await browser.newPage();
   await page.context().setOffline(true);
   const rows=['picture,width,height,content_width,content_height,edge_percent,sharp_edge_share,screen'];
   const files=fs.readdirSync(root,{recursive:true}).filter(f=>f.endsWith('.webp')).map(f=>f.replaceAll('\\','/')).sort((a,b)=>a.localeCompare(b,'en',{numeric:true}));
   for (const file of files) {
     const data=fs.readFileSync(path.join(root,file));
     const result=await page.evaluate(async data=>{
       const image=new Image();
       image.src='data:image/webp;base64,'+data;
       await image.decode();
       const {width:w,height:h}=image;
       const canvas=new OffscreenCanvas(w,h),ctx=canvas.getContext('2d',{willReadFrequently:true});
       ctx.fillStyle='#fff'; ctx.fillRect(0,0,w,h);
       ctx.drawImage(image,0,0);
       const rgba=ctx.getImageData(0,0,w,h).data;
       let x1=w,y1=h,x2=0,y2=0,edges=0,sharp=0;
       for(let y=1;y<h;y++)for(let x=1;x<w;x++){
         const i=(y*w+x)*4,v=rgba[i+1];
         if(v<218 || rgba[i]<218 || rgba[i+2]<218){
           x1=Math.min(x1,x); x2=Math.max(x2,x); y1=Math.min(y1,y); y2=Math.max(y2,y);
         }
         const diff=Math.max(Math.abs(v-rgba[i-4+1]),Math.abs(v-rgba[i-4*w+1]));
         if(diff>=18) edges++;
         if(diff>=62) sharp++;
       }
       const share=edges?100*sharp/edges:0;
       const cw=Math.max(0,x2-x1+1), ch=Math.max(0,y2-y1+1);
       const flag=Math.max(w,h)<1440?'small source':Math.max(cw,ch)<850?'small region':share<5?'soft edges':'no size or edge flag';
       return [w,h,cw,ch,(100*edges/(w*h)).toFixed(2),share.toFixed(2),flag];
     },data.toString('base64'));
     rows.push([file,...result].join(','));
   }
   fs.writeFileSync(path.join(root,'quality.csv'),rows.join('\n')+'\n');
   console.log(rows.length-1+' pages screened');
 } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
