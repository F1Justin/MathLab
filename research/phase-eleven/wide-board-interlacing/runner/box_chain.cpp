// Phase-box search at fixed speeds. Check any candidate with verify_cover.py.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <optional>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Real = long double;
constexpr Real tolerance = 2e-16L;

struct Track { int speed; Real phase; };
struct Arc { int track; Real left, right; };
struct Edge { int from, to; Real bound; };
using Option = std::vector<Edge>;
using Clause = std::vector<Option>;

class Distances {
public:
    explicit Distances(int size) : n(size), d(size * size, 0) {}

    Real& at(int i, int j) { return d[i * n + j]; }
    Real at(int i, int j) const { return d[i * n + j]; }

    bool add(const Edge& e) {
        if (at(e.from, e.to) <= e.bound + tolerance) return true;
        if (at(e.to, e.from) + e.bound < -tolerance) return false;
        std::vector<Real> incoming(n), outgoing(n);
        for (int i = 0; i < n; ++i) {
            incoming[i] = at(i, e.from) + e.bound;
            outgoing[i] = at(e.to, i);
        }
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                at(i, j) = std::min(at(i, j), incoming[i] + outgoing[j]);
        return true;
    }

    bool implied(const Option& option) const {
        return std::all_of(option.begin(), option.end(), [&](const Edge& edge) {
            return at(edge.from, edge.to) <= edge.bound + tolerance;
        });
    }

    bool permits(const Option& option) const {
        if (option.empty()) return true;
        if (option.size() == 1)
            return at(option.front().to, option.front().from) + option.front().bound >= -tolerance;
        std::vector<int> vertices;
        for (const auto& e : option) {
            if (at(e.to, e.from) + e.bound < -tolerance) return false;
            vertices.push_back(e.from);
            vertices.push_back(e.to);
        }
        std::sort(vertices.begin(), vertices.end());
        vertices.erase(std::unique(vertices.begin(), vertices.end()), vertices.end());
        const int count = static_cast<int>(vertices.size());
        Distances sub(count);
        for (int i = 0; i < count; ++i)
            for (int j = 0; j < count; ++j)
                sub.at(i, j) = at(vertices[i], vertices[j]);
        for (const auto& e : option) {
            const int i = std::lower_bound(vertices.begin(), vertices.end(), e.from) - vertices.begin();
            const int j = std::lower_bound(vertices.begin(), vertices.end(), e.to) - vertices.begin();
            if (!sub.add({i, j, e.bound})) return false;
        }
        return true;
    }

    bool add(const Option& option) {
        for (const auto& e : option)
            if (!add(e)) return false;
        return true;
    }

private:
    int n;
    std::vector<Real> d;
};

std::vector<std::pair<Real, Real>> robust_gaps(
    const std::vector<Arc>& arcs, const std::vector<Real>& bounds
) {
    std::vector<std::pair<Real, Real>> shrunk;
    for (const auto& a : arcs) {
        Real d = bounds[a.track];
        if (a.left + d <= a.right - d)
            shrunk.emplace_back(a.left + d, a.right - d);
    }
    std::sort(shrunk.begin(), shrunk.end());
    std::vector<std::pair<Real, Real>> gaps;
    Real end = 0;
    for (auto [lo, hi] : shrunk) {
        if (lo > end && end < 1) gaps.emplace_back(end, std::min(lo, Real{1}));
        end = std::max(end, hi);
        if (end >= 1 || lo >= 1) return gaps;
    }
    if (end < 1) gaps.emplace_back(end, 1);
    return gaps;
}

// Each candidate starts or overlaps its predecessor and can extend its right
// end. The order of the chosen right ends is imposed by difference bounds.
class Chains {
public:
    Chains(const std::vector<Arc>& arcs, const std::vector<Real>& bounds,
           const Distances& box, Real left, Real right, int choice_limit)
        : box(box), right(right), zero(static_cast<int>(bounds.size())),
          choice_limit(choice_limit) {
        for (const auto& a : arcs)
            if (a.left - bounds[a.track] <= right + tolerance &&
                a.right + bounds[a.track] >= left - tolerance)
                candidates.push_back(a);
        used.resize(candidates.size(), false);
        if (candidates.size() > 28) throw std::runtime_error("component arc limit");
        for (int i = 0; i < static_cast<int>(candidates.size()); ++i) {
            const auto& a = candidates[i];
            if (a.left - bounds[a.track] > left + tolerance) continue;
            Option option{{zero, a.track, left - a.left}, {a.track, zero, a.right - left}};
            if (box.permits(option)) extend(i, option);
        }
    }

    Clause options;

private:
    const Distances& box;
    Real right;
    int zero, choice_limit;
    std::vector<Arc> candidates;
    std::vector<bool> used;
    int visits = 0;

    void extend(int current, Option& option) {
        if (++visits > 20 * choice_limit || static_cast<int>(options.size()) >= choice_limit)
            throw std::runtime_error("component chain limit");
        const auto& a = candidates[current];
        option.push_back({a.track, zero, a.right - right});
        if (box.permits(option)) {
            Option needed;
            for (const auto& e : option)
                if (box.at(e.from, e.to) > e.bound + tolerance) needed.push_back(e);
            options.push_back(std::move(needed));
        }
        option.pop_back();
        if (box.at(a.track, zero) <= a.right - right + tolerance) return;
        used[current] = true;
        for (int j = 0; j < static_cast<int>(candidates.size()); ++j) {
            if (used[j]) continue;
            const auto& b = candidates[j];
            if (a.track == b.track) continue;
            const Real max_shift = box.at(a.track, b.track);
            const Real min_shift = -box.at(b.track, a.track);
            if (b.right + max_shift <= a.right + tolerance ||
                b.left + min_shift > a.right + tolerance) continue;
            option.push_back({a.track, b.track, a.right - b.left});
            option.push_back({b.track, a.track, b.right - a.right});
            if (box.permits(option)) extend(j, option);
            option.resize(option.size() - 2);
        }
        used[current] = false;
    }
};

class Search {
public:
    Search(const std::vector<Arc>& arcs, const std::vector<Real>& bounds, const Distances& box,
           const std::vector<std::pair<Real, Real>>& gaps, const std::vector<Track>& tracks,
           int chain_limit, int node_limit)
        : arcs(arcs), bounds(bounds), box(box), gaps(gaps), candidates(gaps.size()),
          chain_limit(chain_limit), node_limit(node_limit) {
        for (const auto& t : tracks) units.push_back(1.0L / t.speed);
        units.push_back(0);
    }

    bool run(const Distances& d) {
        if (++visits > node_limit) throw std::runtime_error("branch limit");
        const auto delays = center(d);
        const auto missing = uncovered(delays);
        if (missing.empty()) {
            solution = delays;
            return true;
        }
        std::vector<int> choices;
        int split = -1;
        bool incomplete = false;
        for (Real midpoint : missing) {
            const auto next = std::upper_bound(gaps.begin(), gaps.end(), midpoint,
                [](Real time, const auto& gap) { return time < gap.first; });
            if (next == gaps.begin() || midpoint > std::prev(next)->second + 10*tolerance)
                throw std::runtime_error("numerical placement outside a component");
            const int index = static_cast<int>(std::prev(next) - gaps.begin());
            try {
                if (!candidates[index])
                    candidates[index].emplace(Chains(arcs, bounds, box, gaps[index].first,
                                                     gaps[index].second, chain_limit).options);
            } catch (const std::runtime_error&) {
                incomplete = true;
                continue;
            }
            const auto& clause = *candidates[index];
            std::vector<int> good;
            for (int i = 0; i < static_cast<int>(clause.size()); ++i)
                if (d.permits(clause[i])) good.push_back(i);
            if (good.empty()) return false;
            if (split < 0 || choices.size() > good.size()) {
                split = index;
                choices = std::move(good);
            }
        }
        if (split < 0 && incomplete) throw std::runtime_error("component chain limit");
        for (int pick : choices) {
            Distances branch = d;
            const auto& option = (*candidates[split])[pick];
            if (d.implied(option)) throw std::runtime_error("numerical chain disagreement");
            if (branch.add(option) && run(branch)) return true;
        }
        return false;
    }

    int visits = 0;
    std::vector<Real> solution;

private:
    const std::vector<Arc>& arcs;
    const std::vector<Real>& bounds;
    const Distances& box;
    const std::vector<std::pair<Real, Real>>& gaps;
    std::vector<std::optional<Clause>> candidates;
    std::vector<Real> units;
    int chain_limit, node_limit;

    std::vector<Real> center(const Distances& d) const {
        const int n = static_cast<int>(units.size());
        Real width = 0;
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                if (i != j)
                    width = std::max(width, -d.at(i, j) / (units[i] + units[j]));
        std::vector<Real> shifts(n - 1);
        for (int i = 0; i < n-1; ++i) {
            Real upper = width * units[i], lower = -upper;
            for (int j = 0; j < n; ++j) {
                upper = std::min(upper, width * units[j] + d.at(j, i));
                lower = std::max(lower, -width * units[j] - d.at(i, j));
            }
            shifts[i] = (lower + upper) / 2;
        }
        return shifts;
    }

    std::vector<Real> uncovered(const std::vector<Real>& delays) const {
        std::vector<std::pair<Real, Real>> laid;
        for (const auto& a : arcs)
            laid.emplace_back(a.left + delays[a.track], a.right + delays[a.track]);
        std::sort(laid.begin(), laid.end());
        std::vector<Real> missing;
        Real end = 0;
        for (auto [lo, hi] : laid) {
            if (lo > end + 4*tolerance && end < 1)
                missing.push_back((std::min(lo, Real{1}) + end) / 2);
            end = std::max(end, hi);
            if (end >= 1 - 4*tolerance || lo >= 1) return missing;
        }
        if (end < 1 - 4*tolerance) missing.push_back((1 + end) / 2);
        return missing;
    }
};

int main(int argc, char** argv) {
    if (argc != 7) {
        std::cerr << "usage: box_chain input output radius half_phase_width chain_limit node_limit\n";
        return 2;
    }
    const Real radius = std::stold(argv[3]), width = std::stold(argv[4]);
    const int chain_limit = std::stoi(argv[5]), node_limit = std::stoi(argv[6]);
    if (radius <= 0 || width < 0 || width >= radius || chain_limit < 1 || node_limit < 1)
        throw std::invalid_argument("invalid search parameters");
    std::ifstream in(argv[1]);
    if (!in) throw std::runtime_error("could not open input");
    std::vector<Track> tracks;
    int speed;
    Real phase;
    while (in >> speed >> phase) {
        if (speed < 1) throw std::invalid_argument("invalid speed");
        tracks.push_back({speed, phase - std::floor(phase)});
    }
    if (!in.eof() || tracks.empty()) throw std::runtime_error("invalid input");
    const int n = static_cast<int>(tracks.size());
    std::vector<Arc> arcs;
    std::vector<Real> bounds;
    for (int i = 0; i < n; ++i) {
        const auto& t = tracks[i];
        bounds.push_back(width / t.speed);
        for (int k = 0; k <= t.speed + 1; ++k)
            arcs.push_back({i, (k - t.phase - radius) / t.speed,
                            (k - t.phase + radius) / t.speed});
    }
    Distances d(n + 1);
    for (int i = 0; i <= n; ++i)
        for (int j = 0; j <= n; ++j)
            if (i != j) d.at(i, j) = (i < n ? bounds[i] : 0) + (j < n ? bounds[j] : 0);
    const auto gaps = robust_gaps(arcs, bounds);
    std::cout << "runners=" << n << " radius=" << std::setprecision(17) << radius
              << " width=" << width << " components=" << gaps.size() << '\n';
    try {
        Search search(arcs, bounds, d, gaps, tracks, chain_limit, node_limit);
        if (!search.run(d)) {
            std::cout << "scout=no-assignment nodes=" << search.visits << '\n';
            return 1;
        }
        std::ofstream out(argv[2]);
        if (!out) throw std::runtime_error("could not create output");
        out << std::fixed << std::setprecision(20);
        for (int i = 0; i < n; ++i)
            out << tracks[i].speed << ' ' << tracks[i].phase - tracks[i].speed * search.solution[i] << '\n';
        std::cout << "scout=candidate nodes=" << search.visits << '\n';
        return 0;
    } catch (const std::runtime_error& error) {
        std::cout << "scout=stopped reason=" << error.what() << '\n';
        return 2;
    }
}
