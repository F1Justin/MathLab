"""Try to extend a frozen partial strip colouring, then relax its fixed labels."""

from collections import deque
import argparse
import importlib.util
from pathlib import Path
from time import monotonic

from pysat.solvers import Solver


def load_search(source):
    spec = importlib.util.spec_from_file_location('strip_search', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def neighbourhood_distances(adjacency, holes):
    distance = {i: 0 for i in holes}
    queue = deque(holes)
    while queue:
        i = queue.popleft()
        for j in adjacency[i]:
            if j not in distance:
                distance[j] = distance[i] + 1
                queue.append(j)
    return distance


def clauses_for(edges, order, triangle, literal):
    clauses = []
    for i in range(order):
        choices = [literal(i, color) for color in range(5)]
        clauses.append(choices)
        for a, left in enumerate(choices):
            for right in choices[a+1:]:
                clauses.append([-left, -right])
    for i, j in sorted(edges):
        for color in range(5):
            clauses.append([-literal(i, color), -literal(j, color)])
    clauses.extend([literal(i, color)] for color, i in enumerate(triangle))
    for i in range(order):
        prefix = 5 * order + i + 1
        if i:
            previous = prefix - 1
            clauses.extend([[-literal(i, 4), previous], [-previous, prefix],
                            [-literal(i, 3), prefix], [-prefix, previous, literal(i, 3)]])
        else:
            clauses.extend([[-literal(i, 4)], [-literal(i, 3), prefix], [-prefix, literal(i, 3)]])
    return clauses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sources', type=Path)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('result', type=Path)
    parser.add_argument('--seconds', type=float, default=240)
    args = parser.parse_args()
    source = args.sources.resolve()
    search = load_search(source / 'continue-strip-list-search.py')
    problem = search.StripProblem(args.inputs)
    partial = (source / 'strip-partial-five.txt').read_text().strip()
    total = 3 * problem.order
    assert len(partial) == total and partial.count('?') == 60
    fixed_triangle = [3 * i + 1 for i in problem.triples[0]]
    labels = [partial[i] for i in fixed_triangle]
    assert len(set(labels)) == 3 and '?' not in labels
    labels.extend(sorted(set('01234') - set(labels)))
    labels.append('?')
    translation = str.maketrans(''.join(labels), '01234?')
    normalized = partial.translate(translation)
    if normalized.index('4') < normalized.index('3'):
        normalized = normalized.translate(str.maketrans('34', '43'))
    adjacency = search.closed.adjacency(total, problem.strip_edges)
    holes = [i for i, c in enumerate(normalized) if c == '?']
    for i, j in problem.strip_edges:
        assert '?' in (normalized[i], normalized[j]) or normalized[i] != normalized[j]
    distances = neighbourhood_distances(adjacency, holes)
    clauses = clauses_for(problem.strip_edges, total, fixed_triangle, search.literal)
    print(f'c 3462 vertices, {len(problem.strip_edges)} true edges, {len(clauses)} clauses.', flush=True)
    deadline = monotonic() + args.seconds
    with Solver(name='cadical300', bootstrap_with=clauses) as solver:
        solver.set_phases([search.literal(i, int(c)) for i, c in enumerate(normalized) if c != '?'])
        radii = list(range(1, max(distances.values()) + 1))
        for radius in radii:
            assumptions = [search.literal(i, int(c)) for i, c in enumerate(normalized)
                           if c != '?' and distances.get(i, radius + 1) > radius]
            local_deadline = min(deadline, monotonic() + 12) if assumptions else deadline
            decision = search.solve(solver, local_deadline, 20000, assumptions)
            print(f'c radius {radius}, {len(assumptions)} fixed vertices, result {decision}, '
                  f'{solver.accum_stats()}', flush=True)
            if decision is True:
                model = ''.join(map(str, search.assignment(solver.get_model(), total)))
                problem.checked_coloring(model)
                args.result.write_text(model + '\n')
                print('s SATISFIABLE; independently checked every geometric unit edge.', flush=True)
                return
            if decision is False and not assumptions:
                print('s UNSATISFIABLE candidate; an independent static proof is still required.', flush=True)
                return
            if monotonic() >= deadline:
                break
    print('s UNKNOWN', flush=True)


if __name__ == '__main__':
    main()
