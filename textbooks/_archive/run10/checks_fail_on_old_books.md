# New checks run on the books at 570235e (28 Dec 2026): they must fail

```
  P1: B1 8, B2 8, B3 8, B4 8
  P2: B1 2
  P3: B4 3
  P4: B1 53, B2 66, B3 106, B4 122
  P6: B1 15, B2 13, B3 28, B4 20
  P7: B1 15, B2 20, B3 24, B4 26
  P8: B1 21, B2 20, B3 29, B4 15
  P9: B1 17, B2 23, B3 31, B4 23
  P10: B1 120, B2 96, B3 112, B4 84
  P11: B1 1, B2 3, B3 3, B4 2
promotion_check: 1145 failure(s)

with the old recognise lists instead of the schedule (P2 = characters used enough that no book places in time):
P2 {'B1': 56, 'B2': 36, 'B3': 65, 'B4': 86} total 243
[('P4', 'B4U1', 'support character 鳜 is not in support_approved.json')]
```
