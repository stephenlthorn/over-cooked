import glob, os, re, shutil, subprocess, sys, tempfile
W = os.path.dirname(os.path.abspath(__file__))
# Usage: python3.11 run_hidden.py <delivery_root> task6 task7 ...
# where <delivery_root>/taskN/<module>.py is the delivery to score.
NAMES={"task6":"billing","task7":"bookings","task8":"records","task9":"throttle","task10":"schedule"}
def module_name(task):
    return NAMES[task]
def run(root, task):
    mod = module_name(task)
    sub = os.path.join(root, task, mod + ".py")
    key = os.path.join(W, task, "key", "test_hidden.py")
    with tempfile.TemporaryDirectory() as d:
        for extra in glob.glob(os.path.join(os.path.dirname(sub), "*.py")):
            if not os.path.basename(extra).startswith("test"):
                shutil.copyfile(extra, os.path.join(d, os.path.basename(extra)))
        shutil.copyfile(key, os.path.join(d, "test_hidden.py"))
        p = subprocess.run([sys.executable, "-m", "unittest", "test_hidden"], cwd=d, capture_output=True, text=True, timeout=300)
    out = p.stderr
    m = re.search(r"Ran (\d+) test", out)
    ran = int(m.group(1)) if m else 0
    f = re.search(r"failures=(\d+)", out); e = re.search(r"errors=(\d+)", out)
    bad = (int(f.group(1)) if f else 0) + (int(e.group(1)) if e else 0)
    if not os.path.exists(sub) or ran <= 1 and bad:
        return mod, ran, None
    return mod, ran, bad
if __name__ == "__main__":
    root = os.path.abspath(sys.argv[1])
    for task in sys.argv[2:]:
        print(task, *run(root, task))
