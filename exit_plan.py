"""Write your exit before you need it.

python exit_plan.py --coins 10 --paid 40 --now 59.35
python exit_plan.py --coins 10 --paid 40 --now 59.35 --steps 50 100 --stop 25
"""
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("--coins", type=float, required=True, help="how many coins you own")
ap.add_argument("--paid", type=float, required=True, help="price you paid for one")
ap.add_argument("--now", type=float, required=True, help="price today")
ap.add_argument("--steps", type=float, nargs=2, default=[50, 100], help="sell a third at +50%% and at +100%%")
ap.add_argument("--stop", type=float, default=25, help="sell the rest this many %% under its best close")
A = ap.parse_args()
usd = lambda v: ("-" if v < 0 else "") + "$" + format(abs(v), ",.2f")

cost, gain = A.coins * A.paid, A.now / A.paid - 1
print(f"You put in {usd(cost)}. Now it is {usd(A.coins * A.now)} ({gain:+.0%}).\n")
if gain > 0:
    part = 1 / (1 + gain)
    print(f"MONEY BACK   sell {part:.0%} now = {A.coins * part:.4g} coins = {usd(cost)}. The other {1 - part:.0%} rides for free.\n")
else:
    print("MONEY BACK   not yet: the price is under what you paid.\n")
third, pocket = A.coins / 3, 0
print("THE LADDER")
for i, s in enumerate(A.steps, 1):
    price = A.paid * (1 + s / 100); pocket += third * price
    print(f"  {i}. at {usd(price)} (+{s:.0f}%) sell {third:.4g} coins = {usd(third * price)}{'   <- already there' if A.now >= price else ''}")
print(f"  3. the last {third:.4g}: sell when it closes {A.stop:.0f}% under its best close")
print(f"\nIn your pocket after steps 1 and 2: {usd(pocket)}. That is {usd(pocket - cost)} more than you paid.")
print(f"\nTHE ALARM    if today is the best close, the alarm is {usd(max(A.now, 0) * (1 - A.stop / 100))}. New best close? Move it up. Never down.")
