const { defineConfig } = require('@playwright/test');
module.exports = defineConfig({ testDir: './tests', timeout: 60000, expect: { timeout: 5000 }, reporter: 'list', use: { locale: 'en-IN', actionTimeout: 10000 } });
