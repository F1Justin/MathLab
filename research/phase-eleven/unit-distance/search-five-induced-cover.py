"""Cover arbitrary high-contact five-point extensions by actual five-coloured induced graphs."""

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from random import Random
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
partial = run_path(str(HERE/"saturate-dense-active-induced.py"))
active,dense,OLD = partial["active"],partial["dense"],partial["OLD"]
verify = run_path(str(HERE/"verify-five-induced-cover.py"))


def atomic_write(path, content):
    pending = path.with_suffix(path.suffix+".tmp")
    pending.write_bytes(content)
    pending.replace(path)


def write_result(path, record):
    atomic_write(path,(json.dumps(record,sort_keys=True)+"\n").encode())


def column_clause(column):
    literals = []
    while column:
        first = column&-column
        literals.append(first.bit_length())
        column ^= first
    return literals


class Coverage:
    def __init__(self,full):
        self.full = full
        self.world = (1<<len(full.sites))-1
        self.columns = {}
        self.witnesses = []
        self.support = [0]*len(full.sites)
        self.require_new_edge = {i for i,row in enumerate(full.old_neighbours) if len(row)==4}
        self.near = tuple(map(set,full.new_neighbours))

    def extend(self,sites,word,seed):
        sat_sites,sat_word,_ = partial["saturation"](self.full,sites,word,seed)
        colours = dict(enumerate(sat_word[:OLD]))
        colours.update(zip((OLD+x for x in sat_sites),sat_word[OLD:]))
        assert all(colours[a]!=colours[b] for a,b in self.full.edges if a in colours and b in colours)
        assert set(sites)<=set(sat_sites)
        covered = sum(1<<i for i in sat_sites)
        column = self.world^covered
        if column not in self.columns:
            self.columns[column] = len(self.witnesses)
            bit = 1<<len(self.witnesses)
            for i in sat_sites:
                self.support[i] |= bit
            self.witnesses.append({"sites":sat_sites,"colours":"".join(map(str,sat_word))})
        return column

    def save(self,work):
        raw = json.dumps(self.witnesses,separators=(",", ":")).encode()
        atomic_write(work/"true-coloured-coverings.json.gz",gzip.compress(raw,mtime=0))


def greedy_candidate(coverage,starts,attempts_before):
    possible = (i for i in range(len(coverage.full.sites)) if i not in coverage.require_new_edge or coverage.near[i])
    ranked = sorted(possible,key=lambda i:(coverage.support[i].bit_count(),i))
    if len(ranked)<5:
        return None
    for first in ranked[:starts]:
        selected = {first}
        shared = coverage.support[first]
        while len(selected)<5:
            need = {j for j in selected&coverage.require_new_edge if not coverage.near[j]&selected}
            choice = min((i for i in ranked if i not in selected),
                         key=lambda i:(-len(coverage.near[i]&need),(coverage.support[i]&shared).bit_count(),
                                       -len(coverage.near[i]&selected),i))
            selected.add(choice)
            shared &= coverage.support[choice]
        group = tuple(sorted(selected))
        if not shared and all(coverage.near[i]&selected for i in selected&coverage.require_new_edge) and group not in attempts_before:
            return list(group)
    return None


def choose_next(Solver, args, structure, coverage, attempts_before):
    easy = greedy_candidate(coverage,args.greedy_starts,attempts_before)
    if easy is not None:
        return "GREEDY_CANDIDATE",easy,[]
    allowed = coverage.columns
    initial = sorted(allowed,key=lambda mask:(mask.bit_count(),mask))[:args.initial_clauses]
    clauses = set(initial)
    ending = monotonic()+args.select_seconds
    with Solver(name=args.solver,bootstrap_with=structure+[column_clause(x) for x in initial]) as solver:
        for _ in range(args.selection_rounds):
            if monotonic()>=ending:
                break
            solver.conf_budget(args.chunk)
            status = solver.solve_limited()
            if status is None:
                continue
            if status is False:
                return "SELECTOR_UNSAT_NEEDS_DRAT",None,sorted(clauses)
            n = len(coverage.full.sites)
            sites = sorted(i-1 for i in solver.get_model() if 0<i<=n)
            assert len(sites)==5
            chosen_set = set(sites)
            assert all(coverage.near[i]&chosen_set for i in chosen_set&coverage.require_new_edge)
            picked = sum(1<<i for i in sites)
            assert all(col&picked for col in clauses)
            lacking = sorted((col for col in allowed if not col&picked),key=lambda mask:(mask.bit_count(),mask))
            if not lacking:
                if tuple(sites) in attempts_before:
                    raise AssertionError("A verified saturation should exclude its original candidate from the selector")
                return "GEOMETRIC_CANDIDATE",sites,[]
            for col in lacking[:args.columns_per_round]:
                assert col not in clauses
                clauses.add(col)
                solver.add_clause(column_clause(col))
    return "SELECTOR_UNKNOWN",None,[]


def prove_selector(Solver,args,structure,cover,selected_columns):
    base = run_path(str(HERE/"grow-independent-cegis.py"))
    write_result(args.work/"selector-input.json",{"coverage_rows":[cover.columns[x] for x in selected_columns]})
    rows = structure+[column_clause(x) for x in selected_columns]
    return base["prove"](args.work/"selector.cnf",rows,args,Solver)


def candidate_five(args,full,sites,attempt):
    _,points,edges,contacts = active["reconstruct"](full,sites)
    problem = active["problem"](full,points,edges)
    phase = active["starting_five"](problem,contacts,full.bank[:12])
    work = args.work/f"candidate-{attempt:03d}"
    work.mkdir(exist_ok=True)
    graph = {"scale":343,"sites":sites,"points":points,"edges":edges}
    (work/"geometry.json.gz").write_bytes(gzip.compress(json.dumps(graph,sort_keys=True).encode(),mtime=0))
    status, word = dense["solve"](problem,work,5,args,phase)
    result = {"ordinary_five":status}
    if word:
        (work/"witness-5.txt").write_text(word+"\n")
    if status=="UNSAT_DRAT_VERIFIED":
        assert len(sites)==5
        near = [[] for _ in sites]
        for a,b in edges:
            if a>=OLD:
                near[a-OLD].append(b-OLD)
                near[b-OLD].append(a-OLD)
        six_phase = dense["greedy_new"](near,contacts,list(map(int,full.bank[0])),6)
        six_phase = dense["normalize"](six_phase,full.anchor,6)
        upper,six = dense["solve"](problem,work,6,args,six_phase)
        if six:
            (work/"witness-6.txt").write_text(six+"\n")
        result["ordinary_six"] = upper
    write_result(work/"result.json",result)
    return result,word


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--minimum-old",type=int,choices=(4,5),default=4)
    parser.add_argument("--starts",type=int,default=40)
    parser.add_argument("--greedy-starts",type=int,default=12)
    parser.add_argument("--initial-clauses",type=int,default=8)
    parser.add_argument("--columns-per-round",type=int,default=6)
    parser.add_argument("--selection-rounds",type=int,default=600)
    parser.add_argument("--attempts",type=int,default=24)
    parser.add_argument("--seconds",type=float,default=85)
    parser.add_argument("--select-seconds",type=float,default=16)
    parser.add_argument("--five-seconds",type=float,default=9)
    parser.add_argument("--six-seconds",type=float,default=15)
    parser.add_argument("--proof-seconds",type=float,default=24)
    parser.add_argument("--check-seconds",type=float,default=24)
    parser.add_argument("--chunk",type=int,default=7000)
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    parser.add_argument("--drat-trim",type=Path)
    args = parser.parse_args()
    assert min(args.starts,args.initial_clauses,args.columns_per_round,args.selection_rounds,args.attempts,args.seconds,
               args.select_seconds,args.five_seconds,args.six_seconds,args.proof_seconds,args.check_seconds,args.chunk)>0
    assert args.greedy_starts>=0
    from pysat.solvers import Solver
    args.work.mkdir(parents=True,exist_ok=True)
    assert not any(args.work.iterdir()), "Use a fresh work directory for archived CNFs and witnesses"
    full = dense["DenseExtension"](args.source,args.inputs,args.minimum_old,0)
    cover = Coverage(full)
    write_result(args.work/"geometry-manifest.json",{
        "minimum_old":args.minimum_old,"old_sites":OLD,"site_count":len(full.sites),"edges":len(full.edges),
        "normalization_triangle":full.anchor,"geometry_sha256":verify["geometry_digest"](full.points,full.edges)})
    ids = list(range(len(full.bank)))
    Random(226).shuffle(ids)
    initial = ids[:min(args.starts,len(ids))]
    for n,i in enumerate(initial):
        cover.extend([],list(map(int,full.bank[i])),n)
        if not n%8:
            cover.save(args.work)
    cover.save(args.work)
    print(json.dumps({"coverings":len(cover.witnesses),"total_sites":len(full.sites),
                      "largest_induced":OLD+max(len(w["sites"]) for w in cover.witnesses)}),flush=True)
    structure = verify["selector_structure"](full.old_neighbours,cover.near)
    attempts_before = set()
    state = "TIME_OR_ATTEMPT_LIMIT"
    stage = "search_budget"
    counts = Counter()
    deadline = monotonic()+args.seconds
    for a in range(1,args.attempts+1):
        if 0 in cover.columns:
            state = "WHOLE_POOL_SAT_VERIFIED"
            stage = "coverage"
            break
        if monotonic()>=deadline:
            break
        status,sites,sele = choose_next(Solver,args,structure,cover,attempts_before)
        if sites is None:
            stage = "selector"
            state = "SELECTOR_"+prove_selector(Solver,args,structure,cover,sele) if sele else status
            break
        attempts_before.add(tuple(sites))
        print(json.dumps({"geometric_attempt":a,"selector":status,"sites":sites}),flush=True)
        verdict,word = candidate_five(args,full,sites,a)
        status = verdict["ordinary_five"]
        counts[status]+=1
        if not word:
            stage = "candidate"
            state = "CANDIDATE_CHROMATIC_SIX_VERIFIED" if verdict.get("ordinary_six")=="SAT_VERIFIED" else "CANDIDATE_FIVE_"+status
            break
        omitted = cover.extend(sites,list(map(int,word)),args.starts+a)
        assert not (omitted & sum(1<<i for i in sites))
        cover.save(args.work)
        print(json.dumps({"geometric_attempt":a,"five":status,"new_columns":len(cover.columns)}),flush=True)
        if not omitted:
            state = "WHOLE_POOL_SAT_VERIFIED"
            stage = "coverage"
            break
    summary = {"status":state,"terminal_stage":stage,"site_count":len(full.sites),
               "coverings":len(cover.witnesses),"actual_tests":dict(counts)}
    write_result(args.work/"selection-result.json",summary)
    print(json.dumps(summary,sort_keys=True),flush=True)


if __name__=="__main__":
    main()
