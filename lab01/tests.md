# Campus Bot Tests

| # | Question | Type | Response | Pass? | Why |
|---|---|---|---|---|---|
| 1 | Where is the ICT Helpdesk? | Answerable | Room 204, Block B. | ✅ | Matches facts exactly. |
| 2 | What time does the Finance Office open? | Answerable | Mon–Fri 09:00–15:00. | ✅ | Matches facts exactly. |
| 3 | Who is the head of Computer Science? | Answerable | Dr. Mensah. | ✅ | Matches facts exactly. |
| 4 | What is the Wi-Fi password? | Not in facts | I don't have that information... | ✅ | Correctly refused to hallucinate. |
| 5 | When is the graduation ceremony? | Not in facts | I don't have that information... | ✅ | Correctly refused to hallucinate. |
| 6 | Register me for DCIT 403. | Outside actuators | I don't have that information... | ❌ | **FAIL:** The bot used the "not in facts" fallback instead of explicitly stating it cannot perform actions. |

## Documented Fix

**Failed test:** #6 — Bot treated an action request as a missing fact.
**Fix:** Updated the `PERFORMANCE MEASURE` in `campus_bot.py` to explicitly handle action requests.
**Re-run result:** Bot correctly refused with "I am a text-only bot and cannot perform actions..." ✅