import {Hero} from './hero.js'; import {Rubber} from './rubber.js'; import {perf} from './perf.js';
export const SCENES=[[Hero,'#v-hero'],[Rubber,'#rubber']], IMAGES=[['print','print.webp',{clamp:true}],['glow','glow.webp',{clamp:true,nomip:true}],['words','words.webp',{clamp:true}]];
export function ui(app){ if(location.hash.includes('perf')) perf(app); }
