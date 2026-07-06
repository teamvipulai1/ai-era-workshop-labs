# Spoiler
`add_business_days` with n=0 returns the start date even when start falls on a
weekend - most definitions say it should roll forward to the next business day
(and the function never validates negative n either: it loops forever... no,
it returns start unchanged, which is its own surprise).

Also debatable-by-design: should n=0 on a Saturday return Saturday? The point
of the lab: AI-generated tests surface UNDEFINED behaviour, and a human decides
what the contract should be. That decision cannot be delegated.
