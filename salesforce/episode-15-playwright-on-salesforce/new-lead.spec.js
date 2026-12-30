const { test, expect } = require('@playwright/test');

test('a sales rep can create a lead', async ({ page }) => {
  const name = 'Test-' + Date.now();
  await page.goto('/lightning/o/Lead/new');
  await page.getByLabel('Last Name').fill(name);
  await page.getByLabel('Company').fill('Test Company');
  await page.getByRole('button', { name: 'Save', exact: true }).click();
  await expect(page.getByText(`"${name}" was created`)).toBeVisible();
});

test('a lead without a company is stopped', async ({ page }) => {
  await page.goto('/lightning/o/Lead/new');
  await page.getByLabel('Last Name').fill('Test-No-Company');
  await page.getByRole('button', { name: 'Save', exact: true }).click();
  await expect(page.getByText('Complete this field')).toBeVisible();
  await expect(page.getByText('was created')).toHaveCount(0);
});
