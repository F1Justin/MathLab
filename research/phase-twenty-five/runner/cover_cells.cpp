// Enumerate minimal-by-adjacency open-cell supports for a finite runner menu.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

struct Event {
    std::int64_t numerator;
    int speed, candidate;
    bool starts;
};

__int128 cross(const Event& a, const Event& b) {
    return static_cast<__int128>(a.numerator) * b.speed
        - static_cast<__int128>(b.numerator) * a.speed;
}

int main() {
    int count;
    std::int64_t denominator, radius;
    if (!(std::cin >> count >> denominator >> radius) || count < 1
        || radius < 1 || radius >= denominator / 2) return 1;
    std::vector<Event> events;
    for (int index = 0; index < count; ++index) {
        int speed;
        std::int64_t phase;
        if (!(std::cin >> speed >> phase) || speed <= 0
            || phase < 0 || phase >= denominator) return 1;
        const auto terminal = denominator * speed;
        for (int lap = 0; lap <= speed + 1; ++lap) {
            const auto center = denominator * lap - phase;
            const auto start = std::max<std::int64_t>(0, center - radius);
            const auto end = std::min(terminal, center + radius);
            if (start < end) {
                events.push_back({start, speed, index, true});
                events.push_back({end, speed, index, false});
            }
        }
    }
    events.push_back({0, 1, -1, true});
    events.push_back({denominator, 1, -1, false});
    std::sort(events.begin(), events.end(), [](const Event& a, const Event& b) {
        return cross(a, b) < 0;
    });
    std::set<int> active;
    std::size_t begin = 0, end = 0, emitted = 0;
    while (end < events.size()) {
        bool departure = false;
        do {
            const auto e = events[end++];
            if (e.candidate >= 0) {
                if (e.starts) {
                    if (!active.insert(e.candidate).second) return 2;
                } else {
                    if (active.erase(e.candidate) != 1) return 2;
                    departure = true;
                }
            }
        } while (end < events.size() && cross(events[begin], events[end]) == 0);
        if (end == events.size()) break;
        // Pure insertion at the left or pure removal at the right gives a
        // smaller neighbouring support, unless this is a boundary cell.
        const bool boundary_left = events[begin].numerator == 0;
        const bool boundary_right =
            events[end].numerator == denominator * events[end].speed;
        if (boundary_left || departure) {
            bool arrival = false;
            for (auto i = end; i < events.size() && cross(events[end], events[i]) == 0; ++i)
                arrival = arrival || events[i].starts;
            if (arrival || boundary_right) {
                for (int candidate : active) std::cout << candidate << ' ';
                std::cout << '\n';
                ++emitted;
            }
        }
        begin = end;
    }
    if (!active.empty()) return 2;
    std::cerr << "arc events " << events.size() - 2 << ", support cells " << emitted << '\n';
    return 0;
}
