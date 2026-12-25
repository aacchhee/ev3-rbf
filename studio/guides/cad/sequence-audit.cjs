// Rebuild the source-first index offline from the same order and trays as the reader.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const order=require('./order.json'), trays=require('./trays.json'), cameras=require('./cameras.json');
const folder=path.resolve(__dirname,'../lessons/cad-steps');
const models={
  'triple-torque':{
    title:'Triple Torque Battlebot', panel:15, source:'TripleTorqueBattlebot', photo:'31909192345',
    overview:'../cad-drive/AUDIT.md#triple-torque-battlebot',
    read:'Follow the 35 top-level steps. Each drive side has a 12-tooth pinion and a 36-tooth gear. David Luders uses contrasting colours in his explanation. Both gears in the LXF are black.',
    wiring:'The model places the colour sensors on 1 and 4 and the ultrasonic sensor on 2. The classroom lesson uses 1 and 3 for colour and 4 for ultrasound. The six pairs of plug references are 2–3, 5–6, 7–8, 9–10, 11–12 and 13–14.',
    checks:{
      1:'Face the colour sensor down and join its bracket and two rails to the first large motor.',
      6:'Put the tyre on its rim and line up the 36-tooth wheel gear with the motor pinion. Check the spacers before covering this side.',
      12:'Bridge the sides with the rectangular frame. Add the opposite motor and colour sensor. Keep the space between the motors open.',
      '19.1':'Build the centre lift separately. Compare both bent arms at 19.3–19.8, align their tips and add two red axles at 19.9–19.10. Mount the whole unit at 19.',
      20:'Brace the chassis, then fit the opposite pinion, axle, wheel and retaining bush. Compare the two gear pairs.',
      23:'Steps 23 and 24 seat four blue axle ends in the chassis. In steps 24 and 25, fit the hollow ends of the four red stop pins over the exposed round blue ends. The four pairs sit along the same beam.',
      '29.1':'Build the ultrasonic bracket separately and check that the sensor faces forward above the lift before fitting the unit at 29.',
      30:'Add the two side supports. Leave access to the sockets for the cable ends.',
      '35.1':'Match the plug groups to the two rows of EV3 sockets. Seat the brick with the numbered inputs facing forward at 35.'
    }
  },
  'flipper-sumo':{
    title:'Flipper SumoBot',panel:19,source:'Flipper',photo:'31139925151',
    overview:'../../cad/sumo/README.md#flipper-sumobot',
    read:'Set aside the remote in step 1, reference 121. Each number below is a substep of the robot in step 2. For example, 7.3 is the third operation within step 2 → 7. The designer’s explanation identifies the optional sensor mounts at the front.',
    wiring:'The model places infrared on 2 and colour on 4. The classroom lesson uses 3 for colour and 4 for infrared. The five pairs of plug references are 1–2, 4–5, 6–7, 8–9 and 10–11.',
    checks:{
      1:'Join the large motors with two frames. One lies flat and the other stands upright. Leave the centre open.',
      '7.1':'Build the medium motor support on a separate beam. Line up the red motor output with the opening in the upright frame when attaching it at 7.',
      8:'Brace the frame. Check both sides for exposed pin ends and space for the brick.',
      17:'Seat the brick with the numbered inputs facing forward. Fit the colour sensor facing down at 20 and the first two wheels side by side at 21 and 22.',
      23:'Support the front axle. Check the small bevel gear at 25 against the larger one at 29. Join the two arms with the cross axle at 30.',
      31:'Pin on the front beam. Turn the assembly and fit the other pair of wheels at 34 and 35.',
      36:'Fit the red brace and two small rear wheels. Compare the plugs with both ends of each cable.',
      42:'Face the infrared sensor over the arms. The optional red axles at 43 and 44 stand upright. The LXF leaves their mounts empty.'
    }
  }
};
const lines=['# Triple Torque and Flipper step drawings','',
  '## Read the original designs first','',
  'Open David Luders’ descriptions, pictures and LXF files. In each archive, read BuildingInstructions in IMAGE100.LXFML. List the new pieces, colours, holes and orientations before opening our drawings. Check which parts stay in place and which form a separate module.',''];
const remote='https://ev3lessons.com/RobotDesigns/';
for(const m of Object.values(models)){
  lines.push('- **'+m.title+'** · [EV3Lessons description](https://ev3lessons.com/en/RobotDesigns.html#panel'+m.panel+') · [Original picture]('+remote+'images/'+m.source+'.png) · [LXF with instructions]('+remote+'instructions/'+m.source+'.lxf) · [Designer’s explanation](https://www.flickr.com/photos/42988571%40N08/'+m.photo+'/)');
}
lines.push('','## Compare each step','',
  'The LXF column opens our drawing. Whole numbers advance the main assembly. Decimal steps build a separate unit, then the next whole number attaches it. That row reuses all its references. Muted pieces were added earlier. A tray counts each motor and hub together. Plug images show cable ends. The source files do not specify how to route the cables.','',
  'Numbers in the reference column identify Part elements in the original LXF. Tray links use LDraw identifiers. A suffix after an underscore specifies a colour. Compare the [source camera directions and reference order](../../cad/order.json) with the [alternate camera directions](../../cad/cameras.json). Inspect the newly added pieces at those angles for occlusion.','',
  'Both original robots use drive ports A and D and lift port B. For the [classroom programs](../../../../EV3LESSONS.md) use B and C for drive and A for lift. Read the last [translated caption](../ev3lessons.yml) for each robot before connecting the sensors.','');
const expected=new Set(),parts=new Set();
for(const [id,model] of Object.entries(models)){
  lines.push('## '+model.title,'',model.read+' [Overview drawings and checks]('+model.overview+').','',model.wiring,'');
  for(const [step,,refs] of order[id]){
    if(model.checks[step])lines.push('','### From '+step,'',model.checks[step],'',
      '| LXF | Parts to add | LXF references | Camera |','|---|---|---|---|');
    const file=id+'-s'+step+'.png';
    expected.add(file);
    const pieces=trays[id][step]?.split(' ').map(item=>{
      const [key,count]=item.split(':');
      const extra=key.includes('_');
      const picture='../'+(extra?'cad-parts':'cad')+'/'+key+'.png';
      assert.ok(fs.existsSync(path.join(folder,picture)),picture);
      if(extra)parts.add(key+'.png');
      return count+' × ['+key+']('+picture+')';
    });
    if(!pieces)assert.ok(model.checks[step+'.1']);
    lines.push('| ['+step+']('+file+') | '+(pieces?.join(', ')||'Attach assembled unit')+' | '+refs.join(' ')+' | '+(cameras[id][step]?'Adjusted':'LXF')+' |');
  }
}
lines.push('','[Rebuild the drawings](../../cad/README.md) · [Design credits and CC BY-NC-SA 4.0 licence](../README.md#redrawn-views). These notes describe a digital assembly. Physical fit still needs checking.');
for(const [dir,names] of [['.',expected],['../cad-parts',parts]]){
  assert.deepEqual(fs.readdirSync(path.join(folder,dir)).filter(n=>n.endsWith('.png')).sort(),[...names].sort());
}
const file=path.join(folder,'AUDIT.md'),body=lines.join('\n').replace(/\n{3,}/g,'\n\n')+'\n';
if(process.argv.includes('--check'))assert.equal(fs.readFileSync(file,'utf8').replaceAll('\r\n','\n'),body);
else fs.writeFileSync(file,body);
console.log(expected.size+' step views and '+parts.size+' additional part illustrations indexed');
