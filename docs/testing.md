# Preview and manual verification

These are test instructions, not a report of completed browser tests.

1. Start the local server following README.md and open /preview.html.
2. Confirm navigation links scroll to the correct sections, Earth canvas is visible, the layout works at desktop and mobile sizes, and reduced-motion settings stop animations.
3. With Tomato and 500 kg, confirm Kolar = ₹11,500, Chikkaballapur = ₹12,600 and Bengaluru = ₹11,800 (transport ₹500, ₹900 and ₹1,200 respectively). Best is Chikkaballapur, ₹1,100 above Kolar.
4. Enter "Trader offers 20 rupees per kg" after selecting tomato. Trader proceeds = ₹10,000 at 500 kg; compare with the current best.
5. Change the quantity to 1000 kg, then adjust costs; confirm that results recalculate and invalid quantities show a warning.
6. Try the supported Hindi, Kannada, Marathi and English queries with the matching language selected. Test microphone permission granted and denied, and spoken responses. Speech availability varies with device and browser.
7. Ask "Should I wait until tomorrow?" and confirm that the response describes historical sample trends without guaranteeing future prices.
8. Check sample-data notices on the hero, assistant and data section. Do not present sample rates as real rates during the demo.

Before submission: verify the exact organizer rules, replace sample data with a verified dated dataset if feasible, confirm the demo video matches tested behavior, and approve the UI before any public deployment.
