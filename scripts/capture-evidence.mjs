// Real local browser run, not a live Groq/n8n/Google run.
import {chromium} from 'playwright';
import {spawn} from 'node:child_process';
import {mkdir} from 'node:fs/promises';
const port=8080,base='http://127.0.0.1:'+port;
const child=spawn(process.execPath,['server.js'],{env:{...process.env,PORT:String(port),HOSTED_MODE:'0',RENDER:'false',GROQ_API_KEY:'',AI_PROVIDER:'groq'},stdio:'inherit'});
let browser;
try{
 for(let i=0;i<50;i++){try{if((await fetch(base+'/healthz')).ok)break;}catch{}await new Promise(r=>setTimeout(r,200));}
 browser=await chromium.launch({headless:true});const page=await browser.newPage({viewport:{width:1440,height:1050},deviceScaleFactor:1});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await mkdir('screenshots',{recursive:true});await page.goto(base);
 await page.locator('#ai').click();await page.locator('#run').waitFor({state:'visible'});await page.locator('#run').click();await page.locator('#results').waitFor({state:'visible'});
 await page.locator('#insights').scrollIntoViewIfNeeded();await page.locator('#insights').screenshot({path:'screenshots/01-local-review-intelligence.png'});
 await page.locator('#pulseStep').screenshot({path:'screenshots/02-local-weekly-pulse.png'});
 await page.locator('#feeStep').screenshot({path:'screenshots/03-local-fee-explainer.png'});
 await page.locator('#approver').fill('QA demo reviewer');await page.locator('#approval').screenshot({path:'screenshots/04-local-pending-approval.png'});await page.locator('#reject').click();
 if(!await page.locator('#execution').textContent().then(s=>s.includes('Rejected')))throw Error('Reject failed');
 if(!await page.locator('#savedDocument').textContent().then(s=>s.includes('No approved entries')))throw Error('Rejection wrote a document');
 await page.locator('#run').click();await page.locator('#results').waitFor({state:'visible'});await page.locator('#approver').fill('QA demo reviewer');await page.locator('#approve').click();await page.locator('#execution').filter({hasText:'Approved.'}).waitFor();
 await page.locator('#approval').screenshot({path:'screenshots/05-local-approved.png'});
 await page.locator('#savedDraft').evaluate(e=>e.closest('details').open=true);
 await page.locator('#evidence').scrollIntoViewIfNeeded();await page.locator('#decisionHistory').screenshot({path:'screenshots/06-local-decision-history.png'});
 await page.locator('#savedDocument').screenshot({path:'screenshots/07-local-saved-document.png'});await page.locator('#savedDraft').screenshot({path:'screenshots/08-local-unsent-draft.png'});
 const before=await page.locator('#decisionHistory').textContent();await page.reload();await page.locator('#ai').click();await page.locator('#run').waitFor({state:'visible'});await page.locator('#run').click();await page.locator('#results').waitFor({state:'visible'});if(await page.locator('#decisionHistory').textContent()!==before)throw Error('History did not persist');
 if(errors.length)throw Error(errors.join('; '));console.log('Real local browser verification passed. No external account calls.');
}finally{if(browser)await browser.close();child.kill();}
