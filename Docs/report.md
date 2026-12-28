# Incident report (synthetic data, November 2026)

| Finding | Evidence | Recommended action |
|---|---|---|
| Brute force on user07, followed by a successful login | 60 failures from 203.0.113.10 on 15 Nov, then 1 success | Treat as compromised: reset password, end sessions, enable MFA |
| Password spraying | 198.51.100.25 failed on 30 accounts on 19 Nov | Block the IP, rate-limit logins, require MFA |
| Unusual night logins on user23 | 8 successful logins from 192.0.2.77 between 00:00 and 05:00 | Confirm with the user; if not them, reset and investigate |

## Limits
The data is generated and the attacks were planted on purpose. The thresholds are
simple rules and would need tuning against real traffic to control false alarms.
