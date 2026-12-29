# The twelve tests

Written on 29 December 2026 by a separate Claude helper that had seen only the prompt, not the three apps. This is a shorter copy; rules and numbers are the same. All tests: a phone screen of 390 x 844 px, touch, a fresh start each time. A different design, other words, a confirmation question or a clear refusal never counts as a mistake.

| # | Test | From the prompt | Passed when |
|---|---|---|---|
| 1 | Add and remove friends | line 1 | Names show and go. A friend who is in an expense either stays (refused with a message), or is removed and all numbers still add up |
| 2 | Share 100 by three | rules | The three balances add up to exactly 0.00. Anyone may carry the spare paisa |
| 3 | Six friends, seven expenses | lines 2, 3 | Total 5150. Asha -400, Kabir +250, Meera +200, Ravi -450, Tara -100, Joy +500 |
| 4 | Fewest possible payments | line 4 | Exactly 4 payments for the trip of test 3, and everyone ends at 0 |
| 5 | Payments settle everyone | line 4, rules | Three expenses with uneven shares: after the payments every friend is at exactly 0.00 |
| 6 | Edit an expense | line 5 | New amount, payer and sharers; no copy; everything recalculated |
| 7 | Delete an expense | line 5 | The rest is right. After the last one everything is 0 and the friends remain |
| 8 | Reload keeps everything | line 6 | Friends, expenses, balances and payments are the same, and a deleted one stays deleted |
| 9 | Works without internet | rules | Opens and calculates offline, and asks for nothing from the internet |
| 10 | No sideways scrolling | rules (phone) | Empty, full and edit screens fit in 390 px |
| 11 | Buttons big enough | rules (phone) | 24 x 24 px, or enough space around: W3C, WCAG 2.2, target size (minimum) |
| 12 | Wrong input is safe | line 2, rules | Empty, zero, minus and nobody sharing change no number |

**Why 4 is the minimum in test 4:** the six balances fall into two groups that add up to 0 on their own: Asha, Tara, Joy and Kabir, Meera, Ravi. Three people need two payments, so two groups need four. No other split exists. The usual shortcut, "who owes most pays who gets most", mixes the groups and needs five.
