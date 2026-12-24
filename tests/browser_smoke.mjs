/** Optional browser check: set MIAS_PLAYWRIGHT_PATH if Playwright is not local. */
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
const {chromium}=await import(process.env.MIAS_PLAYWRIGHT_PATH||'playwright');
const base=process.env.MIAS_TEST_URL||'http://127.0.0.1:8765';
const output=path.resolve('.validation/browser');await fs.mkdir(output,{recursive:true});
const browser=await chromium.launch({executablePath:process.env.MIAS_CHROMIUM||'/usr/bin/chromium',headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const page=await browser.newPage({viewport:{width:1440,height:1000},acceptDownloads:true});
const errors=[];page.on('pageerror',e=>errors.push(e.message));
const failed=[];page.on('response',r=>{if(r.status()>=400)failed.push(`${r.status()} ${r.url()}`);});
await page.goto(base,{waitUntil:'networkidle'});
await page.waitForSelector('#case-1:not([hidden])');
assert.equal(await page.locator('[role=tab]').count(),5);
assert.deepEqual(await page.locator('#language option').evaluateAll(options=>options.map(o=>o.value)),['en','fr','nl','vi']);
assert.equal(await page.locator('html').getAttribute('lang'),'en');
assert.equal(await page.locator('#language').inputValue(),'en');
assert.equal(await page.locator('#notebook-grid a[href*="/blob/master/notebooks/"]').count(),5);
assert.equal(await page.locator('#books-catalogue .catalogue-item').count(),26);
assert.equal(await page.locator('#legal-content .catalogue-item').count(),30);
await page.screenshot({path:path.join(output,'desktop_overview.png'),fullPage:false});
await page.locator('#tab-case-1').focus();await page.keyboard.press('ArrowRight');
assert.equal(await page.locator('#tab-case-2').getAttribute('aria-selected'),'true');
await page.locator('#c2-prevalence').fill('10');await page.locator('#c2-prevalence').blur();
assert.match(await page.locator('#results-2 .metric .value').first().innerText(),/66\.7/);
await page.locator('#note-2').fill('Review the denominator');
for (const lang of ['fr','nl','vi','en','fr']) {
 await page.selectOption('#language',lang);
 assert.equal(await page.locator('html').getAttribute('lang'),lang);
 assert.equal(new URL(page.url()).searchParams.get('lang'),lang);
 assert.equal(await page.locator('#tab-case-2').getAttribute('aria-selected'),'true');
 assert.equal(await page.locator('#c2-prevalence').inputValue(),'10');
 assert.equal(await page.locator('#note-2').inputValue(),'Review the denominator');
}
assert.match(await page.locator('#results-2 .metric .value').first().innerText(),/66,7/);
await page.locator('[data-reset="2"]').click();
assert.match(await page.locator('#results-2 .metric .value').first().innerText(),/15,4/);
for(let n=1;n<=5;n++){
 await page.locator(`#tab-case-${n}`).click();
 await page.locator(`#case-${n}`).waitFor({state:'visible'});
 assert.ok(await page.locator(`#results-${n} svg[role=img]`).count()>=1);
 assert.ok(await page.locator(`#results-${n} .metric`).count()>=3);
 for(const kind of ['csv','json']){
  const pending=page.waitForEvent('download');await page.locator(`[data-export="${kind}"][data-case="${n}"]`).click();
  const download=await pending;await download.saveAs(path.join(output,download.suggestedFilename()));
 }
}
await page.locator('#tab-case-3').click();
await page.locator('#c3-reviewers').fill('3');await page.locator('#c3-reviewers').blur();
assert.match(await page.locator('#results-3 .interpretation').innerText(),/satisfait les hypothèses/);
await page.locator('#c3-reviewers').fill('0');await page.locator('#c3-reviewers').blur();
assert.match(await page.locator('#results-3 .interpretation').innerText(),/est fermée/);
await page.locator('[data-reset="3"]').click();
await page.locator('#case-3').scrollIntoViewIfNeeded();
await page.screenshot({path:path.join(output,'desktop_hclm.png'),fullPage:false});
await page.locator('#tab-case-4').click();
await page.locator('#c4-aC').uncheck();
assert.equal(await page.locator('#results-4 .metric .value').first().innerText(),'0,035');
await page.locator('#c4-aA').uncheck();await page.locator('#c4-aB').uncheck();
assert.equal(await page.locator('#results-4 .metric .value').first().innerText(),'Non défini');
await page.locator('#case-4 .controls details summary').click();await page.locator('#c4-absent').check();
const fhirDownload=page.waitForEvent('download');await page.locator('[data-export=fhir]').click();
const fhir=await fhirDownload;await fhir.saveAs(path.join(output,fhir.suggestedFilename()));
const observation=JSON.parse(await fs.readFile(path.join(output,fhir.suggestedFilename()),'utf8'));
assert.ok(observation.valueSampledData && observation.dataAbsentReason);
await page.locator('#tab-case-5').click();await page.locator('#c5-events').fill('3');await page.locator('#c5-events').blur();
assert.equal((await page.locator('#results-5 .metric .value').first().innerText()).replace(/\D/g,''),'217750');
await page.locator('[data-stage="3"]').click();assert.equal(await page.locator('[data-stage="3"]').getAttribute('aria-pressed'),'true');
await page.locator('[data-reset="5"]').click();
await page.locator('#case-5').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(output,'desktop_economics.png'),fullPage:false});
await page.setViewportSize({width:390,height:844});
await page.goto(`${base}/#case-1`,{waitUntil:'networkidle'});
await page.waitForSelector('#case-1:not([hidden])');
await page.screenshot({path:path.join(output,'mobile_case1_full.png'),fullPage:true});
const mobile=[];
for(let n=1;n<=5;n++){
 await page.locator(`#tab-case-${n}`).click();
 const sizes=await page.evaluate(()=>({viewport:innerWidth,scroll:document.documentElement.scrollWidth}));
 assert.ok(sizes.scroll<=sizes.viewport+1,`Overflow case ${n}: ${JSON.stringify(sizes)}`);
 mobile.push({case:n,...sizes});
}
assert.deepEqual(errors,[]);assert.deepEqual(failed,[]);
await fs.writeFile(path.join(output,'browser_report.json'),JSON.stringify({cases:5,downloads:11,keyboard_navigation:true,catalogues:{books:26,law:30},mobile,errors,failed},null,2));
await browser.close();console.log(JSON.stringify({passed:true,cases:5,downloads:11,errors,failed,output}));
