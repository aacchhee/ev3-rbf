// Link each supplemental view to a real page or a recorded LXF step.
const assert=require('node:assert/strict'),fs=require('node:fs');
module.exports=function stage(dist,supplements,models){
  const art=dist+'/illustrations';
  const pageViews={}, sequences={}, trays=require('./trays.json');
  fs.cpSync('guides/lessons/cad-parts',art+'/cad',{recursive:true});
  for(const [id,{folder,pages,special={},sources={}}] of Object.entries(require('./pages.json'))){
    const entries=pageViews[id]={};
    function add(page,dir,name,kind){
      assert.ok(supplements[id].license && +page>=1 && +page<=supplements[id].pages && !entries[page],id+' '+page);
      const file=name+'.png';
      fs.copyFileSync('guides/lessons/cad-'+dir+'/'+file,art+'/cad/'+file);
      entries[page]=[name,kind,sources[page]];
    }
    for(const page of pages) add(page,folder,id+'-p'+page,'detail');
    for(const [page,[name,kind]] of Object.entries(special)) add(page,'drive',name,kind);
    // Offer the detail on its source pages too, even between chapter milestones.
    for(const [page,source] of Object.entries(sources)){
      for(const n of source.match(/\d+/g)){
        assert.ok(+n>0 && +n<=supplements[id].pages && entries[page]);
        entries[n]??=entries[page];
      }
    }
  }
  const steps=art+'/sequences';
  fs.mkdirSync(steps,{recursive:true});
  const ends={'triple-torque':[5,11,18,19,28,35],'flipper-sumo':[0,7,22,30,35,44]};
  for(const [id,order] of Object.entries(require('./order.json'))){
    const ranges=sequences[id]=ends[id].map(()=>[]);
    assert.equal(models[id][3].length,ranges.length);
    const refs=new Set();
    for(const [n,,added] of order){
      assert.match(n,/^[1-9]\d*(\.\d+)?$/);
      const group=ends[id].findIndex(last=>parseInt(n)<=last);
      assert.ok(group>=0);
      if(!n.includes('.')) for(const ref of added){
        assert.ok(!refs.has(ref),'Repeated '+id+' reference '+ref);
        refs.add(ref);
      }
      ranges[group].push(n);
      if(order.some(([s])=>s===n+'.1')) assert.ok(!trays[id][n]);
      else for(const entry of trays[id][n].split(' ')){
        const [part,quantity]=entry.split(':');
        assert.match(quantity,/^[1-9]\d*$/);
        assert.ok(fs.existsSync(art+'/cad/'+part+'.png'),entry);
      }
      const file=id+'-s'+n+'.png';
      fs.copyFileSync('guides/lessons/cad-steps/'+file,steps+'/'+file);
      supplements[id].bytes+=fs.statSync(steps+'/'+file).size;
    }
    assert.equal(refs.size,id==='triple-torque'?132:121);
  }
  require('./credits.cjs').check(art+'/cad');
  require('./credits.cjs').check(steps);
  return {pageViews,sequences,trays};
};
