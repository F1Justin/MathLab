// Search only. verify_cover.py checks the rounded output independently.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

struct Interval { double lo, hi; };
struct Track { int speed; double phase; };
struct Event { double time; int change; };
using State = std::vector<Track>;
using Gaps = std::vector<Interval>;
using Random = std::mt19937_64;

double mod1(double x) { return x - std::floor(x); }

Gaps gaps(const State& tracks, double radius, int omit = -1) {
    std::vector<Interval> arcs;
    arcs.reserve(13000);
    for (int i = 0; i < static_cast<int>(tracks.size()); ++i) {
        if (i == omit) continue;
        auto [speed, phase] = tracks[i];
        for (int lap = 0; lap <= speed + 1; ++lap) {
            double lo = (lap - phase - radius) / speed;
            double hi = (lap - phase + radius) / speed;
            if (hi > 0 && lo < 1) arcs.push_back({lo, hi});
        }
    }
    std::sort(arcs.begin(), arcs.end(), [](Interval a, Interval b) { return a.lo < b.lo; });
    Gaps result;
    double end = 0;
    for (auto [lo, hi] : arcs) {
        if (lo > end) result.push_back({end, lo});
        if (hi > end) end = hi;
        if (end >= 1) return result;
    }
    result.push_back({end, 1});
    return result;
}

double measure(const Gaps& holes) {
    double length = 0;
    for (auto [lo, hi] : holes) length += hi - lo;
    return length;
}

int gap_owner(const State& state, double radius, Random& rng) {
    auto holes = gaps(state, radius);
    if (holes.empty()) return static_cast<int>(rng() % state.size());
    std::sort(holes.begin(), holes.end(), [](Interval a, Interval b) {
        return a.hi - a.lo > b.hi - b.lo;
    });
    auto [lo, hi] = holes[rng() % std::min<std::size_t>(holes.size(), 5)];
    double time = (lo + hi) / 2, before = 1, after = 1;
    int left = 0, right = 0;
    for (int i = 0; i < static_cast<int>(state.size()); ++i) {
        auto [speed, phase] = state[i];
        double position = mod1(speed * time + phase);
        double from_end = (position - radius) / speed;
        double to_start = (1 - radius - position) / speed;
        if (from_end < before) { before = from_end; left = i; }
        if (to_start < after) { after = to_start; right = i; }
    }
    return rng() % 2 ? left : right;
}

// Project the missing intervals onto the phase circle. Their overlap with a
// moving arc has a constant derivative between the four endpoint events.
std::pair<double, double> best_phase(const Gaps& holes, double r, int speed,
                                     double old, bool wander, Random& rng) {
    std::vector<Event> events;
    events.reserve(8 * holes.size());
    double base = 0, at_zero = 0, at_old = 0;
    int gradient = 0;
    const double old_center = mod1(-old);
    auto event = [&](double x, int change) {
        x = mod1(x);
        if (x > 0) events.push_back({x, change});
    };
    auto interval = [&](double a, double b) {
        auto overlap = [&](double lo, double hi) {
            return std::max(0.0, std::min(b, hi) - std::max(a, lo));
        };
        at_zero += overlap(0, r) + overlap(1 - r, 1);
        for (int j = -1; j <= 1; ++j) at_old += overlap(old_center + j - r, old_center + j + r);
        gradient += (a <= r && r < b) - (a <= 1 - r && 1 - r < b);
        event(a - r, 1);
        event(b - r, -1);
        event(a + r, -1);
        event(b + r, 1);
    };
    for (auto [lo, hi] : holes) {
        double length = (hi - lo) * speed;
        double laps = std::floor(length);
        base += laps * 2 * r;
        double start = mod1(lo * speed), stop = start + (length - laps);
        if (stop > start) interval(start, std::min(stop, 1.0));
        if (stop > 1) interval(0, stop - 1);
    }
    std::sort(events.begin(), events.end(), [](Event a, Event b) { return a.time < b.time; });
    double best = at_old, center = old_center, value = at_zero, pos = 0;
    int ties = 1;
    auto consider = [&](double candidate, double score) {
        const double tol = 3e-13;
        if (score > best + tol) {
            best = score;
            center = candidate;
            ties = 1;
        } else if (wander && std::abs(score - best) <= tol && rng() % (++ties) == 0) {
            center = candidate;
        }
    };
    consider(0, value);
    for (const auto& [time, change] : events) {
        if (gradient == 0 && time > pos) consider((pos + time) / 2, value);
        value += gradient * (time - pos);
        consider(time, value);
        gradient += change;
        pos = time;
    }
    if (gradient == 0 && pos < 1) consider((pos + 1) / 2, value);
    return {(best + base) / speed, mod1(-center)};
}

void record(const State& tracks, const std::string& output, int sweep, double loss) {
    std::cout << "sweep=" << sweep << " uncovered=" << std::setprecision(12) << loss << std::endl;
    std::ofstream out(output);
    for (auto [speed, phase] : tracks) out << speed << ' ' << std::fixed << std::setprecision(12) << phase << '\n';
}

int main(int argc, char** argv) {
    if (argc != 8) {
        std::cerr << "usage: retime INPUT OUTPUT SEED SWEEPS SPEED_CAP MODE TARGET_N\n";
        return 2;
    }
    std::ifstream source(argv[1]);
    State initial;
    Track track;
    while (source >> track.speed >> track.phase) initial.push_back(track);
    const int sweeps = std::stoi(argv[4]), cap = std::stoi(argv[5]);
    const int mode = std::stoi(argv[6]), n = std::stoi(argv[7]);
    if (initial.empty() || static_cast<int>(initial.size()) > n || n <= 0) return 2;
    Random rng(std::stoull(argv[3]));
    const double target = 1 / (n + 1.005);
    auto change_speed = [&](State& state, int index, double radius, int forced) {
        const Gaps holes = gaps(state, radius, index);
        std::vector<bool> active(cap + 1);
        for (int i = 0; i < static_cast<int>(state.size()); ++i) {
            if (i != index && state[i].speed <= cap) active[state[i].speed] = true;
        }
        struct Option { double gain; Track track; };
        std::vector<Option> options;
        double leader = -1;
        double reference = state[index].phase;
        for (int v = 1; v <= cap; ++v) {
            if (active[v] || (forced && v == state[index].speed)) continue;
            auto [gain, phase] = best_phase(holes, radius, v, reference, false, rng);
            options.push_back({gain, {v, phase}});
            if (!forced && gain > leader) {
                leader = gain;
                reference = phase;
            }
        }
        if (options.empty()) return;
        std::stable_sort(options.begin(), options.end(), [](Option a, Option b) { return a.gain > b.gain; });
        std::size_t pick = 0;
        if (forced > 1) {
            pick = rng() % std::min(options.size(), static_cast<std::size_t>(forced));
        }
        state[index] = options[pick].track;
    };
    while (static_cast<int>(initial.size()) < n) {
        initial.push_back({0, 0});
        change_speed(initial, static_cast<int>(initial.size()) - 1, target, 0);
    }
    State state = initial, best_state = initial;
    double best = measure(gaps(state, target));
    record(best_state, argv[2], -1, best);
    std::vector<int> order(n);
    std::iota(order.begin(), order.end(), 0);
    std::uniform_real_distribution<double> unit(0, 1);
    int last_gain = -1;
    for (int sweep = 0; sweep < sweeps && best > 1e-13; ++sweep) {
        std::shuffle(order.begin(), order.end(), rng);
        double radius = target;
        if (mode == 2 && sweep - last_gain > 18 && sweep % 24 == 0) {
            state = best_state;
            int index = (sweep / 24) % 5 ? gap_owner(state, target, rng) : order[0];
            change_speed(state, index, target, 1 + (sweep / 24) % 9);
            if ((sweep / 24) % 4 == 0) {
                change_speed(state, gap_owner(state, target, rng), target, 5);
            }
        }
        if (sweep - last_gain > 7) {
            if (sweep % 9 == 0 && mode != 2) {
                state = best_state;
                double scale = target * (0.04 + .45 * unit(rng));
                for (int j = 0; j < 3 + sweep % 7; ++j) {
                    auto& chosen = state[order[j]];
                    chosen.phase = mod1(chosen.phase + scale * (2 * unit(rng) - 1));
                }
            } else if (sweep % 9 < 4) {
                radius = 1 / (n + 1.005 + (2 * unit(rng) - 1) * .18);
            }
        }
        for (int index : order) {
            const Gaps holes = gaps(state, radius, index);
            if (holes.empty()) continue;
            auto& chosen = state[index];
            chosen.phase = best_phase(holes, radius, chosen.speed, chosen.phase,
                                      sweep % 3 == 2, rng).second;
        }
        if (mode && sweep % 3 == 2) change_speed(state, order[0], radius, 0);
        const double loss = measure(gaps(state, target));
        if (loss + 1e-13 < best) {
            best = loss;
            best_state = state;
            last_gain = sweep;
            record(best_state, argv[2], sweep, best);
        }
    }
}
