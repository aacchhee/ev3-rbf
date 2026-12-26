// How much work a build is, worked out from the guide itself. Nobody has to keep a list.
// Counted parts where we have them. Author's pages without a count: about four parts for each building page.
const GEARS=/^(10928|3647|94925|32269|32270|18575|3648|32198|32498|3649|32072|4716|27938|62821|65413|65414|48168|48452)\D/;
const sum=lists=>lists.join(' ').split(' ').reduce((n,part)=>n+(part ? Number(part.split(':')[1]||1) : 0),0);
// Photo pages with many steps on each: counted on our own version, or judged by eye.
const KNOWN={'simple-sugo':100,seesaw:150};
module.exports=({id,own,pieces,steps,pages})=>{
  const lists=own ? own.steps.map(step=>step.parts) : pieces;
  const parts=KNOWN[id] || (lists ? sum(lists) : pages*4);
  if (!parts) return null;
  const geared=!!lists && lists.join(' ').split(' ').some(part=>GEARS.test(part));
  // Gears have to mesh and turn, so they count as extra work.
  const work=parts+(geared ? 25 : 0);
  return {work,level:work<=85 ? 'easy' : work<=140 ? 'medium' : 'hard',steps};
};
