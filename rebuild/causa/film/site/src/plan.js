// how many pictures a shot has when it is complete
const PT=process.env.PHONE;
export const LEN={hero:31,fall:48,avenue:38,domino:55,bowl:38,sun:60,gates:45,sand:49,dusk:PT?108:60,final:40};
// what follows what, and how much of the page each piece takes. s: places where the camera likes to stand still [picture, how far back it draws, how far forward]
export const PLAN={shots:['hero','fall','avenue','domino','bowl','sun','gates','sand','dusk','final'],
 seq:[{n:'hero',a:14,b:30,k:[[30,64,'hero']],s:PT?[[19]]:[[28]]},
  {n:'fall',k:[[14,52,'drop'],[37,230,'orbit'],[47,70,'over']],s:PT?[[5,1],[42]]:[[5,1],[6],[14,1],[41]]},
  {n:'avenue',cut:true,k:[[26,120,'avenue'],[37,120,'screen']],s:PT?[[8,1],[14,1],[18,1],[22,1],[25,1],[34],[37,1]]:[[5,1]]},
  PT?{n:'domino',a:1,k:[[20,100,'auto'],[24.5,84,'auto2'],[42,84,'run'],[51,62,'wall'],[54,9]],s:[[12,1],[17],[22,1],[28,1],[51]]}:{n:'domino',a:1,k:[[24,130,'auto'],[42,96,'run'],[51,62,'wall'],[54,9]],s:[[24],[27,1],[49]]},
  {n:'bowl',a:0,b:8,cut:true,k:[[4,14],[8,38,'down']],hold:'bowl',len:230,s:[[8,1]]},{n:'bowl',a:23,b:23,k:[[23,0]],s:PT?[[23]]:0},
  {n:'sun',k:[[15,110,'through'],[59,260,'day']],s:PT?[[5,1],[16,1],[18],[30,1],[33],[43,1],[59]]:[[19],[28,1],[59]]},
  {n:'gates',k:[[9,70,'down2'],[13.5,130,'wallG'],[44,240,'gates']],s:PT?[[5,1],[9],[12,1],[14,1],[18,1],[20,1],[24,1],[26,1],[29,1],[32,1],[35,1],[37,1],[39,1]]:[[5,1],[13],[17,1],[19,1],[22,1],[25,1],[28,1],[30,1],[33,1],[36,1],[39,1]]},
  {n:'sand',k:[[10,90,'rise'],[36,210,'tide'],[48,84,'deep']],s:PT?[[16,1],[45]]:[[10,1],[41]]},
  PT?{n:'dusk',cut:true,k:[[7,60,'eyes'],[9,46,'screen2'],[18,74,'years'],[29,96,'walk'],[45,150,'three'],[59,90,'walk2'],[83,260,'papers'],[93,80,'walk3'],[94.5,74,'faq'],[107,110,'pass']],s:[7,18,29,37,45,59,65,71,77,83,93,107].map(k=>[k,1])}
   :{n:'dusk',cut:true,k:[[7,60,'eyes'],[13,60,'screen2'],[26,150,'three'],[43,190,'papers'],[51,90,'faq'],[59,72,'pass']],s:[[7,1],[51],[59,1]]},
  {n:'final',cut:true,soft:true,b:8,k:[[0,74,'dawn'],[8,150,'out']],s:PT?[[0],[8,1]]:[[0],[2],[8,1]]},{n:'final',a:23,b:23,k:[[23,14]],hold:'end',len:30},
 ],
 anchors:{top:0,platform:['avenue',36.6],video:['dusk',PT?7:9]}};
