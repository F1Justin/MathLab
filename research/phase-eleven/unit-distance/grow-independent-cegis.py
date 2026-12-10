"""Find independent attachment sets that block the seed's five-colourings."""

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from runpy import run_path
from shutil import copyfileobj
import subprocess
from time import monotonic


HERE = Path(__file__).resolve().parent
frontier = run_path(str(HERE/"new-terminal-frontier.py"))
Geometry, indices = frontier["Geometry"], frontier["indices"]
COLORS = range(5)
OLD = 1693


def lit(v,c):
    return 5*v+c+1


def vertex_clauses(v):
    yield [lit(v,c) for c in COLORS]
    for a in COLORS:
        for b in range(a+1,5):
            yield [-lit(v,a),-lit(v,b)]


def edge_clauses(a,b):
    return [[-lit(a,c),-lit(b,c)] for c in COLORS]


def relation_clauses(terminals, want):
    if terminals is None:
        return []
    a,b = terminals
    if want == "different":
        return edge_clauses(a,b)
    return [[-lit(a,c),lit(b,c)] for c in COLORS] + [[-lit(b,c),lit(a,c)] for c in COLORS]


def valid_target(row, terminals, want):
    if terminals is None:
        return True
    u,v = terminals
    return (row[u] == row[v]) == (want == "equal")


def triangle_of(edges):
    near = [set() for _ in range(OLD)]
    for i,j in edges:
        near[i].add(j)
        near[j].add(i)
    return min((i,j,k) for i in range(OLD) for j in near[i] if i < j
               for k in near[i] & near[j] if j < k)


def normalize(row, triangle):
    name = {row[i]: c for c,i in enumerate(triangle)}
    for c in COLORS:
        if c not in name:
            name[c] = len(name)
    return tuple(name[c] for c in row)


def decide(solver, assumptions, deadline, chunk):
    answer = None
    while answer is None and monotonic() < deadline:
        solver.conf_budget(chunk)
        answer = solver.solve_limited(assumptions=assumptions)
    return answer


def decode(model, count):
    positive = {v for v in model if v > 0}
    return tuple(next(c for c in COLORS if lit(i,c) in positive) for i in range(count))


def blocked_sites(row, contacts):
    hit = []
    for k,neighbours in enumerate(contacts):
        options = 0
        for i in neighbours:
            options |= 1 << row[i]
        if options == 31:
            hit.append(k+1)
    return tuple(hit)


def local_phases(row, selected, contacts):
    phases = [lit(i,c) for i,c in enumerate(row)]
    total = 0
    for j in selected:
        neighbour_colours = [row[i] for i in contacts[j-1]]
        cost, c = min((neighbour_colours.count(c),c) for c in COLORS)
        phases.append(lit(OLD+j-1,c))
        total += cost
    return total, phases


def write_static(path, rows):
    biggest = max(abs(k) for row in rows for k in row)
    with path.open("w") as out:
        print(f"p cnf {biggest} {len(rows)}",file=out)
        for row in rows:
            print(*row,0,file=out)


def prove(cnf, rows, args, Solver, phases=()):
    write_static(cnf,rows)
    if args.drat_trim is None:
        return "UNSAT_AWAITING_DRAT"
    proof = cnf.with_suffix(".drat")
    with Solver(name=args.solver,bootstrap_with=rows,with_proof=True) as solver:
        if phases:
            solver.set_phases(phases)
        answer = decide(solver,[],monotonic()+args.proof_seconds,args.chunk)
        assert answer is not True
        if answer is None:
            return "PROOF_TIME_LIMIT"
        import pysolvers
        pysolvers.flushpr(solver.solver.prfp)
        solver.solver.prfile.seek(0)
        with proof.open("wb") as out:
            copyfileobj(solver.solver.prfile,out)
    try:
        result = subprocess.run([str(args.drat_trim.resolve()),str(cnf),str(proof),"-i"],
                                stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                                text=True,timeout=args.check_seconds)
    except subprocess.TimeoutExpired:
        return "CHECK_TIME_LIMIT"
    cnf.with_suffix(".proof-check.log").write_text(result.stdout)
    assert result.returncode == 0 and "s VERIFIED" in result.stdout.splitlines()
    return "UNSAT_DRAT_VERIFIED"


def static_candidate(args, geo, sites, selected, coordinates, triangle, contacts, Solver, relations, known):
    added = [geo.unpack(sites[i-1]) for i in selected]
    placed = [*coordinates,*added]
    full = geo.seed.edge_set(placed,3,3)
    assert all(a < OLD for a,b in full)
    assert all(sites[a-1]-sites[b-1] not in geo.unit
               for a in selected for b in selected)
    clauses = [row for v in range(len(placed)) for row in vertex_clauses(v)]
    clauses.extend(c for i,j in sorted(full) for c in edge_clauses(i,j))
    clauses.extend([lit(i,c)] for c,i in enumerate(triangle))
    six = "".join(map(str,known))+"5"*len(selected)
    assert all(six[i] != six[j] for i,j in full)
    evidence = {"vertices": placed,"unit_edges":sorted(full),"six_colours":six,
                "terminals":args.terminals,"condition":args.target}
    if args.terminals:
        _, phases = local_phases(known,selected,contacts)
        with Solver(name=args.solver,bootstrap_with=clauses) as solver:
            solver.set_phases(phases[:OLD])
            free_status = decide(solver,[],monotonic()+args.ordinary_seconds,args.chunk)
            if free_status is True:
                word = "".join(map(str,decode(solver.get_model(),len(placed))))
                assert all(word[i] != word[j] for i,j in full)
                evidence["ordinary_five_colours"] = word
            elif free_status is False:
                result = prove(args.work/"ordinary-candidate.cnf",clauses,args,Solver)
                evidence["ordinary_status"] = result
            else:
                evidence["ordinary_status"] = "UNKNOWN"
    (args.work/"candidate-geometry.json").write_text(json.dumps(evidence)+"\n")
    return prove(args.work/"condition-candidate.cnf",clauses+relations,args,Solver)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--more",type=Path,action="append",default=[])
    parser.add_argument("--first",type=int,default=4)
    parser.add_argument("--last",type=int,default=8)
    parser.add_argument("--iterations",type=int,default=28)
    parser.add_argument("--seconds",type=float,default=90)
    parser.add_argument("--select-seconds",type=float,default=4)
    parser.add_argument("--candidate-seconds",type=float,default=12)
    parser.add_argument("--ordinary-seconds",type=float,default=15)
    parser.add_argument("--proof-seconds",type=float,default=25)
    parser.add_argument("--check-seconds",type=float,default=20)
    parser.add_argument("--chunk",type=int,default=6000)
    parser.add_argument("--terminals",type=int,nargs=2)
    parser.add_argument("--target",choices=("equal","different"),default="equal")
    parser.add_argument("--drat-trim",type=Path)
    parser.add_argument("--prove-bounds",action="store_true")
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    args = parser.parse_args()
    if not (1 <= args.first <= args.last < 2744):
        parser.error("choose a valid increasing size interval")
    if min(args.iterations,args.seconds,args.select_seconds,args.candidate_seconds,
           args.ordinary_seconds,args.proof_seconds,args.check_seconds,args.chunk) <= 0:
        parser.error("positive solver limits are required")
    if args.terminals is not None and not (0 <= args.terminals[0] < args.terminals[1] < OLD):
        parser.error("the old terminal indices must be distinct and increasing")
    from pysat.card import CardEnc,EncType
    from pysat.solvers import Solver

    geo = Geometry(args.source,args.inputs,args.more)
    old_edges = geo.seed.edge_set(geo.points,3,2)
    triangle = triangle_of(old_edges)
    sites = tuple(sorted(geo.fifth))
    contacts = tuple(geo.contacts[x] for x in sites)
    site_rank = {x:i+1 for i,x in enumerate(sites)}
    s_edges = [(site_rank[a],site_rank[b]) for a,b in geo.edges(geo.fifth)]
    select_edges = [[-a,-b] for a,b in s_edges]
    board = [normalize(tuple(map(int,row)),triangle) for row in geo.bank]
    allowed_board = [row for row in board if valid_target(row,args.terminals,args.target)]
    assert allowed_board
    pairs = {blocked_sites(row,contacts) for row in allowed_board}
    args.work.mkdir(parents=True,exist_ok=True)
    if () in pairs:
        row = next(row for row in allowed_board if not blocked_sites(row,contacts))
        (args.work/"universal-base-five.txt").write_text("".join(map(str,row))+"\n")
        print(f"UNIVERSAL_MODEL_VERIFIED in the {len(allowed_board)} admissible seed models.",flush=True)
        return
    size = len(sites)
    switch = 5*(OLD+size)+1
    graph_formula = [row for v in range(OLD) for row in vertex_clauses(v)]
    graph_formula.extend(c for i,j in sorted(old_edges) for c in edge_clauses(i,j))
    graph_formula.extend([lit(v,c)] for c,v in enumerate(triangle))
    for j,neighbours in enumerate(contacts):
        on = switch+j
        p = OLD+j
        graph_formula.extend([-on,*row] for row in vertex_clauses(p))
        graph_formula.extend([-on,*row] for q in neighbours for row in edge_clauses(p,q))
    target = relation_clauses(args.terminals,args.target)
    graph_formula.extend(target)

    print(f"{len(board)} verified old rows, {len(allowed_board)} match the terminal filter, "
          f"{len(sites)} high-contact sites, {len(s_edges)} site edges, "
          f"{len(pairs)} different blocking sets.",flush=True)
    added = []
    status = "ITERATION_LIMIT"
    limit = monotonic()+args.seconds
    attempt = 0
    ran_out = False
    stats = Counter()

    def log(stream, **kwargs):
        print(json.dumps(kwargs,sort_keys=True),file=stream,flush=True)
        print(json.dumps(kwargs,sort_keys=True),flush=True)

    with Solver(name=args.solver,bootstrap_with=graph_formula) as ask, (args.work/"receipts.jsonl").open("w") as receipt:
        for bound in range(args.first,args.last+1):
            if ran_out or monotonic() >= limit or attempt >= args.iterations:
                break
            cardinal = CardEnc.atmost(lits=list(range(1,size+1)),bound=bound,top_id=size,
                                     encoding=EncType.seqcounter)
            base_selector = select_edges+cardinal.clauses
            with Solver(name=args.solver,bootstrap_with=base_selector+sorted(pairs)) as choose:
                while monotonic() < limit and attempt < args.iterations:
                    decision = decide(choose,[],min(limit,monotonic()+args.select_seconds),args.chunk)
                    if decision is None:
                        status = "SELECTION_UNKNOWN"
                        ran_out = True
                        break
                    if decision is False:
                        status = "COVER_BOUND_UNSAT_UNVERIFIED"
                        if args.prove_bounds and bound == args.last:
                            status = prove(args.work/f"selector-{bound}.cnf",
                                           base_selector+sorted(pairs),args,Solver)
                        log(receipt, bound=bound, kind="selector", status=status, distinct_hitting_rows=len(pairs))
                        break
                    chosen = tuple(sorted(v for v in choose.get_model() if 0 < v <= size))
                    chosen_set = set(chosen)
                    assert len(chosen) <= bound and all(chosen_set.intersection(row) for row in pairs)
                    assert all(a not in chosen_set or b not in chosen_set for a,b in s_edges)
                    attempt += 1
                    # H's true five-colourings are soft phase sources.
                    _, phases = min(local_phases(row,chosen,contacts) for row in allowed_board[-48:])
                    ask.set_phases(phases)
                    answer = decide(ask,[switch+j-1 for j in chosen],
                                    min(limit,monotonic()+args.candidate_seconds),args.chunk)
                    if answer is not True:
                        status = "CANDIDATE_UNKNOWN"
                        (args.work/"last-attachment-choices.json").write_text(json.dumps({
                            "new_points": [geo.unpack(sites[j-1]) for j in chosen],
                            "terminals": args.terminals,"target": args.target,
                        })+"\n")
                        if answer is False:
                            status = static_candidate(args,geo,sites,chosen,geo.points,triangle,
                                                      contacts,Solver,target,allowed_board[0])
                        log(receipt, bound=bound,kind="candidate",attempt=attempt,
                            vertices=len(chosen),status=status)
                        ran_out = True
                        break
                    model = {v for v in ask.get_model() if v > 0}
                    word = decode(model,OLD)
                    geo.seed.check_colours("".join(map(str,word)),OLD,old_edges)
                    assert valid_target(word,args.terminals,args.target)
                    for j in chosen:
                        colour, = (c for c in COLORS if lit(OLD+j-1,c) in model)
                        assert all(colour != word[i] for i in contacts[j-1])
                    new_hit = blocked_sites(word,contacts)
                    assert not chosen_set.intersection(new_hit) and new_hit not in pairs
                    pairs.add(new_hit)
                    choose.add_clause(list(new_hit))
                    allowed_board.append(word)
                    added.append("".join(map(str,word)))
                    stats["sat_verified"] += 1
                    status = "ITERATION_LIMIT"
                    log(receipt,bound=bound,attempt=attempt,vertices=len(chosen),status="SAT_VERIFIED",
                        new_blocking_sites=len(new_hit))
    archive = json.dumps(added).encode()
    (args.work/"projected-colourings.json.gz").write_bytes(gzip.compress(archive,mtime=0))
    print(json.dumps({"attempts":attempt,"statistics":dict(stats),"status":status}),flush=True)


if __name__ == "__main__":
    main()
