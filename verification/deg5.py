"""d=5 measurement on M3(C7) with degree-priority scheduling.
First re-verify the d=4 saturation result is unchanged under priority
scheduling (order-independence check), then the d=5 run."""
import time
from gf3ind import IterativeClosure, gen_mycielski_cycle

n, edges = gen_mycielski_cycle(7, 2)
edges = sorted(set(tuple(sorted(e)) for e in edges))

print("control: d=4 under degree-priority scheduling (must still saturate)")
t0 = time.time()
cl = IterativeClosure(n, edges, 4, priority=True)
res, tm = cl.run(max_time=1800)
print(f"  result {res}  dim {cl.dim()}  mults {cl.mults}  [{tm:.1f}s]", flush=True)

print("main: d=5 on M3(C7), degree-priority")
t0 = time.time()
cl5 = IterativeClosure(n, edges, 5, priority=True)
tlast = [time.time()]
res, tm = cl5.run(max_time=5400, max_mults=None)
print(f"  result {res}  dim {cl5.dim()}  mults {cl5.mults}  [{tm:.1f}s]", flush=True)
