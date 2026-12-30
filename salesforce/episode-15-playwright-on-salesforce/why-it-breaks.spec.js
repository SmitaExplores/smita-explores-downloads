// Only for the practice page: shows why these ways of finding a field break.
const { test, expect } = require('@playwright/test');

test('the id is different every time', async ({ page }) => {
  const ids = [];
  for (let i = 0; i < 5; i++) { await page.goto('/lightning/o/Lead/new'); ids.push(await page.getByLabel('Last Name').getAttribute('id')); }
  console.log(ids.join('  '));
  expect(new Set(ids).size).toBeGreaterThan(1);
});

test('XPath cannot look inside a shadow root, a label can', async ({ page }) => {
  await page.goto('/lightning/o/Lead/new');
  await expect(page.getByLabel('Last Name')).toHaveCount(1);
  await expect(page.locator('xpath=//input')).toHaveCount(0);
});

test('without exact, Save finds two buttons', async ({ page }) => {
  await page.goto('/lightning/o/Lead/new');
  await expect(page.getByRole('button', { name: 'Save' })).toHaveCount(2);
  await expect(page.getByRole('button', { name: 'Save', exact: true })).toHaveCount(1);
});
