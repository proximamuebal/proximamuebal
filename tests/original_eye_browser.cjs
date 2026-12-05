const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
 try{
  const page=await browser.newPage({viewport:{width:1008,height:740}});
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));
  await page.goto('file://'+path.resolve('docs/eye/index.html')+'?test=1');
  await page.waitForFunction(()=>window.eyeState&&eyeState.frames>4,{},{timeout:20000});
  const read=()=>page.evaluate(()=>({...eyeState}));
  for(const [x,y,axis,sign] of [[100,370,'yaw',-1],[908,370,'yaw',1],[504,100,'pitch',-1],[504,640,'pitch',1]]){
    await page.mouse.move(x,y);await page.waitForTimeout(1000);
    const before=await read();assert.ok(before[axis]*sign>.18,JSON.stringify(before));
    await page.mouse.down();await page.mouse.up();
    await page.waitForFunction(()=>eyeState.lid<.08&&eyeState.glitch>.10,{},{timeout:2500});
    await page.waitForFunction(()=>eyeState.lid>.42&&eyeState.glitch<.05,{},{timeout:2500});
    const after=await read();assert.ok(after[axis]*sign>.18,JSON.stringify(after));
  }
  await page.mouse.move(950,680);await page.waitForTimeout(800);const far=(await read()).pupil;
  await page.mouse.move(504,370);await page.waitForTimeout(800);const near=(await read()).pupil;
  assert.ok(far-near>.28,far+' '+near);
  const a=await read();await page.waitForTimeout(1000);const b=await read();
  console.log('Measured frame callbacks per second in headless SwiftShader:',b.frames-a.frames);
  assert.ok(b.frames-a.frames>15,'renderer stalled');
  await page.screenshot({path:'eye-browser.png'});
  assert.equal(errors.length,0,errors.join('\n'));
  console.log('PASS: live WebGL renderer, all gaze directions, click blink/glitch, pupil contraction, no page errors');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
