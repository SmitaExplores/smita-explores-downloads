const path = require('path'), { pathToFileURL } = require('url');
// Opens the practice shop with its own basket. BUILD chooses which version of the shop to test.
exports.openShop = async (page, { items = 'regular:2000', delivery = 100, user = 'ravi', slow = false, now = '2027-01-15T12:00:00+05:30', build = process.env.BUILD ?? '3' } = {}) => {
  await page.clock.setFixedTime(new Date(now));
  const url = pathToFileURL(path.join(__dirname, '../shop/index.html')); url.search = new URLSearchParams({ items, delivery, user, build, ...(slow ? { slow: 1 } : {}) }); await page.goto(url.href);
};
exports.applyCode = async (page, code = 'SAVE10') => { await page.getByLabel('Discount code').fill(code); await page.getByRole('button', { name: 'Apply', exact: true }).click(); };
