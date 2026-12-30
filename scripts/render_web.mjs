#!/usr/bin/env node
/** Deterministic Playwright frame capture. Scene contract: window.ready, window.DURATION, window.renderAt(t). */
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { chromium } from 'playwright';

const [sceneArg, projectArg, outArg, fpsArg, widthArg, heightArg] = process.argv.slice(2);
if (!sceneArg || !projectArg || !outArg) {
  console.error('Usage: node scripts/render_web.mjs <scene.html> <project.json> <out_dir> [fps] [width] [height]');
  process.exit(2);
}
const projectPath = path.resolve(projectArg);
const scenePath = path.resolve(sceneArg);
const root = process.cwd();
const rootReal = fs.realpathSync(root);
const sceneReal = fs.realpathSync(scenePath);
if (sceneReal !== rootReal && !sceneReal.startsWith(rootReal + path.sep)) throw new Error('Scene must be inside the project root');
const outputDir = path.resolve(outArg);
const project = JSON.parse(fs.readFileSync(projectPath, 'utf8'));
const fps = Number(fpsArg || project.fps);
const width = Number(widthArg || project.width);
const height = Number(heightArg || project.height);
if (![fps,width,height,project.duration].every(Number.isFinite) || fps <= 0 || width <= 0 || height <= 0 || project.duration <= 0) throw new Error('Invalid render dimensions, fps or duration');
const totalFrames = Math.round(project.duration * fps);
fs.mkdirSync(outputDir, {recursive:true});
const mime = {'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp','.glb':'model/gltf-binary','.gltf':'model/gltf+json','.bin':'application/octet-stream','.ktx2':'image/ktx2','.css':'text/css'};
const safePath = (urlPath) => {
  const decoded = decodeURIComponent(urlPath.split('?')[0]);
  const candidate = path.resolve(root, '.' + decoded);
  if (candidate !== root && !candidate.startsWith(root + path.sep)) return null;
  if (!fs.existsSync(candidate)) return candidate;
  const real = fs.realpathSync(candidate);
  if (real !== rootReal && !real.startsWith(rootReal + path.sep)) return null;
  return real;
};
const server = http.createServer((req,res) => {
  const filePath = safePath(req.url || '/');
  if (!filePath || !fs.existsSync(filePath) || !fs.statSync(filePath).isFile()) { res.writeHead(404); res.end('Not found'); return; }
  const ext = path.extname(filePath).toLowerCase();
  res.writeHead(200, {'Content-Type':mime[ext] || 'application/octet-stream','X-Content-Type-Options':'nosniff','Cache-Control':'no-store'});
  fs.createReadStream(filePath).pipe(res);
});
let browser;
try {
  await new Promise((resolve,reject) => { server.once('error',reject); server.listen(0,'127.0.0.1',resolve); });
  const port = server.address().port;
  const rel = path.relative(root,scenePath).split(path.sep).map(encodeURIComponent).join('/');
  browser = await chromium.launch({headless:true,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const page = await browser.newPage({viewport:{width,height},deviceScaleFactor:1});
  const errors=[];
  page.on('console',m=>{if(m.type()==='error') errors.push(m.text());});
  page.on('pageerror',e=>errors.push(e.message));
  await page.addInitScript(p=>{window.PROJECT=p;window.DURATION=p.duration;},project);
  await page.goto(`http://127.0.0.1:${port}/${rel}`,{waitUntil:'networkidle'});
  await page.waitForFunction(() => window.ready === true || (window.ready && typeof window.ready.then === 'function'),{timeout:60000});
  await page.evaluate(async()=>{if(window.ready && typeof window.ready.then==='function') await window.ready;});
  await page.waitForFunction(() => typeof window.renderAt === 'function');
  for(let i=0;i<totalFrames;i++){
    const t=i/fps;
    await page.evaluate(async time=>{await window.renderAt(time); if(window.renderer?.backend?.device?.queue?.onSubmittedWorkDone) await window.renderer.backend.device.queue.onSubmittedWorkDone();},t);
    await page.screenshot({path:path.join(outputDir,`f${String(i).padStart(5,'0')}.png`),type:'png'});
    if(i%Math.max(1,fps)===0) process.stdout.write(`captured ${i+1}/${totalFrames}\r`);
  }
  fs.writeFileSync(path.join(outputDir,'render-log.json'),JSON.stringify({scene:scenePath,project:projectPath,fps,width,height,totalFrames,consoleErrors:errors},null,2));
  console.log(`\nCaptured ${totalFrames} frames. Console/page errors: ${errors.length}`);
  if(errors.length) { console.error(errors.join('\n')); process.exitCode=1; }
} finally {
  if(browser) await browser.close();
  await new Promise(resolve=>server.close(()=>resolve()));
}
