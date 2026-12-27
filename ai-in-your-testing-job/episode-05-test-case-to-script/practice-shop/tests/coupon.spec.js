// The 24 test cases from Episode 2, as Playwright tests.
// PROBLEMS=1 brings back three mistakes in our own tests (TC02, TC18, TC24), so you can practise sorting failures (Episode 6).
const { test, expect } = require('@playwright/test'); const { openShop, applyCode } = require('./helpers');
const P = !!process.env.PROBLEMS, OK = 'SAVE10 applied.', MIN = 'This code needs ₹1,000 or more of items that are not on sale.', BAD = "This code isn't valid.";
const simple = [ // id, title, set-up, code, message, total
  ['TC01', 'R1 items 2,000', {}, 'SAVE10', OK, '₹1,900.00'],
  ['TC02', 'R1 free delivery', { delivery: P ? 100 : 0 }, 'SAVE10', OK, '₹1,800.00'],                 // PROBLEMS: wrong test data
  ['TC03', 'R1 discount with paise', { items: 'regular:1005' }, 'SAVE10', OK, '₹1,004.50'],
  ['TC04', 'R1 items 3,000', { items: 'regular:3000' }, 'SAVE10', OK, '₹2,800.00'],
  ['TC10', 'R2 items 999', { items: 'regular:999' }, 'SAVE10', MIN, '₹1,099.00'],
  ['TC11', 'R2 items exactly 1,000', { items: 'regular:1000' }, 'SAVE10', OK, '₹1,000.00'],
  ['TC12', 'R2 items 1,001', { items: 'regular:1001' }, 'SAVE10', OK, '₹1,000.90'],
  ['TC13', 'R2 delivery does not count', { items: 'regular:950' }, 'SAVE10', MIN, '₹1,050.00'],
  ['TC16', 'R3 last minute, India time', { now: '2027-01-31T23:59:00+05:30' }, 'SAVE10', OK, '₹1,900.00'],
  ['TC17', 'R3 one minute later', { now: '2027-02-01T00:00:00+05:30' }, 'SAVE10', 'This code has ended.', '₹2,100.00'],
  ['TC23', 'R8 wrong code', {}, 'SAVE99', BAD, '₹2,100.00'],
  ['TC25', 'R8 part of the code', {}, 'SAVE1', BAD, '₹2,100.00'],
  ['TC26', 'R8 space inside the code', {}, 'SAVE 10', BAD, '₹2,100.00'],
  ['TC27', 'R8 200 letters', {}, 'A'.repeat(200), BAD, '₹2,100.00'],
  ['TC33', 'R5 same customer, second order', { user: 'asha' }, 'SAVE10', "You've already used this code.", '₹2,100.00'],
  ['TC34', 'R5 not signed in', { user: 'guest' }, 'SAVE10', 'Please sign in to use this code.', '₹2,100.00'],
  ['TC35', 'R7 regular and sale items', { items: 'regular:1200,sale:500' }, 'SAVE10', OK, '₹1,680.00'],
  ['TC36', 'R7 sale items only', { items: 'sale:1500' }, 'SAVE10', MIN, '₹1,600.00'],
];
for (const [id, title, setup, code, message, total] of simple) test(`${id} ${title}`, async ({ page }) => {
  await openShop(page, setup); await applyCode(page, code);
  await expect.soft(page.getByRole('status')).toHaveText(message); await expect(page.getByTestId('total')).toHaveText(total);
});
test.describe(() => { test.use({ timezoneId: 'Europe/London' });
  test('TC18 R3 last minute in India, phone on London time', async ({ page }, info) => {
    await openShop(page, { now: '2027-01-31T23:59:00+05:30', slow: P && info.retry === 0 }); await applyCode(page);
    if (P) { await page.waitForTimeout(500); expect(await page.getByTestId('total').textContent()).toBe('₹1,900.00'); }   // PROBLEMS: a fixed wait. The first try is made slow
    else await expect(page.getByTestId('total')).toHaveText('₹1,900.00');
  }); });
test('TC21 R6 a second code is refused', async ({ page }) => { await openShop(page); await applyCode(page); await expect(page.getByTestId('total')).toHaveText('₹1,900.00'); await applyCode(page, 'EXTRA5'); await expect(page.getByRole('status')).toHaveText('Only one code can be used per order.'); await expect(page.getByTestId('total')).toHaveText('₹1,900.00'); });
test('TC22 R6 SAVE10 twice in one order', async ({ page }) => { await openShop(page); await applyCode(page); await expect(page.getByTestId('total')).toHaveText('₹1,900.00'); await applyCode(page); await expect(page.getByRole('status')).toHaveText('Only one code can be used per order.'); await expect(page.getByTestId('total')).toHaveText('₹1,900.00'); });
test('TC24 R8 empty box', async ({ page }) => { await openShop(page); await page.getByRole('button', { name: P ? 'Apply code' : 'Apply', exact: true }).click(); await expect(page.getByRole('status')).toHaveText(BAD); await expect(page.getByTestId('total')).toHaveText('₹2,100.00'); });   // PROBLEMS: an old button name
test('TC31 R4 basket drops below the minimum', async ({ page }) => { await openShop(page, { items: 'regular:850,regular:200' }); await applyCode(page); await expect(page.getByTestId('total')).toHaveText('₹1,045.00'); await page.getByRole('button', { name: 'Remove item 2' }).click(); await expect(page.getByRole('status')).toHaveText('SAVE10 was removed. Your items are now below ₹1,000.'); await expect(page.getByTestId('total')).toHaveText('₹950.00'); });
test('TC32 R4 basket stays above the minimum', async ({ page }) => { await openShop(page, { items: 'regular:1050,regular:200' }); await applyCode(page); await expect(page.getByTestId('total')).toHaveText('₹1,225.00'); await page.getByRole('button', { name: 'Remove item 2' }).click(); await expect(page.getByTestId('total')).toHaveText('₹1,045.00'); });
