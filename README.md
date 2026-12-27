# Write your exit before you need it

![5 pages: how to sell a coin](cover.png)

You know when to buy. Do you know when to sell? This prints your exit card in one second.

## Run it

You need Python. Nothing else to install, no account, no key.

```
$ python exit_plan.py --coins 10 --paid 40 --now 59.35

You put in $400.00. Now it is $593.50 (+48%).

MONEY BACK   sell 67% now = 6.74 coins = $400.00. The other 33% rides for free.

THE LADDER
  1. at $60.00 (+50%) sell 3.333 coins = $200.00
  2. at $80.00 (+100%) sell 3.333 coins = $266.67
  3. the last 3.333: sell when it closes 25% under its best close

In your pocket after steps 1 and 2: $466.67. That is $66.67 more than you paid.

THE ALARM    if today is the best close, the alarm is $44.51. New best close? Move it up. Never down.
```

## The test

`python test.py` buys 5 coins on 1 January of every year and compares three exits. Real daily closes.

```
$ python test.py

41 tries           just hold  25% alarm  ladder + alarm
worst year              -94%       -33%            -33%
middle year              22%         4%              4%
best year              9128%       581%            254%
years with a loss         19         18              18
beat holding                         19              20
lost over half             9          0               0
```

The alarm gives away the big dream and takes away the nightmare. Not one of 41 years ended with more than half of the money gone. Just holding did that 9 times.

## The only formula

100 ÷ (100 + gain) = the part you sell to take your own money home. Up 60%? 100 ÷ 160 = 63%.

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
