// how many pictures a shot has when it is complete
export const LEN={hero:31,fall:48,avenue:38,domino:55,bowl:38,sun:60,gates:45,sand:49,dusk:60,final:40};
// what follows what, and how much of the page each piece takes
export const PLAN={shots:['hero','fall','avenue','domino','bowl','sun','gates','sand','dusk','final'],
 seq:[{n:'hero',a:14,b:30,k:[[30,64,'hero']]},
  {n:'fall',k:[[14,52,'drop'],[37,230,'orbit'],[47,70,'over']]},
  {n:'avenue',cut:true,k:[[26,120,'avenue'],[37,120,'screen']]},
  {n:'domino',a:1,k:[[24,130,'auto'],[42,96,'run'],[51,62,'wall'],[54,9]]},
  {n:'bowl',a:0,b:8,cut:true,k:[[4,14],[8,38,'down']],hold:'bowl',len:230},{n:'bowl',a:23,b:23,k:[[23,0]]},
  {n:'sun',k:[[15,110,'through'],[59,260,'day']]},
  {n:'gates',k:[[9,70,'down2'],[13.5,130,'wallG'],[44,240,'gates']]},
  {n:'sand',k:[[10,90,'rise'],[36,210,'tide'],[48,84,'deep']]},
  {n:'dusk',cut:true,k:[[7,60,'eyes'],[13,60,'screen2'],[26,150,'three'],[43,190,'papers'],[51,90,'faq'],[59,72,'pass']]},
  {n:'final',cut:true,soft:true,b:8,k:[[0,74,'dawn'],[8,150,'out']]},{n:'final',a:23,b:23,k:[[23,14]],hold:'end',len:30},
 ],
 anchors:{top:0,platform:['avenue',36.6],video:['dusk',9]}};
