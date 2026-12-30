// Practice page:   npx playwright test
// Your sandbox:    set BASE_URL to the sandbox address, and STATE to a saved login file (see README.txt)
const { defineConfig } = require('@playwright/test');
module.exports = defineConfig({
  testDir: '.', outputDir: './test-results',
  use: { baseURL: process.env.BASE_URL || 'http://localhost:4315', storageState: process.env.STATE || undefined, trace: 'retain-on-failure' },
  webServer: process.env.BASE_URL ? undefined : { command: 'node practice-page.js', url: 'http://localhost:4315', reuseExistingServer: true },
});
