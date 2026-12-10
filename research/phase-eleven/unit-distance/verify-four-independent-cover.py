"""Cover independent local four-point extensions using a verified bank."""

import argparse
from collections import Counter
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
frontier = run_path(str(HERE / "new-terminal-frontier.py"))
indices = frontier["indices"]


def data(geo):
    sites = sorted(geo.fifth)
    rank = {x:i for i,x in enumerate(sites)}
    blocked = [geo.full ^ geo.palette(x).nonempty for x in sites]
    incompatible = [1<<i for i in range(len(sites))]
    for a,b in geo.edges(geo.fifth):
        u,v = rank[a],rank[b]
        incompatible[u] |= 1<<v
        incompatible[v] |= 1<<u
    covers = frontier["Covers"](blocked,len(geo.bank))
    return sites,blocked,incompatible,covers.columns


def weighted_certificate(columns, iterations):
    # levels[j] marks the sites charged at least j+1 times.
    levels = []
    counts = Counter()
    best = None
    for t in range(1,iterations+1):
        i = min(range(len(columns)),key=lambda j: (
            tuple((columns[j] & level).bit_count() for level in reversed(levels)),
            columns[j].bit_count(), j))
        counts[i] += 1
        row = columns[i]
        previous = tuple(levels)
        levels = [(previous[0] if previous else 0) | row]
        for k in range(len(previous)):
            already = previous[k+1] if k+1<len(previous) else 0
            levels.append(already | (previous[k] & row))
        if not levels[-1]:
            levels.pop()
        upper = sum(min(4,level.bit_count()) for level in levels)
        if best is None or upper*best[0]<best[1]*t:
            best = t,upper
        if upper<t:
            return (t,upper,dict(sorted(counts.items()))),best
    return None,best


def check_weights(blocked,weights):
    use = sum(weights.values())
    loads = [sum(count for index,count in weights.items() if row & (1<<index))
             for row in blocked]
    return use,sum(sorted(loads,reverse=True)[:4])


class CoversOfFour:
    def __init__(self,blocked, columns, incompatible, models, stop_time, max_gaps):
        self.blocked = blocked
        self.columns = columns
        self.incompatible = incompatible
        self.all_sites = (1<<len(blocked))-1
        self.all_models = (1<<models)-1
        self.model_order = sorted(range(models), key=lambda j: columns[j].bit_count())
        self.first = self.model_order[:48]
        self.maximum = max(row.bit_count() for row in blocked)
        self.stop_time = stop_time
        self.max_gaps = max_gaps
        self.count = Counter()
        self.gaps = []
        self.stopped = None

    def interrupted(self):
        if self.stopped:
            return True
        if self.max_gaps and len(self.gaps)>=self.max_gaps:
            self.stopped = "gap_limit"
        elif monotonic()>=self.stop_time:
            self.stopped = "time_limit"
        return self.stopped is not None

    def choose_model(self,required,eligible):
        best = None
        for j in self.first:
            if required & (1<<j):
                here = eligible & self.columns[j]
                size = here.bit_count()
                if not size:
                    return 0
                if best is None or size<best[0]:
                    best = size,here
        if best is not None:
            return best[1]
        j = next(j for j in self.model_order if required & (1<<j))
        return eligible & self.columns[j]

    def last_sites(self,required,eligible):
        for j in self.first:
            if required & (1<<j):
                eligible &= self.columns[j]
                if not eligible:
                    return 0
                required ^= 1<<j
        for j in indices(required):
            eligible &= self.columns[j]
            if not eligible:
                break
        return eligible

    def append(self,chosen):
        assert len(chosen)==4
        assert frontier["union"](self.blocked[i] for i in chosen)==self.all_models
        assert all((self.incompatible[i] & (1<<j))==0 for i in chosen for j in chosen if i!=j)
        self.gaps.append(tuple(sorted(chosen)))

    def search(self,chosen,required,eligible,left):
        if self.interrupted():
            return
        self.count[f"depth_{len(chosen)}"] += 1
        assert required, "a smaller independent extension had no bank witness"
        if not eligible or required.bit_count()>left*self.maximum:
            return
        if left==1:
            for i in indices(self.last_sites(required,eligible)):
                self.append((*chosen,i))
                if self.interrupted():
                    break
            return
        options = self.choose_model(required,eligible)
        previously = 0
        for i in indices(options):
            residual = required & ~self.blocked[i]
            allowed = eligible & ~(self.incompatible[i] | previously)
            self.search((*chosen,i),residual,allowed,left-1)
            if self.interrupted():
                break
            previously |= 1<<i


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--more",type=Path,action="append",default=[])
    parser.add_argument("--seconds",type=float,default=55)
    parser.add_argument("--weight-iterations",type=int,default=120)
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.seconds>0 and args.weight_iterations>0 and args.gap_limit>=0
    geo = frontier["Geometry"](args.source,args.inputs,args.more)
    sites,blocked,incompatible,columns = data(geo)
    certificate,best = weighted_certificate(columns,args.weight_iterations)
    report = {"sites":len(sites),"bank":len(geo.bank),"best_weight_total_and_bound":best,
              "min_blocked_sites_for_one_model":min(mask.bit_count() for mask in columns),
              "max_models_blocked_by_one_site":max(mask.bit_count() for mask in blocked)}
    if certificate:
        uses,upper,weights = certificate
        assert check_weights(blocked,weights)==(uses,upper) and upper<uses
        report.update(status="weight_certificate",model_weights=weights,gaps=[])
    else:
        probe = CoversOfFour(blocked,columns,incompatible,len(geo.bank),
                             monotonic()+args.seconds,args.gap_limit)
        probe.search((),probe.all_models,probe.all_sites,4)
        assert len(probe.gaps)==len(set(probe.gaps))
        gaps = [[{"scaled_cyclotomic_coordinates":geo.unpack(sites[i]),"scale":343,
                  "old_unit_neighbours":geo.contacts[sites[i]]} for i in group]
                for group in probe.gaps]
        report.update(status=probe.stopped or "complete", search=dict(probe.count),gaps=gaps)
    args.output.write_text(json.dumps(report,sort_keys=True)+"\n")
    print(json.dumps({**report,"gaps":len(report["gaps"])},sort_keys=True),flush=True)
    if args.expect_closed:
        assert report["status"] in ("complete","weight_certificate") and not report["gaps"]


if __name__ == "__main__":
    main()
