// Episode 5. The same test after a review. It checks the price from the agreed rule.
const { test, expect } = require('@playwright/test'); const { openShop } = require('./helpers');
test('TC01 SAVE10 takes 10% off the items, not the delivery', async ({ page }) => {
  await openShop(page, { items: 'regular:2000', delivery: 100 });
  await page.getByLabel('Discount code').fill('SAVE10');
  await page.getByRole('button', { name: 'Apply' }).click();
  await expect(page.getByRole('status')).toHaveText('SAVE10 applied.');
  await expect(page.getByTestId('total')).toHaveText('₹1,900.00');
});
