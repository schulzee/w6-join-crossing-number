"""Run every check that paper/note.md cites and write one log per check plus run_all.log.
Usage (from the repository root):  nice -n 15 python3 -I programs/run_all.py
Exit code 0 iff every check prints 'ALL OK: True' and exits with code 0."""
import os, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
logs = os.path.join(here, "logs")
os.makedirs(logs, exist_ok=True)
CHECKS = [
    ("check_lemmas", ["check_lemmas.py"]),
    ("q_slots_6", ["q_slots.py", "6"]),
    ("check_upper_24", ["check_upper.py", "24"]),
    ("upper_family_24", ["upper_family.py", "24"]),
    ("upper_breakdown_2_10", ["upper_breakdown.py"] + [str(k) for k in range(2, 11)]),
    ("check_round2_80", ["check_round2.py", "80"]),
    ("check_round2_160", ["check_round2.py", "160"]),
    ("stress_test", ["stress_test.py"]),
]
summary = []; allok = True
for name, args in CHECKS:
    t0 = time.time()
    r = subprocess.run([sys.executable, "-I", os.path.join(here, args[0])] + args[1:],
                       capture_output=True, text=True, timeout=1200, cwd=here)
    dt = time.time() - t0
    with open(os.path.join(logs, name + ".log"), "w") as f:
        f.write(r.stdout); f.write(r.stderr)
    good = r.returncode == 0 and "ALL OK: True" in r.stdout
    allok = allok and good
    line = f"{name:24s} exit={r.returncode} ALL OK={good} ({dt:.1f} s)"
    print(line, flush=True); summary.append(line)
summary.append(f"Python {sys.version.split()[0]}")
summary.append(f"AGGREGATE ALL OK: {allok}")
with open(os.path.join(logs, "run_all.log"), "w") as f:
    f.write("\n".join(summary) + "\n")
print(summary[-1])
sys.exit(0 if allok else 1)
