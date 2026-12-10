// Cycle-guided search. Validate any output separately with rational arithmetic.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <tuple>
#include <unordered_set>
#include <vector>

struct Track { int speed; double phase; };
struct Arc { int owner; int lap; double center; };
struct Edge { int from; int to; double bound; int site; };
struct Solve { std::vector<double> shifts; std::vector<Edge> cycle; double deficit; };
using Chain = std::vector<int>;

class Search {
    std::vector<Track> tracks;
    std::vector<Arc> arcs;
    std::vector<int> by_left;
    std::vector<double> half_width, movement;
    double radius;
    std::mt19937 rng;

    Solve solve(const Chain& chain, int extra_cycles) const {
        const int size = tracks.size(), length = chain.size();
        std::vector<Edge> tight((size + 1) * (size + 1), {-1, -1, 1.0, -1});
        for (int j = 0; j < length; ++j) {
            const Arc a = arcs[chain[j]], b = arcs[chain[(j+1) % length]];
            const double bound = a.center - b.center - (j+1 == length)
                               + half_width[a.owner] + half_width[b.owner];
            auto& e = tight[a.owner * (size+1) + b.owner];
            if (bound < e.bound) e = {a.owner, b.owner, bound, j};
        }
        std::vector<Edge> edges;
        for (auto e : tight) if (e.from >= 0) edges.push_back(e);
        for (int j = 0; j < size; ++j) {
            edges.push_back({size, j, movement[j], -1});
            edges.push_back({j, size, movement[j], -1});
        }
        Solve result;
        result.deficit = 0;
        for (int relaxation = 0; relaxation <= extra_cycles; ++relaxation) {
            std::vector<double> distance(size+1);
            std::vector<int> predecessor(size+1, -1);
            int last = -1;
            for (int pass = 0; pass <= size; ++pass) {
                last = -1;
                for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
                    const auto& e = edges[i];
                    double d = distance[e.from] + e.bound;
                    if (d + 1e-14 < distance[e.to]) {
                        distance[e.to] = d;
                        predecessor[e.to] = i;
                        last = e.to;
                    }
                }
                if (last < 0) break;
            }
            if (last < 0) {
                if (!relaxation) {
                    for (int j = 0; j < size; ++j) distance[j] -= distance[size];
                    distance.pop_back();
                    result.shifts = std::move(distance);
                }
                return result;
            }
            for (int j = 0; j <= size; ++j) last = edges[predecessor[last]].from;
            const int start = last;
            int weakest = -1;
            double sum = 0;
            do {
                const int edge_index = predecessor[last];
                const auto& e = edges[edge_index];
                sum += e.bound;
                if (e.site >= 0 && (weakest < 0 || e.bound < edges[weakest].bound)) {
                    weakest = edge_index;
                }
                if (!relaxation) result.cycle.push_back(e);
                last = e.from;
            } while (last != start);
            result.deficit += -sum;
            if (weakest < 0) return result;
            edges.erase(edges.begin() + weakest);
        }
        return result;
    }

    Chain frontier() const {
        Chain chain;
        double end = -2;
        for (int id : by_left) {
            const auto& arc = arcs[id];
            const double right = arc.center + half_width[arc.owner];
            if (right <= end) continue;
            end = right;
            if (0 <= arc.center && arc.center < 1) chain.push_back(id);
        }
        return chain;
    }

    bool can_join(int first, int second) const {
        const auto [a, ka, ca] = arcs[first];
        const auto [b, kb, cb] = arcs[second];
        return cb - ca <= half_width[a]+half_width[b]+(a == b ? 0 : movement[a]+movement[b]);
    }

    std::vector<Chain> detours(const Chain& chain, const std::vector<Edge>& cycle) const {
        std::vector<Chain> choices;
        const int length = chain.size();
        for (const Edge e : cycle) {
            if (e.site < 0) continue;
            // Keep the anchor and one arc on either side of the period seam.
            const int first = std::max(0, e.site-2);
            const int last = std::min(length-1, e.site+3);
            for (int i = first; i <= e.site && i+1 < length; ++i) {
                for (int j = e.site+1; j <= last; ++j) {
                    if (j > i+1 && can_join(chain[i], chain[j])) {
                        Chain proposal = chain;
                        proposal.erase(proposal.begin()+i+1, proposal.begin()+j);
                        choices.push_back(std::move(proposal));
                    }
                    const double lo = arcs[chain[i]].center;
                    const double hi = arcs[chain[j]].center;
                    if (hi <= lo) continue;
                    for (int id : by_left) {
                        const auto& arc = arcs[id];
                        if (arc.center <= lo || arc.center >= hi) continue;
                        if (!can_join(chain[i], id) || !can_join(id, chain[j])) continue;
                        if (j == i+2 && id == chain[i+1]) continue;
                        Chain proposal = chain;
                        proposal.erase(proposal.begin()+i+1, proposal.begin()+j);
                        proposal.insert(proposal.begin()+i+1, id);
                        choices.push_back(std::move(proposal));
                    }
                }
            }
        }
        return choices;
    }

    static std::size_t hash_chain(const Chain& chain) {
        std::size_t hash = 0;
        for (std::size_t id : chain) hash = (hash ^ (id + 1)) * 0x100000001b3ULL;
        return hash;
    }

public:
    Search(std::vector<Track> input, double r, double phase_width, unsigned seed)
      : tracks(std::move(input)), radius(r), rng(seed) {
        for (const auto [speed, phase] : tracks) {
            const int runner = half_width.size();
            half_width.push_back(radius / speed);
            movement.push_back(phase_width / speed);
            for (int lap = -1; lap <= speed+1; ++lap) {
                by_left.push_back(arcs.size());
                arcs.push_back({runner, lap, (lap-phase)/speed});
            }
        }
        std::sort(by_left.begin(), by_left.end(), [&](int i, int j) {
            const auto a = arcs[i], b = arcs[j];
            return a.center-half_width[a.owner] < b.center-half_width[b.owner];
        });
    }

    bool run(int layers, int beam, const char* output) {
        struct State { Chain chain; Solve answer; };
        Chain initial = frontier();
        std::vector<State> states{{initial, solve(initial, 3)}};
        std::unordered_set<std::size_t> seen{hash_chain(initial)};
        double best = std::numeric_limits<double>::infinity();
        for (int layer = 0; layer <= layers && !states.empty(); ++layer) {
            std::vector<State> successors;
            for (const auto& [chain, answer] : states) {
                if (!answer.shifts.empty()) {
                    std::ofstream out(output);
                    out << std::fixed << std::setprecision(16);
                    for (std::size_t j = 0; j < tracks.size(); ++j) {
                        double phase = tracks[j].phase - tracks[j].speed*answer.shifts[j];
                        out << tracks[j].speed << ' ' << phase-std::floor(phase) << '\n';
                    }
                    std::cout << "candidate layer=" << layer << " visited=" << seen.size() << '\n';
                    return true;
                }
                if (answer.deficit < best - 1e-14) {
                    best = answer.deficit;
                    std::cout << "layer=" << layer << " visited=" << seen.size()
                              << " cycle_score=" << std::setprecision(12) << best << std::endl;
                }
                if (layer == layers) continue;
                auto options = detours(chain, answer.cycle);
                std::shuffle(options.begin(), options.end(), rng);
                for (auto& proposal : options) {
                    if (!seen.insert(hash_chain(proposal)).second) continue;
                    auto next = solve(proposal, 3);
                    successors.push_back({std::move(proposal), std::move(next)});
                }
            }
            std::stable_sort(successors.begin(), successors.end(), [](const State& a, const State& b) {
                if (a.answer.shifts.empty() != b.answer.shifts.empty()) return !a.answer.shifts.empty();
                return a.answer.deficit < b.answer.deficit;
            });
            if (static_cast<int>(successors.size()) > beam) successors.resize(beam);
            states = std::move(successors);
        }
        std::cout << "no candidate visited=" << seen.size() << '\n';
        return false;
    }
};

int main(int argc, char** argv) {
    if (argc != 7) {
        std::cerr << "contact_detours INPUT OUTPUT PHASE_WIDTH LAYERS BEAM SEED\n";
        return 2;
    }
    std::ifstream in(argv[1]);
    std::vector<Track> tracks;
    Track track;
    while (in >> track.speed >> track.phase) tracks.push_back(track);
    if (tracks.empty()) return 2;
    const double radius = 1.0 / (tracks.size()+1) - 1e-10;
    Search search(std::move(tracks), radius, std::stod(argv[3]), std::stoul(argv[6]));
    search.run(std::stoi(argv[4]), std::stoi(argv[5]), argv[2]);
}
