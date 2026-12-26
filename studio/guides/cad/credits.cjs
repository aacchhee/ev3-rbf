// PNG tEXt values use Latin-1. Keep the credit with the image even outside the reader.
const path=require('node:path');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const brothers='Sanjay Seshan & Arvind Seshan';
const sahar='Ahmad Sahar, Tomafuwi Productions';
const designs={
  enterprise:[brothers,'Enterprise.pdf'],
  discovery:[brothers,'discovery.pdf'],
  'droidbot-jr':[brothers+' (instructions by Anderson Harayashiki Moreira)','DroidJR.pdf'],
  'nxt-driving-base':['Muhannad Al-Khodari, roboticarena.net','NXTBase.pdf'],
  'simple-sugo':['Phil Malone, GEARS','EV3SuGo.pdf'],
  cor3:['Michael Buss Andersen','COR3.pdf'],
  homi3:['Markus Böge, Team SAPfinity','HOMI.pdf'],
  'im-possible-too':['Stu Nicholls','impossible-too.pdf'],
  sambot:['Anderson Harayashiki Moreira','SamBot.pdf'],
  porter:['Young-jun Yi, Funers','Porter.pdf'],
  seesaw:['Young-jun Yi, Funers','Seesaw.pdf'],
  'quadcopter-controller':[brothers,'Controller.pdf'],
  quadcopter:[brothers,'Quadcopter.pdf'],
  endeavour:[brothers,'Endeavour.lxf'],
  'compact-bot':['Brian Wheeler, Hoosier Girlz','compact-bot_ball-caster.lxf'],
  'triple-torque':['David Luders','TripleTorqueBattlebot.lxf'],
  'droidbot-2':[brothers+' (instructions by XCode Monks)','droidbot2instructions.pdf#page=138'],
  cyberbot:[brothers,'cyberbot.lxf'],
  nxtbot:['Tim, Team Cassapeia','NXTBot.lxf'],
  'nxt-camp-bot':['Sam Last','campbotNXT.lxf'],
  'four-wheel-sumo':['Sam Last','4WheelDriveSumoBot.lxf'],
  'flipper-sumo':['David Luders','Flipper.lxf'],
  wytch3:[sahar,'wytch3.pdf#page=80'],
  'driving-bas3':[sahar,'DrivingBas3.pdf'],
  'nxt-rov3r':[sahar,'NXTRov3r.pdf'],
  'east3r-bunny':[sahar,'EAST3RBUNNY.pdf'],
  roost3r:[sahar,'ROOST3R.pdf']
};
const fllCasts = {
  'fll-3': 'https://www.fllcasts.com/materials/3-easybot-build-with-lego-mindstorms-ev3',
  'fll-265': 'https://www.fllcasts.com/materials/265-five-minute-bot',
  'fll-337': 'https://www.fllcasts.com/materials/337-ev3-easy-bot-v2',
  'fll-414': 'https://www.fllcasts.com/materials/414-led-simple-lego-mindstorms-ev3-line-following-robot'
};
function fields(file){
  const name=path.basename(file,'.png');
  const fllId=Object.keys(fllCasts).find(key=>name.startsWith(key+'-'));
  if(fllId) return {
    Copyright:'Original design by FLLCasts. Independent illustration by ev3-rbf contributors.',
    Source:fllCasts[fllId],
    Description:'Proposed assembly based on the public preview. Hidden connections are inferred.',
    'LDraw terms':'https://library.ldraw.org/documentation/licenses-and-legal/legal-information'
  };
  if(name.startsWith('track3r-')) return {
    Copyright:'TRACK3R model by Philippe Hurbain [Philo]. Steps adapted by ev3-rbf contributors.',
    License:'https://creativecommons.org/licenses/by/2.0/',
    Source:'https://library.ldraw.org/omr/sets/1018',
    Description:'31313-1. Regrouped assemblies, omitted stickers and cables. Parts from LDraw.org.'
  };
  if(name.startsWith('wytch3-reference')) return {
    Copyright:'Original guide (c) 2020 EV3Lessons.com. Brick Studio adaptation under CC BY-NC-SA 4.0.',
    License:'https://creativecommons.org/licenses/by-nc-sa/4.0/',
    Source:'https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf',
    Description:'By '+sahar+'. Reconstructed from photos with parts from LDraw.org. '+
      'Base adapted from Philippe Hurbain, https://library.ldraw.org/omr/sets/1018, '+
      'https://creativecommons.org/licenses/by/2.0/.'
  };
  const id=Object.keys(designs).find(key=>name===key||name.startsWith(key+'-'));
  const loose=/^[0-9a-z]+_\d+$/.test(name);
  const part=loose||/^\d+[a-z]?$/.test(name);
  assert.ok(id||part,'Missing drawing credit for '+name);
  const source=part?'https://library.ldraw.org/':'https://ev3lessons.com/RobotDesigns/instructions/'+designs[id][1];
  const page=name.match(/-p([1-9]\d*)$/)?.[1];
  const credit=loose?'Part '+name.split('_')[0]+' for David Luders EV3 guides':part?'Part '+name+' for the Enterprise and Discovery guides by '+brothers:'Original design by '+designs[id][0];
  return {
    Copyright:id==='simple-sugo'
      ? 'Original design (c) GEARS Inc., Phil Malone. Brick Studio redraw under CC BY-NC-SA 4.0.'
      : 'Brick Studio redraw under CC BY-NC-SA 4.0. Original guides (c) 2020 EV3Lessons.com.',
    License:'https://creativecommons.org/licenses/by-nc-sa/4.0/',
    Source:page ? source.split('#')[0]+'#page='+page : source,
    Description:credit+'. Redrawn with parts from LDraw.org.'
  };
}
function texts(file){
  return Object.entries(fields(file)).map(([key,value])=>Buffer.from(key+'\0'+value,'latin1'));
}
function check(dir){
  const files=fs.readdirSync(dir).filter(name=>name.endsWith('.png'));
  for(const file of files){
    const png=fs.readFileSync(path.join(dir,file));
    const records=[];
    for(let offset=8;offset<png.length;){
      const n=png.readUInt32BE(offset);
      const type=png.toString('ascii',offset+4,offset+8);
      if(type==='tEXt') records.push(png.subarray(offset+8,offset+8+n));
      offset+=12+n;
    }
    for(const field of texts(file)) assert.ok(records.some(record=>record.equals(field)),
      file+' is missing '+field.toString('latin1').split('\0')[0]);
  }
  console.log(files.length+' redrawn PNGs checked for licences, credits and sources');
}
module.exports={texts,check};
