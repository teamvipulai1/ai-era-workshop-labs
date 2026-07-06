# The human review that actually happened (senior engineer, 12 min)

1. **Wrong layer for prefs.** Digest sending shouldn't call the prefs service
   directly - we already fetch prefs in the scheduler; pass them in. This
   creates a second source of truth and an extra network hop per user. (intent)
2. **Product miss:** spec said users with frequency=weekly should still get
   the Friday digest - `!= "never"` isn't the rule. Re-read the ticket. (intent)
3. `send_bulk` will hammer the prefs service N times - see point 1. (design)
4. Retry swallows the exception silently - at minimum log attempt failures.
5. No tests in the diff.

Note what the human did NOT list: missing timeout handling on non-HTTP errors,
`prefs` KeyError paths, http:// vs https://. Mechanical gaps a first-pass AI
review reliably catches - which is exactly why you layer the two.
