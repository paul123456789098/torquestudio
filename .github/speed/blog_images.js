// Smaller copies of the blog pictures, next to the originals (the originals are never touched).
//   node .github/speed/blog_images.js            makes what is missing for every blog-aNN-card.webp and blog-aNN-inline.webp
//   node .github/speed/blog_images.js --force    makes all of them again
// Needs the sharp package. A new article needs its copies before it is published: its pages name them in srcset.
const fs=require('fs'),path=require('path');let sharp;try{sharp=require('sharp')}catch(e){sharp=require('/opt/npm-tools/node_modules/sharp')}
// a browser draws a copy a little softer than it draws the big original (one more resize on the way): this much sharpening per width gives
// the same amount of detail on the screen (edge energy 0.97-1.02 of the original's, compared at 14 real sizes)
const SHARPEN={320:{sigma:.5,m1:.5,m2:.5},640:{sigma:.5,m1:.7,m2:.7},1200:{sigma:.6,m1:1,m2:1}};
const ROOT=path.join(__dirname,'../..'),FORCE=process.argv.includes('--force');
const JOBS=fs.readdirSync(ROOT).filter(f=>/^blog-a\d+-(card|inline)\.webp$/.test(f)).map(f=>[f,f.replace('.webp',''),/card/.test(f)?[320,640,800,1200]:[800,1200]]);
JOBS.push(['lamplight/img/g-gold-alley.776cdd62.webp','blog-a07-gold-alley',[640]]);   // the three-language banner in article a07
(async()=>{let n=0;for(const [src,name,widths] of JOBS)for(const w of widths){const out=path.join(ROOT,`${name}-${w}.webp`);if(fs.existsSync(out)&&!FORCE)continue;
  let img=sharp(path.join(ROOT,src)).resize({width:w,kernel:'lanczos3'});if(SHARPEN[w])img=img.sharpen(SHARPEN[w]);
  await img.webp({quality:86,effort:6,smartSubsample:true}).toFile(out);n++;console.log(path.basename(out),(fs.statSync(out).size/1024).toFixed(1)+' KB')}
  console.log(n+' files made')})();
