import {test,expect} from '@playwright/test';
for(const viewport of [{width:1280,height:900},{width:390,height:844}]){
 test('laboratory workflow '+viewport.width,async({page})=>{
 await page.setViewportSize(viewport);
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8000/');
 await page.locator('#bell').click();
 await expect(page.locator('#bars .bar').first()).toContainText('50.00%');
 await expect(page.locator('#coords')).toContainText('0.000, 0.000, 0.000');
 await page.locator('#noise').fill('0.2');
 await expect(page.locator('#bars .bar').first()).toContainText('34.00%');
 await page.locator('#clear').click();
 await page.locator('#noise').fill('0');
 await expect(page.locator('#bars .bar').first()).toContainText('100.00%');
 await page.getByRole('button',{name:'H',exact:true}).click();
 await expect(page.locator('#bars .bar').first()).toContainText('50.00%');
 await page.locator('#undo').click();
 await expect(page.locator('#bars .bar').first()).toContainText('100.00%');
 const download=page.waitForEvent('download');await page.locator('#export').click();
 expect((await download).suggestedFilename()).toBe('qc-experiment.json');
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBeTruthy();
 expect(errors).toEqual([]);
 });
}

test('algorithm presets and gate removal',async({page})=>{await page.goto('http://127.0.0.1:8000/');await page.locator('#preset').selectOption('grover');await expect(page.locator('#bars .bar').nth(3)).toContainText('100.00%');await page.locator('#preset').selectOption('bv');await expect(page.locator('#bars .bar').nth(5)).toContainText('50.00%');await expect(page.locator('#bars .bar').nth(13)).toContainText('50.00%');await page.getByRole('button',{name:'Remove X gate 1',exact:true}).click();await expect(page.locator('#status')).toContainText('9 gates');});

test('QFT preset',async({page})=>{await page.goto('http://127.0.0.1:8000/');await page.locator('#preset').selectOption('qft');await expect(page.locator('#bars .bar')).toHaveCount(8);for(const bar of await page.locator('#bars .bar').all())await expect(bar).toContainText('12.50%');});

test('research dashboard and report download',async({page})=>{await page.goto('http://127.0.0.1:8000/');await expect(page.locator('#research-results article a')).toHaveCount(5);await expect(page.locator('#research-results')).not.toContainText('not available');const download=page.waitForEvent('download');await page.getByRole('button',{name:'Download research summary'}).click();expect((await download).suggestedFilename()).toBe('qc-research-summary.txt');});

test('timeline, rotations and gate reorder',async({page})=>{
 await page.goto('http://127.0.0.1:8000/');
 await page.locator('#bell').click();
 await page.locator('#step').fill('0');
 await expect(page.locator('#bars .bar').first()).toContainText('100.00%');
 await page.locator('#step-next').click();
 await expect(page.locator('#bars .bar').nth(1)).toContainText('50.00%');
 await page.locator('#step-end').click();
 await expect(page.locator('#bars .bar').nth(3)).toContainText('50.00%');
 await page.locator('#edit-gate').selectOption('1');
 await page.locator('#move-left').click();
 await expect(page.locator('#bars .bar').nth(1)).toContainText('50.00%');
 await page.locator('#clear').click();
 await page.locator('#target').selectOption('0');
 await page.locator('#angle').fill('180');
 await page.getByRole('button',{name:'RY',exact:true}).click();
 await expect(page.locator('#bars .bar').nth(1)).toContainText('100.00%');
 await page.locator('#angle').fill('0');
 await page.locator('#apply-edit').click();
 await expect(page.locator('#bars .bar').first()).toContainText('100.00%');
});

test('diagnostics follow Bell timeline',async({page})=>{await page.goto('http://127.0.0.1:8000/');await page.locator('#bell').click();await expect(page.locator('#purity')).toContainText('0.500000');await expect(page.locator('#entropy')).toContainText('1.000000');await page.locator('#step-prev').click();await expect(page.locator('#purity')).toContainText('1.000000');await expect(page.locator('#entropy')).toContainText('0.000000');});
