# Practice shop

A small checkout page with a discount code, and its Playwright tests. Used in episodes 5 to 8 of AI in Your Testing Job.

You need Node.js. In this folder, run:

    npm install
    npx playwright install chromium
    npx playwright test

BUILD chooses the version of the shop. In PowerShell:

    $env:BUILD = "0"; npx playwright test ep5        # episode 5: the AI's draft passes, the reviewed test fails
    $env:BUILD = "1"; $env:PROBLEMS = "1"; npx playwright test coupon --retries=1    # episode 6: the seven problem tests
    Remove-Item Env:PROBLEMS; npx playwright test coupon                              # our own mistakes fixed: 4 fail
    $env:BUILD = "2"; npx playwright test coupon      # episode 8: one test fails
    $env:BUILD = "3"; npx playwright test             # no planted bugs: all pass

- Build 0 takes the discount off the delivery too.
- Build 1 has three planted bugs: sale items are discounted, the code works twice, and exactly 1,000 is refused.
- Build 2 has one left: exactly 1,000 is refused.
- PROBLEMS=1 brings back three mistakes in our own tests: wrong data (TC02), a fixed wait (TC18) and an old button name (TC24).

You can also open shop/index.html in a browser and try it by hand. Everything here is made up for teaching.
