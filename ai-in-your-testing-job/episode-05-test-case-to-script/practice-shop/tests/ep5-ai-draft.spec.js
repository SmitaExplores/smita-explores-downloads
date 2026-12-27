// Episode 5. An example of a first draft from AI. It passes, even when the price is wrong.
const { test, expect } = require('@playwright/test'); const { openShop } = require('./helpers');
test('TC01 discount code works', async ({ page }) => {
  await openShop(page);
  await page.locator('#code').fill('SAVE10');
  await page.locator('#apply').click();
  await page.waitForTimeout(1000);
  await expect(page.locator('#message')).toBeVisible();
});
