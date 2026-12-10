import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const seeds = JSON.parse(readFileSync(
  new URL('../verification/runner/tight-58-to-62.json', import.meta.url),
  'utf8',
)).cases;

function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

const lcm = (a, b) => a / gcd(a, b) * b;
const min = (a, b) => a < b ? a : b;
const max = (a, b) => a > b ? a : b;
const mod = (a, b) => ((a % b) + b) % b;
const byTime = ([a], [b]) => a < b ? -1 : a > b ? 1 : 0;

function appendInterval(intervals, left, right) {
  if (intervals.at(-1)?.[1] === left) intervals.at(-1)[1] = right;
  else intervals.push([left, right]);
}

function orderGaps(gaps, period) {
  if (gaps.length > 1 && gaps[0][0] === 0n && gaps.at(-1)[1] === period) {
    gaps.at(-1)[1] = gaps.shift()[1] + period;
  }
  gaps.sort(([a, b], [c, d]) => byTime([d - c], [b - a]));
  return gaps;
}

function prepare(seed, widthDenominator, erosionDenominator) {
  const { n, runners } = seed;
  const p = BigInt(n + 1);
  const phaseDenominator = lcm(4n * p, BigInt(widthDenominator));
  const fixedSpeeds = runners.map(([v]) => BigInt(v));
  const period = lcm(phaseDenominator * fixedSpeeds.reduce(lcm, 1n), BigInt(erosionDenominator));
  const radius = period / p;
  const width = period / BigInt(widthDenominator);
  const erosion = period / BigInt(erosionDenominator);
  const enlarged = (radius + width) / (period / phaseDenominator);
  const tracks = runners.map(([speed, phase]) => {
    const [a, b] = phase.split('/').map(BigInt);
    assert(phaseDenominator % b === 0n);
    return { speed: BigInt(speed), phase: mod(a * (phaseDenominator / b), phaseDenominator) };
  });
  const events = [];
  for (const [i, { speed, phase }] of tracks.entries()) {
    const unit = period / (phaseDenominator * speed);
    for (let k = 0n; k <= speed + 1n; k++) {
      const center = k * phaseDenominator - phase;
      const left = max(0n, (center - enlarged) * unit);
      const right = min(period, (center + enlarged) * unit);
      if (left < right) events.push([left, i, 1], [right, i, -1]);
    }
  }
  events.sort(byTime);
  const residuals = Array.from({ length: n * n }, () => []);
  const add = (i, j, a, b) => appendInterval(residuals[Math.min(i, j) * n + Math.max(i, j)], a, b);
  const active = new Set();
  let start = 0n;
  for (const [end, i, direction] of events) {
    if (start < end) {
      assert(active.size > 0);
      if (active.size === 1) {
        const [cover] = active;
        for (let other = 0; other < n; other++) {
          if (other !== cover) add(cover, other, start, end);
        }
      } else if (active.size === 2) {
        const [first, second] = active;
        add(first, second, start, end);
      }
    }
    if (direction > 0) active.add(i);
    else active.delete(i);
    start = end;
  }
  assert(start === period && active.size === 0);
  const pairs = [];
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      const gaps = orderGaps(residuals[i * n + j], period);
      assert(gaps.length > 0);
      pairs.push({ deleted: [fixedSpeeds[i], fixedSpeeds[j]], gaps, longest: gaps[0][1] - gaps[0][0] });
    }
  }
  return {
    n, p, period, radius, width, erosion, pairs, speeds: new Set(fixedSpeeds),
    phases: new Map(tracks.map(({ speed, phase }) => [speed, phase * (period / phaseDenominator)])),
  };
}

function intersection(current, lower, length, period) {
  if (!current) return [lower, lower + length];
  const [left, right] = current;
  let lifted = left + mod(lower - left, period);
  if (lifted - period + length >= left) lifted -= period;
  if (lifted > right) return null;
  return [max(left, lifted), min(right, lifted + length)];
}

// Padding is the upper bound on one fast band, in units of period times scale.
// An interval longer than padding must have a slow band spanning the two bounds.
function admitsPhase(gaps, speed, geometry, scale, padding) {
  const period = geometry.period * scale;
  const radius = geometry.radius * scale;
  let current;
  for (const [left, right] of gaps) {
    const length = (right - left) * scale;
    if (length <= padding) break;
    const span = 2n * radius - speed * (length - 2n * padding);
    if (span < 0n) return false;
    const lower = mod(-speed * (left * scale + padding) - radius, period);
    current = intersection(current, lower, span, period);
    if (!current) return false;
  }
  return true;
}

function uniformCaps(geometry, erosionDenominator) {
  const { period, p, radius, erosion, pairs, speeds } = geometry;
  let minimumLongest = period;
  let trials = 0;
  for (const { deleted, gaps, longest } of pairs) {
    minimumLongest = min(minimumLongest, longest);
    assert(longest > 2n * erosion);
    const cap = min(2n * radius / (longest - 2n * erosion), 4n * period / ((p - 4n) * longest));
    for (let slow = 1n; slow <= cap; slow++) {
      if (speeds.has(slow) && !deleted.includes(slow)) continue;
      trials++;
      assert(!admitsPhase(gaps, slow, geometry, 1n, erosion));
    }
  }
  return { fastest: (2n * BigInt(erosionDenominator) - 1n) / p, minimumLongest, trials };
}

function exposedCycles(geometry) {
  const { n, p, period, radius, width, phases } = geometry;
  const margin = 65n * width;
  const cycles = [];
  for (let i = 1n; i <= p / 2n; i++) {
    const first = 2n * i;
    const second = 2n * (p - i);
    if (phases.get(first) !== 0n || phases.get(second) !== 0n) continue;
    const sites = [];
    for (const direction of [1n, -1n]) {
      for (let k = 1n; k < 2n * p; k++) {
        if (mod(i * k, p) !== mod(direction, p)) continue;
        const time = period * k / (2n * p);
        const exposed = [...phases].every(([speed, phase]) => {
          if (speed === first || speed === second) return true;
          const value = mod(speed * time + phase, period);
          return min(value, period - value) >= radius + margin;
        });
        if (exposed) {
          sites.push([time, direction > 0n ? first : second]);
          break;
        }
      }
    }
    if (sites.length === 2) cycles.push(sites);
  }
  assert.equal(cycles.length, n === 58 ? 20 : 21);
  return cycles;
}

function cycleCapacity(speed, cycles, { width, radius, period }) {
  const events = [];
  const add = (left, right, cycle) => events.push([left, cycle, 1], [right, cycle, -1]);
  for (const [cycle, sites] of cycles.entries()) {
    for (const [time, endingSpeed] of sites) {
      assert(width % endingSpeed === 0n);
      const extent = radius + speed * (width / endingSpeed);
      const left = mod(-speed * time - extent, period);
      const right = left + 2n * extent;
      if (2n * extent >= period) add(0n, period, cycle);
      else if (right < period) add(left, right, cycle);
      else {
        add(left, period, cycle);
        add(0n, right - period, cycle);
      }
    }
  }
  events.sort((a, b) => byTime(a, b) || b[2] - a[2]);
  const coverage = Array(cycles.length).fill(0);
  let total = 0;
  let capacity = 0;
  for (const [, cycle, direction] of events) {
    if (direction > 0 && coverage[cycle]++ === 0) total++;
    if (direction < 0 && --coverage[cycle] === 0) total--;
    capacity = Math.max(capacity, total);
  }
  return capacity;
}

function excludeNonmultiples(geometry, { fastest, minimumLongest }, cycles) {
  const { p, period } = geometry;
  const caps = Array.from({ length: Number(fastest) + 1 }, (_, v) => cycleCapacity(BigInt(v), cycles, geometry));
  const lengthFactor = (p - 4n) * minimumLongest;
  const maxSlow = min(fastest, 4n * period / lengthFactor);
  let jointCapacity = 0;
  for (let slow = 1n; slow <= maxSlow; slow++) {
    if (slow % p === 0n) continue;
    const coefficient = lengthFactor * slow - 2n * period;
    const upper = coefficient > 0n ? min(fastest, 2n * period * slow / coefficient) : fastest;
    for (let fast = Number(slow + 1n); fast <= Number(upper); fast++) {
      if (fast % Number(p) === 0) continue;
      jointCapacity = Math.max(jointCapacity, caps[Number(slow)] + caps[fast]);
    }
  }
  assert(jointCapacity < cycles.length);
  return jointCapacity;
}

function foldedSlices(gaps, p, period) {
  const events = [];
  for (const [left, right] of gaps) {
    let time = p * left;
    while (time < p * right) {
      const lift = time / period;
      const start = lift * period;
      const stop = min(p * right, start + period);
      events.push([time - start, Number(lift % p), 1], [stop - start, Number(lift % p), -1]);
      time = stop;
    }
  }
  events.sort(byTime);
  const coverage = Array(Number(p)).fill(0);
  const slices = [];
  let start = 0n;
  for (const [end, lift, direction] of events) {
    if (start < end) {
      const active = coverage.flatMap((value, i) => value ? [i] : []);
      const count = active.length;
      const difference = count === 2 ? active[1] - active[0] : 0;
      if (count) slices.push([start, end, count, Math.min(difference, Number(p) - difference)]);
      start = end;
    }
    coverage[lift] += direction;
  }
  return slices;
}

function mixedResidues(geometry, pair, fastest) {
  const { p, period, radius } = geometry;
  const slices = foldedSlices(pair.gaps, p, period);
  assert(slices.reduce((sum, [left, right]) => sum + right - left, 0n) > 4n * radius);
  const residues = new Set();
  for (let difference = 1; difference <= Number(p / 2n); difference++) {
    const marked = [];
    let measure = 0n;
    for (const [left, right, count, distance] of slices) {
      if (count === 1 || (count === 2 && difference === distance)) continue;
      appendInterval(marked, left, right);
      measure += right - left;
      if (measure > 2n * radius) break;
    }
    if (measure > 2n * radius) continue;
    if (!marked.length) {
      residues.add(difference);
      continue;
    }
    orderGaps(marked, period);
    const cap = min(fastest / p, 2n * radius / (marked[0][1] - marked[0][0]));
    for (let multiple = 1n; multiple <= cap; multiple++) {
      if (admitsPhase(marked, multiple, geometry, 1n, 0n)) {
        residues.add(difference);
        break;
      }
    }
  }
  return residues;
}

function coversSamples(gaps, slow, fast, geometry) {
  const period = 2n * geometry.period;
  const radius = 2n * geometry.radius;
  const span = 2n * radius;
  const points = gaps.flatMap(([left, right]) => [2n * left, left + right, 2n * right]);
  const slowStarts = points.map(time => mod(-slow * time - radius, period));
  const fastStarts = points.map(time => mod(-fast * time - radius, period));
  for (const start of slowStarts) {
    for (const phase of [start, mod(start + span, period)]) {
      let current;
      let possible = true;
      for (const [i, lower] of slowStarts.entries()) {
        if (mod(phase - lower, period) <= span) continue;
        current = intersection(current, fastStarts[i], span, period);
        if (!current) {
          possible = false;
          break;
        }
      }
      if (possible) return true;
    }
  }
  return false;
}

function excludeMixed(geometry, fastest) {
  const { period, p, radius, pairs, speeds } = geometry;
  const inverses = new Map();
  for (let i = 1n; i < p; i++) {
    let j = 1n;
    while (i * j % p !== 1n) j++;
    inverses.set(i, Number(min(j, p - j)));
  }
  let remainingDeletions = 0;
  let testedVelocities = 0;
  let testedSamples = 0;
  const canUse = (v, { deleted }) => !speeds.has(v) || deleted.includes(v);
  for (const pair of pairs) {
    const residues = mixedResidues(geometry, pair, fastest);
    if (!residues.size) continue;
    remainingDeletions++;
    const lengthFactor = (p - 4n) * pair.longest;
    const maxSlow = min(fastest, 4n * period / lengthFactor);
    for (let slow = 1n; slow <= maxSlow; slow++) {
      if (!canUse(slow, pair)) continue;
      const slowMultiple = slow % p === 0n;
      if (!slowMultiple && !residues.has(inverses.get(slow % p))) continue;
      const start = slowMultiple ? slow + 1n : (slow / p + 1n) * p;
      const step = slowMultiple ? 1n : p;
      for (let fast = start; fast <= fastest; fast += step) {
        if (!canUse(fast, pair)) continue;
        if (slowMultiple && !residues.has(inverses.get(fast % p))) continue;
        testedVelocities++;
        if (lengthFactor * slow * fast > 2n * period * (slow + fast)) continue;
        if (!admitsPhase(pair.gaps, slow, geometry, fast, 2n * radius)) continue;
        testedSamples++;
        assert(!coversSamples(pair.gaps, slow, fast, geometry), String(pair.deleted) + ' / ' + slow + ',' + fast);
      }
    }
  }
  return { remainingDeletions, testedVelocities, testedSamples };
}

for (const [n, widthDenominator, erosionDenominator] of [[58, 3835, 125000], [60, 15860, 100000]]) {
  const seed = seeds.find(row => row.n === n);
  const geometry = prepare(seed, widthDenominator, erosionDenominator);
  const caps = uniformCaps(geometry, erosionDenominator);
  const cycles = exposedCycles(geometry);
  const jointCapacity = excludeNonmultiples(geometry, caps, cycles);
  const mixed = excludeMixed(geometry, caps.fastest);
  console.log(JSON.stringify({
    n, width: '1/' + widthDenominator, erosion: '1/' + erosionDenominator,
    deletion_pairs: geometry.pairs.length, fastest_speed_cap: Number(caps.fastest),
    largest_gap_lower_bound: caps.minimumLongest / gcd(caps.minimumLongest, geometry.period)
      + '/' + geometry.period / gcd(caps.minimumLongest, geometry.period),
    slow_speed_cap_trials: caps.trials, exposed_cycles: cycles.length,
    nonmultiple_joint_capacity: jointCapacity, mixed_deletions: mixed.remainingDeletions,
    mixed_speed_trials: mixed.testedVelocities, exact_phase_exclusions: mixed.testedSamples,
  }));
}
