"""Buy each coin on 1 January of every year. Compare three exits on 31 December. Real daily closes, no fees."""
import csv, glob, os
from statistics import median

def year(rows, stop=.25):
    paid, best = rows[0], rows[0]
    hold = rows[-1] / paid - 1
    alarm = next((p / paid - 1 for i, p in enumerate(rows) if p < max(rows[:i + 1]) * (1 - stop)), hold)
    left, money, on = 3, 0.0, 1                    # three equal parts
    for p in rows:
        if on == 1 and p >= paid * 1.5: money += p / paid; left -= 1; on = 2
        if on == 2 and p >= paid * 2:   money += p / paid; left -= 1; on = 3
        best = max(best, p)
        if p < best * (1 - stop): money += left * p / paid; left = 0; break
    ladder = (money + left * rows[-1] / paid) / 3 - 1
    return hold, alarm, ladder

out = []
for f in sorted(glob.glob(os.path.join("prices", "*.csv"))):
    P = [(r["date"], float(r["close"])) for r in csv.DictReader(open(f, encoding="utf-8"))]
    for y in range(2018, 2027):
        rows = [c for d, c in P if d[:4] == str(y)]
        if len(rows) > 300 and any(d == f"{y}-01-01" for d, _ in P):
            out.append((os.path.basename(f)[:-4].upper(), y, *year(rows)))

if __name__ == "__main__":
    print(f"{'coin':<6}{'year':<6}{'just hold':>10}{'25% alarm':>11}{'ladder + alarm':>16}")
    for c, y, h, a, l in out: print(f"{c:<6}{y:<6}{h:>10.0%}{a:>11.0%}{l:>16.0%}")
    n = len(out)
    print(f"\n{n} tries{'':<10}{'just hold':>10}{'25% alarm':>11}{'ladder + alarm':>16}")
    for name, f in (("worst year", min), ("middle year", median), ("best year", max)):
        print(f"{name:<18}" + "".join(f"{f(o[k] for o in out):>{w}.0%}" for k, w in ((2, 10), (3, 11), (4, 16))))
    print(f"{'years with a loss':<18}" + "".join(f"{sum(o[k] < 0 for o in out):>{w}}" for k, w in ((2, 10), (3, 11), (4, 16))))
    print(f"{'beat holding':<18}{'':>10}" + "".join(f"{sum(o[k] > o[2] for o in out):>{w}}" for k, w in ((3, 11), (4, 16))))
    print(f"{'lost over half':<18}" + "".join(f"{sum(o[k] < -.5 for o in out):>{w}}" for k, w in ((2, 10), (3, 11), (4, 16))))
