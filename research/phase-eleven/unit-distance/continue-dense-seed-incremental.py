"""Add independent dense attachments only when they obstruct a verified five-colouring."""

import argparse
import gzip
import json
from pathlib import Path
from runpy import run_path
from time import monotonic
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
dense = run_path(str(HERE/"search-dense-seed-attachments.py"))
OLD = dense["ROOT_ORDER"]


def missing_colours(word, neighbours):
    return set(range(5))-{word[i] for i in neighbours}


def select_initial(blocked, used_models, width):
    seen = 0
    selected = []
    while len(selected)<width and seen!=used_models:
        i = max(range(len(blocked)),key=lambda x: ((blocked[x]&~seen).bit_count(),blocked[x].bit_count(),-x))
        if not blocked[i]&~seen:
            break
        selected.append(i)
        seen |= blocked[i]
    return selected


def added_clauses(vertex, neighbours):
    literal = dense["literal"]
    choices = [literal(vertex,c,5) for c in range(5)]
    yield choices
    for i in range(5):
        for j in range(i+1,5):
            yield [-choices[i],-choices[j]]
    for i in neighbours:
        yield from ([-literal(i,c,5),-choices[c]] for c in range(5))


def write_json(path, value):
    path.write_text(json.dumps(value,sort_keys=True)+"\n")


class Search:
    def __init__(self,full,args):
        self.full = full
        self.args = args
        self.old_edges = [pair for pair in full.edges if pair[1]<OLD]
        self.base = dense["normalize"](list(map(int,full.bank[0])),full.anchor,5)
        self.contacts = full.old_neighbours
        self.active = []
        self.records = []
        self.known = []
        self.masks = [full.geo.full ^ full.geo.palette(x).nonempty for x in full.sites]

    def blockers(self, word):
        return [i for i,near in enumerate(self.contacts) if not missing_colours(word,near)]

    def append(self, solver, selected):
        assert not set(selected) & set(self.active)
        for i in selected:
            vertex = OLD+len(self.active)
            solver.append_formula(added_clauses(vertex,self.contacts[i]))
            self.active.append(i)

    def certify_sat(self, positive):
        literal = dense["literal"]
        word = [next(c for c in range(5) if literal(i,c,5) in positive) for i in range(OLD)]
        self.full.geo.seed.check_colours("".join(map(str,word)),OLD,self.old_edges)
        missing = self.blockers(word)
        assert not set(self.active).intersection(missing)
        return word,missing

    def subset_geometry(self):
        points = [*self.full.geo.points,*(self.full.geo.unpack(self.full.sites[i]) for i in self.active)]
        edges = [(i,OLD+j) for j,v in enumerate(self.active) for i in self.contacts[v]]
        retained = sorted(set(self.old_edges).union(edges))
        assert {p for p in self.full.geo.seed.edge_set(points,3,3) if p[0]<OLD}==set(retained)
        def check(word,k):
            self.full.geo.seed.check_colours(word,len(points),retained,colours=k)
        return SimpleNamespace(points=points,edges=retained,anchor=self.full.anchor,check=check)

    def prove(self, output, warm):
        subgraph = self.subset_geometry()
        path = self.args.work/"active-subgraph"
        path.mkdir(exist_ok=True)
        output["active_vertices"] = len(subgraph.points)
        output["active_edges"] = len(subgraph.edges)
        write_json(path/"geometry.json",{"scale":343,"points":subgraph.points,"edges":subgraph.edges,
                                         "normalization_triangle":subgraph.anchor})
        self.args.five_seconds = self.args.proof_seconds
        colors = dense["greedy_new"]([[] for _ in self.active],[self.contacts[i] for i in self.active],warm,5)
        status,_ = dense["solve"](subgraph,path,5,self.args,colors)
        assert status!="SAT_VERIFIED"
        if status=="UNSAT_DRAT_VERIFIED":
            output["complete_five"] = "UNSAT_BY_SUBGRAPH"
        return status

    def run(self, solver_type):
        args = self.args
        old = dense["clauses"](OLD,self.old_edges,self.full.anchor,5)
        selected = select_initial(self.masks,self.full.geo.full,args.batch)
        assert selected
        word = self.base
        best = word
        least = len(self.blockers(word))
        end = monotonic()+args.seconds
        status = "TIME_OR_STEP_LIMIT"
        with solver_type(name=args.solver,bootstrap_with=old) as solver:
            for step in range(1,args.steps+1):
                if monotonic()>=end:
                    break
                self.append(solver,selected)
                phase = dense["greedy_new"]([[] for _ in self.active],
                                           [self.contacts[i] for i in self.active],word,5)
                solver.set_phases([dense["literal"](i,c,5) for i,c in enumerate(phase)])
                stop = min(end,monotonic()+args.step_seconds)
                answer = None
                while answer is None and monotonic()<stop:
                    solver.conf_budget(args.chunk)
                    answer = solver.solve_limited()
                record = {"step":step,"active":len(self.active),"solver_answer":answer,"stats":solver.accum_stats()}
                if answer is not True:
                    status = "ACTIVE_UNSAT_NEEDS_REPLAY" if answer is False else "ACTIVE_UNKNOWN"
                    self.records.append(record)
                    print(json.dumps(record,sort_keys=True),flush=True)
                    break
                word, missing = self.certify_sat({v for v in solver.get_model() if v>0})
                self.known.append("".join(map(str,word)))
                if len(missing)<least:
                    least = len(missing)
                    best = word
                record["all_site_blockers"] = len(missing)
                self.records.append(record)
                print(json.dumps(record,sort_keys=True),flush=True)
                if not missing:
                    status = "RELAXATION_SAT_VERIFIED"
                    break
                selected = sorted(missing,key=lambda i: (-self.masks[i].bit_count(),i))[:args.batch]
        self.args.work.mkdir(parents=True,exist_ok=True)
        (args.work/"best-bottom-five.txt").write_text("".join(map(str,best))+"\n")
        (args.work/"new-bottom-five.json.gz").write_bytes(gzip.compress(json.dumps(self.known).encode(),mtime=0))
        write_json(args.work/"active-sites.json",{"positions":self.active,"scale":343})
        result = {"status":status,"active_sites":len(self.active),"best_full_pool_blockers":least,
                  "iterations":self.records,"normalization_triangle":self.full.anchor}
        if status=="RELAXATION_SAT_VERIFIED":
            colours = word+[min(missing_colours(word,near)) for near in self.contacts]
            retained = [pair for pair in self.full.edges if pair[0]<OLD]
            witness = "".join(map(str,colours))
            self.full.geo.seed.check_colours(witness,len(self.full.points),retained)
            (args.work/"relaxed-five.txt").write_text(witness+"\n")
        elif status=="ACTIVE_UNSAT_NEEDS_REPLAY":
            result["proof_replay"] = self.prove(result,word)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--geometry",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--seconds",type=float,default=80)
    parser.add_argument("--step-seconds",type=float,default=18)
    parser.add_argument("--proof-seconds",type=float,default=24)
    parser.add_argument("--check-seconds",type=float,default=25)
    parser.add_argument("--chunk",type=int,default=7000)
    parser.add_argument("--steps",type=int,default=80)
    parser.add_argument("--batch",type=int,default=8)
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    parser.add_argument("--drat-trim",type=Path)
    args = parser.parse_args()
    assert min(args.seconds,args.step_seconds,args.proof_seconds,args.check_seconds,args.chunk,args.steps,args.batch)>0
    from pysat.solvers import Solver
    full = dense["DenseExtension"](args.source,args.inputs,5,0)
    assert full.geometry_bytes()==gzip.decompress((args.geometry/"geometry.json.gz").read_bytes())
    full.check((args.geometry/"witness-6.txt").read_text().strip(),6)
    result = Search(full,args).run(Solver)
    write_json(args.work/"incremental-result.json",result)
    print(json.dumps({k:v for k,v in result.items() if k!="iterations"},sort_keys=True),flush=True)


if __name__=="__main__":
    main()
