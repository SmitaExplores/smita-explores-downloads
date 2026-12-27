# Title
What is wrong, and where. 12 words or fewer.

**Set-up:** version, customer, basket, browser

**Steps**
1.
2.
3.

**Expected:** the exact result, and the rule it comes from

**Actual:** the exact result you saw

**Proof:** picture, trace or log. How many times did you try, and how many times did it fail?

**Severity:** high, medium or low, because...

**Priority:** high, medium or low, because...

---

# Example: SAVE10 discount is also taken from sale items

**Set-up:** build 1, customer ravi (code not used before), 1 regular item at ₹1,200 and 1 sale item at ₹500, delivery ₹100, Chromium

**Steps**
1. Open the checkout.
2. Type SAVE10 in the Discount code box.
3. Click Apply.

**Expected:** discount ₹120.00, total ₹1,680.00. Rule R7: sale items are not discounted.

**Actual:** discount ₹170.00, total ₹1,630.00

**Proof:** failed on 2 of 2 tries (TC35). Also fails with sale items only (TC36): expected ₹1,600.00, got ₹1,450.00.

**Severity:** high, because the shop loses ₹50 on an order like this.

**Priority:** high, because the sale is on now.
