import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

const lcm = (a, b) => a / gcd(a, b) * b;
const mod = (a, b) => ((a % b) + b) % b;
const min = (a, b) => a < b ? a : b;
const max = (a, b) => a > b ? a : b;
const order = ([a], [b]) => a < b ? -1 : a > b ? 1 : 0;

function coveringAtoms(seed, widthDenominator, maxDepth) {
  const p = BigInt(seed.n + 1);
  const tracks = seed.runners.map(([v, phase]) => [BigInt(v), ...phase.split('/').map(BigInt)]);
  const scale = lcm(p, lcm(BigInt(widthDenominator), tracks.map(row => row[2]).reduce(lcm, 1n)));
  const period = scale * tracks.map(row => row[0]).reduce(lcm, 1n);
  const radius = scale / p + scale / BigInt(widthDenominator);
  const bits = tracks.map((_, i) => 1n << BigInt(i));
  const ends = [];
  for (const [i, [speed, numerator, denominator]] of tracks.entries()) {
    const phase = mod(numerator * (scale / denominator), scale);
    const unit = period / (scale * speed);
    for (let k = 0n; k <= speed; k++) {
      const center = k * scale - phase;
      const left = max(0n, (center - radius) * unit);
      const right = min(period, (center + radius) * unit);
      if (left < right) ends.push([left, bits[i], 1], [right, bits[i], -1]);
    }
    // A track of phase close to 1 may have an entering arc centred after 1.
    const next = ((speed + 1n) * scale - phase - radius) * unit;
    if (next < period) ends.push([next, bits[i], 1], [period, bits[i], -1]);
  }
  ends.sort(order);

  const byMask = new Map();
  let mask = 0n;
  let count = 0;
  let start = 0n;
  for (const [end, bit, change] of ends) {
    if (start < end) {
      assert(count > 0);
      if (count <= maxDepth) {
        if (!byMask.has(mask)) byMask.set(mask, []);
        const pieces = byMask.get(mask);
        for (let a = p * start; a < p * end;) {
          const lift = a / period;
          const right = min(p * end, (lift + 1n) * period);
          pieces.push([a - lift * period, right - lift * period, Number(lift)]);
          a = right;
        }
      }
    }
    assert.equal(Boolean(mask & bit), change < 0);
    mask ^= bit;
    count += change;
    start = end;
  }
  assert(start === period && !mask && count === 0);
  return { bits, byMask, period, p, tracks };
}

function piecesEnabled(previousMask, newBit, byMask) {
  const intervals = [];
  let subset = previousMask;
  for (;;) {
    const pieces = byMask.get(subset | newBit);
    if (pieces) intervals.push(...pieces);
    if (!subset) break;
    subset = (subset - 1n) & previousMask;
  }
  return intervals;
}

function unionLength(pieces) {
  const sorted = pieces.slice().sort(order);
  let length = 0n;
  let end = 0n;
  for (const [left, right] of sorted) {
    if (end < right) {
      length += right - max(end, left);
      end = right;
    }
  }
  return length;
}

function heavyIntervals(pieces, p) {
  const events = pieces.flatMap(([left, right, lift]) => [[left, lift, 1], [right, lift, -1]]);
  events.sort(order);
  const active = Array(Number(p)).fill(0);
  const incompatible = Array((Number(p)-1) / 2).fill(0n);
  let many = 0n;
  let pairWeight = 0n;
  let start = 0n;
  let count = 0;
  for (const [end, lift, direction] of events) {
    if (start < end) {
      if (count > 2) {
        many += end - start;
      } else if (count === 2) {
        const occupied = active.flatMap((c, i) => c ? [i] : []);
        assert.equal(occupied.length, 2);
        const delta = occupied[1] - occupied[0];
        const distance = Math.min(delta, Number(p) - delta);
        incompatible[distance-1] += end - start;
        pairWeight += end - start;
      }
    }
    count += direction;
    active[lift] += direction;
    start = end;
  }
  const total = many + pairWeight;
  return incompatible.map(compatible => total - compatible);
}

function rational(a, b) {
  const d = gcd(a, b);
  return (a / d) + '/' + (b / d);
}

function enumerate(geometry, count, multiples) {
  const { bits, p, period, tracks, byMask } = geometry;
  const visited = Array(count+1).fill(0);
  let passed = 0;
  let first = null;
  let lowerBound = null;
  const budget = (2n * BigInt(multiples)) * (period / p);
  function visit(start, depth, removal, slots, pieces) {
    if (depth) {
      visited[depth]++;
      const mass = multiples === count ? unionLength(pieces) : heavyIntervals(pieces, p).reduce(min);
      if (mass > budget || depth === count) {
        if (lowerBound === null || mass < lowerBound) lowerBound = mass;
        if (mass <= budget) {
          passed++;
          if (!first) first = slots.map(i => Number(tracks[i][0]));
        }
        return;
      }
    }
    for (let i = start; i <= bits.length - (count - depth); i++) {
      if (multiples === count && first) break;
      const enabled = piecesEnabled(removal, bits[i], byMask);
      visit(i+1, depth+1, removal | bits[i], [...slots, i], [...pieces, ...enabled]);
    }
  }
  visit(0, 0, 0n, [], []);
  return { n: bits.length, count, multiples, visited: visited.slice(1), passed,
           first, lowerBound: rational(lowerBound, period), budget: rational(budget, period) };
}

function main() {
  const [input, maximum] = process.argv.slice(2);
  const limit = maximum === undefined ? 23 : Number(maximum);
  assert(Number.isInteger(limit) && limit >= 3 && limit <= 23);
  const seeds = JSON.parse(readFileSync(input, 'utf8')).cases;
  for (const [n, width] of [[58, 3835], [60, 15860]]) {
    const geometry = coveringAtoms(seeds.find(seed => seed.n === n), width, limit);
    for (let count = 2; count <= limit; count++) {
      console.log(JSON.stringify(enumerate(geometry, count, count)));
    }
    console.log(JSON.stringify(enumerate(geometry, 3, 2)));
  }
}
main();
