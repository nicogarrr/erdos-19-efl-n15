// Standard C++17 exact verifier for four additional long lines.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <unordered_map>
#include <utility>
#include <vector>

using Mask = unsigned;
using Word = std::uint64_t;
using Lines = std::array<Mask, 4>;
using Anchors = std::array<Mask, 3>;
using Private = std::array<std::array<int, 3>, 4>;
using Intersections = std::array<int, 3>;
constexpr Mask universe = (1u << 15) - 1;

int size(Mask m) {
    int n = 0;
    while (m) { m &= m - 1; ++n; }
    return n;
}

std::vector<int> points(Mask m) {
    std::vector<int> answer;
    for (int v = 0; v < 15; ++v)
        if ((m >> v) & 1u) answer.push_back(v);
    return answer;
}

Mask mask(std::initializer_list<int> list) {
    Mask m = 0;
    for (int v : list) m |= 1u << v;
    return m;
}

std::pair<Private, Intersections> decompose(const Anchors& Q) {
    Private groups{};
    Intersections intersection{};
    Mask used = 0;
    for (int i = 0; i < 3; ++i) {
        const Mask overlap = Q[(i + 1) % 3] & Q[(i + 2) % 3];
        assert(size(Q[i]) == 5 && size(overlap) == 1 && !(used & overlap));
        used |= overlap;
        intersection[i] = points(overlap).front();
    }
    for (int i = 0; i < 4; ++i) {
        auto list = points(i < 3 ? Q[i] & ~used : universe & ~(Q[0] | Q[1] | Q[2]));
        assert(list.size() == 3);
        std::copy(list.begin(), list.end(), groups[i].begin());
    }
    return {groups, intersection};
}

std::array<std::vector<std::array<int, 16>>, 5> permutations() {
    std::array<std::vector<std::array<int, 16>>, 5> all;
    for (int k = 0; k <= 4; ++k) {
        std::vector<int> p(k);
        std::iota(p.begin(), p.end(), 0);
        do {
            std::array<int, 16> result{};
            for (int t = 0; t < (1 << k); ++t)
                for (int j = 0; j < k; ++j)
                    result[t] |= ((t >> p[j]) & 1) << j;
            all[k].push_back(result);
        } while (std::next_permutation(p.begin(), p.end()));
    }
    return all;
}

const auto perms = permutations();

// Each hit mask fits four bits; three sorted hits fit twelve.
int triple(int a, int b, int c) {
    if (a > b) std::swap(a, b);
    if (b > c) std::swap(b, c);
    if (a > b) std::swap(a, b);
    return (a << 8) | (b << 4) | c;
}

Word profile(const Lines& F, int k, const Private& G, const Intersections& J) {
    int hits[15]{};
    for (int v = 0; v < 15; ++v)
        for (int i = 0; i < k; ++i)
            hits[v] |= ((F[i] >> v) & 1u) << i;
    Word best = std::numeric_limits<Word>::max();
    for (const auto& reorder : perms[k]) {
        auto block = [&](const std::array<int, 3>& g) {
            return triple(reorder[hits[g[0]]], reorder[hits[g[1]]], reorder[hits[g[2]]]);
        };
        int B[3]; // each coupled private/singleton block fits sixteen bits
        for (int i = 0; i < 3; ++i) B[i] = (block(G[i]) << 4) | reorder[hits[J[i]]];
        if (B[0] > B[1]) std::swap(B[0], B[1]);
        if (B[1] > B[2]) std::swap(B[1], B[2]);
        if (B[0] > B[1]) std::swap(B[0], B[1]);
        const Word packed = (Word(B[0]) << 44) | (Word(B[1]) << 28) |
                            (Word(B[2]) << 12) | Word(block(G[3]));
        best = std::min(best, packed);
    }
    return best;
}

bool legal(Mask F, const Anchors& Q) {
    for (auto A : Q) if (size(F & A) > 1) return false;
    return true;
}

bool reflection(Mask F, int c) {
    for (int v : points(F)) if (!(F & (1u << ((2*c - v + 15) % 15)))) return false;
    return true;
}

using ColoredLine = std::pair<Mask, int>;
bool compatible(ColoredLine a, ColoredLine b) {
    const auto meet = a.first & b.first;
    return size(meet) <= 1 && (!meet || a.second != b.second);
}

void literal(const Anchors& Q, const std::array<int, 3>& colors,
             const std::array<ColoredLine, 4>& extra) {
    Mask at[15]{};
    bool consumed[15][15]{};
    int n = 0;
    auto line = [&](Mask f, int c) {
        const auto points_in_line = points(f);
        for (std::size_t i = 0; i < points_in_line.size(); ++i) {
            const int v = points_in_line[i];
            assert(!(at[v] & (1u << c)));
            at[v] |= 1u << c;
            for (std::size_t j = i + 1; j < points_in_line.size(); ++j) {
                const int w = points_in_line[j];
                assert(!consumed[v][w]); consumed[v][w] = true; ++n;
            }
        }
    };
    for (int i = 0; i < 3; ++i) line(Q[i], colors[i]);
    for (auto [m, c] : extra) line(m, c);
    for (int u = 0; u < 15; ++u)
        for (int v = u + 1; v < 15; ++v)
            if (!consumed[u][v]) line((1u<<u) | (1u<<v), 8*(u + v) % 15);
    assert(n == 105);
}

// Each row contains the second and third colors, then three point masks.
// The first color is always 0.  Bit v in a point mask represents point v.
constexpr int layouts[][5] = {
    {1, 2, 24583, 6242, 5764},
    {1, 2, 24583, 6242, 3844},
    {1, 2, 24583, 5282, 3844},
    {1, 2, 24583, 2882, 5764},
    {1, 2, 20491, 10322, 1557},
    {1, 2, 20491, 10322, 18724},
    {1, 2, 20491, 10322, 6532},
    {1, 2, 20491, 9362, 2325},
    {1, 2, 20491, 9362, 24676},
    {1, 2, 20491, 9362, 17956},
    {1, 2, 20491, 9362, 6532},
    {1, 2, 20491, 8978, 24676},
    {1, 2, 20491, 8978, 17956},
    {1, 2, 20491, 8978, 12484},
    {1, 2, 20491, 8978, 6532},
    {1, 2, 20491, 8978, 5764},
    {1, 2, 20491, 3266, 8277},
    {1, 2, 20491, 3266, 2325},
    {1, 2, 20491, 3266, 1557},
    {1, 2, 20491, 2882, 8277},
    {1, 2, 20491, 2882, 1557},
    {1, 2, 20491, 2882, 24676},
    {1, 2, 20491, 1922, 2325},
    {1, 2, 18451, 5282, 24676},
    {1, 2, 18451, 5282, 3844},
    {1, 2, 17443, 2882, 8277},
    {1, 2, 16771, 10322, 3844},
    {1, 2, 16771, 6242, 5764},
    {1, 2, 12301, 8978, 17956},
    {1, 2, 12301, 5282, 3844},
    {1, 2, 10261, 18506, 20644},
    {1, 2, 10261, 18506, 17956},
    {1, 2, 10261, 6242, 17956},
    {1, 2, 8773, 12338, 6532},
    {1, 2, 5161, 8215, 3844},
    {1, 2, 2449, 16399, 5764},
    {1, 3, 24583, 1922, 4681},
};

int main() {
    const Anchors ref{mask({0,1,2,10,11}), mask({3,4,5,9,11}), mask({6,7,8,9,10})};
    const auto [G,J] = decompose(ref);
    std::vector<Mask> long_sets, marks;
    for (Mask m = 0; m <= universe; ++m) if (size(m) == 3 || size(m) == 4) {
        long_sets.push_back(m);
        if (legal(m,ref)) marks.push_back(m);
    }
    std::unordered_map<Word, Lines> pending{{0, Lines{}}};
    for (int k = 1; k <= 4; ++k) {
        std::unordered_map<Word, Lines> next;
        for (const auto& [key, S] : pending) for (auto m : marks) {
            bool valid = true;
            for (int j = 0; j < k - 1; ++j) if (size(m & S[j]) > 1) valid = false;
            if (valid) {
                auto T = S; T[k - 1] = m;
                next.emplace(profile(T, k, G, J), T);
            }
        }
        pending = std::move(next);
        std::cout << "Mark count " << k << ": " << pending.size() << " profiles\n";
    }
    const auto expected = pending.size();
    assert(expected == 29156);
    std::map<int, int> totals;
    for (const auto& [key, F] : pending) {
        int q = 0;
        for (auto m : F) q += size(m) == 4;
        ++totals[q];
    }
    int direct = 0;
    for (const auto& r : layouts) {
        const std::array<int, 3> colors{0,r[0],r[1]};
        const Anchors Q{Mask(r[2]),Mask(r[3]),Mask(r[4])};
        const auto [V,W] = decompose(Q);
        for (int j = 0; j < 3; ++j) assert(reflection(Q[j], colors[j]));
        std::vector<ColoredLine> R;
        for (auto m : long_sets) if (legal(m, Q)) {
            for (int c = 1; c < 15; ++c)
                if (c != colors[1] && c != colors[2] && reflection(m, c)) R.emplace_back(m, c);
        }
        const auto n = R.size();
        for (std::size_t a = 0; a < n; ++a) for (std::size_t b = a+1; b < n; ++b) {
            if (!compatible(R[a], R[b])) continue;
            for (std::size_t c = b+1; c < n; ++c) {
                if (!compatible(R[a], R[c]) || !compatible(R[b], R[c])) continue;
                for (std::size_t d = c+1; d < n; ++d) {
                    if (!compatible(R[a], R[d]) || !compatible(R[b], R[d]) || !compatible(R[c], R[d])) continue;
                    std::array<ColoredLine, 4> E{R[a],R[b],R[c],R[d]};
                    const Lines F{R[a].first,R[b].first,R[c].first,R[d].first};
                    if (pending.erase(profile(F, 4, V, W))) { literal(Q, colors, E); ++direct; }
                }
            }
        }
    }
    for (const auto& [q, n] : totals) std::cout << q << " quadruples: " << n << '\n';
    std::cout << "Four-mark profiles with literal 105-pair check: " << direct << '\n';
    std::cout << "Uncovered profiles: " << pending.size() << '\n';
    assert(pending.empty() && std::size_t(direct) == expected);
    std::cout << "PASS: 37 fixed reflection templates cover all four-mark profiles.\n";
}
