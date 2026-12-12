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
