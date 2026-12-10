import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const certificate = JSON.parse(readFileSync(
  new URL('../verification/ordered-nine-ten-65-analytic.json', import.meta.url),
  'utf8',
));
const cutoff = 65;
const probeDenominator = 100000;
const coefficientScale = 10n ** 42n;
const extreme = 5000;
assert.equal(certificate.cutoff, cutoff);
assert.equal(certificate.probe_denominator, probeDenominator);
assert.equal(BigInt(certificate.coefficient_scale), coefficientScale);
assert.deepEqual(certificate.strips.map(strip => strip.degree), [9, 10]);

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
}

function q(numerator, denominator = 1n) {
  assert(denominator > 0);
  const divisor = gcd(BigInt(numerator), BigInt(denominator));
  return [BigInt(numerator) / divisor, BigInt(denominator) / divisor];
}

const add = ([a, b], [c, d]) => q(a * d + b * c, b * d);
const negate = ([a, b]) => [-a, b];
const subtract = (a, b) => add(a, negate(b));
const multiply = ([a, b], [c, d]) => q(a * c, b * d);
const divide = ([a, b], [c, d]) => q(a * d, b * c);
const power = ([a, b], degree) => q(a ** BigInt(degree), b ** BigInt(degree));
const less = (a, b) => subtract(a, b)[0] < 0n;
const abs = (a) => a[0] < 0n ? negate(a) : a;
const midpoint = (a, b) => divide(add(a, b), q(2));
const format = ([a, b]) => a + '/' + b;
const factorial = [1n];
for (let i = 1; i <= 10; i++) factorial[i] = factorial[i - 1] * BigInt(i);

function convolution(a, b, zero, combine, accumulate) {
  const product = Array(a.length + b.length - 1).fill(zero);
  for (const [i, x] of a.entries()) {
    for (const [j, y] of b.entries()) {
      product[i + j] = accumulate(product[i + j], combine(x, y));
    }
  }
  return product;
}

const rationalProduct = (a, b) => convolution(a, b, q(0), multiply, add);
const integerProduct = (a, b) => convolution(a, b, 0n, (x, y) => x * y, (x, y) => x + y);

function centeredPole(blocks, rho) {
  let elementary = [q(1)];
  for (let i = 1; i <= blocks; i++) {
    elementary = rationalProduct(elementary, [q(i), q(1)]);
  }
  const shift = multiply(q(blocks + 1, 2), add(q(1), rho));
  const centered = Array(blocks + 1).fill(q(0));
  let rising = [q(1)];
  for (let i = 0; i <= blocks; i++) {
    if (i > 0) rising = rationalProduct(rising, [subtract(q(i), shift), q(1)]);
    const weight = multiply(elementary[i], power(rho, blocks - i));
    for (const [k, coefficient] of rising.entries()) {
      centered[k] = add(centered[k], multiply(weight, coefficient));
    }
  }
  return centered.reverse();
}

let rho = q(0);
for (let i = 0; i < 37; i++) {
  rho = add(rho, q(2n, BigInt(2 * i + 1) * 3n ** BigInt(2 * i + 1)));
}
const rhoError = q(1n, 3n ** 75n);
const centeredError = q(1n, 10n ** 12n);
assert(less(q(69, 100), rho) && less(add(rho, rhoError), q(7, 10)));
assert(less(multiply(q(10n ** 20n), rhoError), centeredError));

const base = subtract(q(cutoff), q(17, 20));
const geometric = divide(q(7, 10), base);
const gap = subtract(q(1), geometric);
const smallMean = multiply(q(69, 100 * (cutoff + 1)), gap);
const largeMean = divide(geometric, power(gap, 2));
const largeSecondMoment = divide(multiply(geometric, add(q(1), geometric)), power(gap, 3));
const epsilon = q(1n, 10n ** 9n);
const poleError = q(1n, 10n ** 10n);
const topMultiplier = q(251, 250);
assert(less(multiply(q(5, 2), power(q(7, 62), 11)), poleError));
assert(less(q(1, 2), power(subtract(q(1), q(7, 5 * (cutoff + 1))), 9)));
const rareTailError = q(BigInt(2 * cutoff + 9 * 51), BigInt(cutoff) * 2n ** 50n);
assert(less(add(poleError, add(rareTailError, centeredError)), epsilon));

// Each term is coefficient times u^uDegree z_k^zDegree t^tDegree.
function coefficientBounds(degree) {
  return Array.from({ length: degree + 1 }, (_, k) => {
    if (k === degree) return { lower: [], upper: [[topMultiplier, 0, k, 0]] };
    const pole = centeredPole(k, rho);
    assert.deepEqual(pole[0], q(1));
    if (k > 0) assert.deepEqual(pole[1], q(0));
    const lower = [[negate(epsilon), 0, k, 0]];
    const upper = [[epsilon, 0, k, 0]];
    for (const [i, coefficient] of pole.entries()) {
      if (coefficient[0] === 0n) continue;
      const common = divide(coefficient, power(base, i));
      lower.push([common, i, k - i, i]);
      upper.push([common, i, k - i, i]);
      if (k > i) {
        const derivative = divide(multiply(common, q(-k * (k - i))), base);
        lower.push([multiply(derivative, largeMean), i + 1, k - i - 1, i + 2]);
        upper.push([multiply(derivative, smallMean), i + 1, k - i - 1, i + 2]);
      }
    }
    if (k >= 2) {
      const curvature = divide(q(k * (k - 1), 2), power(base, 2));
      upper.push([multiply(curvature, multiply(q(k), largeSecondMoment)), 2, k - 2, 3]);
      upper.push([multiply(curvature, multiply(q(k * (k - 1)), power(largeMean, 2))), 2, k - 2, 4]);
    }
    return { lower, upper };
  });
}

function linearPowers(lower, upper, degree) {
  const result = [[1n]];
  for (let i = 1; i <= degree; i++) {
    result.push(integerProduct(result[i - 1], [lower, upper]));
  }
  return result;
}

function endpoints([a, b], [c, d]) {
  const denominator = b * d / gcd(b, d);
  return [a * (denominator / b), c * (denominator / d), denominator];
}

function floorDivision(numerator, denominator) {
  return numerator >= 0n
    ? numerator / denominator
    : -((-numerator + denominator - 1n) / denominator);
}

function checkProbes(bounds, u, t, probes) {
  const degree = bounds.length - 1;
  const [u0, u1, uDenominator] = endpoints(...u);
  const [t0, t1, tDenominator] = endpoints(...t);
  const homogenizer = linearPowers(1n, 1n, degree);
  const uPowers = linearPowers(u0, u1, degree);
  const tPowers = linearPowers(t0, t1, degree);
  const tColumns = tPowers.map((p, i) => integerProduct(p, homogenizer[degree - i]));
  const zPowers = bounds.map((_, k) => linearPowers(
    uDenominator + BigInt(2 - k) * u0,
    uDenominator + BigInt(2 - k) * u1,
    degree,
  ));
  const uRows = new Map();
  let minimum;
  assert.equal(probes.length, degree - 2);
  for (const [i, probe] of probes.entries()) {
    assert(Number.isSafeInteger(probe) && (probes[i - 1] ?? 0) < probe);
    assert(probe < extreme * probeDenominator);
    const table = bounds.map(() => Array(degree + 1).fill(0n));
    for (const [k, bound] of bounds.entries()) {
      const sign = (k + i) % 2 === 0 ? -1 : 1;
      const factor = multiply(q(sign, factorial[k]), power(q(probe, probeDenominator), k));
      for (const [coefficient, a, b, e] of sign > 0 ? bound.lower : bound.upper) {
        const key = [k, a, b].join(',');
        if (!uRows.has(key)) {
          uRows.set(key, integerProduct(integerProduct(uPowers[a], zPowers[k][b]), homogenizer[degree - a - b]));
        }
        const [numerator, denominator] = multiply(factor, coefficient);
        const scaled = numerator * coefficientScale;
        const divisor = denominator * uDenominator ** BigInt(a + b) * tDenominator ** BigInt(e);
        for (const [r, x] of uRows.get(key).entries()) {
          for (const [s, y] of tColumns[e].entries()) {
            if (x && y) table[r][s] += floorDivision(scaled * x * y, divisor);
          }
        }
      }
    }
    for (const cell of table.flat()) {
      assert(cell > 0n);
      if (minimum === undefined || cell < minimum) minimum = cell;
    }
  }
  return minimum;
}

function checkExtreme(degree, [lower, upper]) {
  const edge = q(2, 3);
  const z = (k, u) => add(q(1), multiply(q(2 - k), u));
  const upperFactor = add(q(1), epsilon);
  const lowerFactor = q(7, 8);
  for (let k = 1; k <= degree; k++) {
    const zeroBound = multiply(q(factorial[k]), power(q(7, 5), k + 1));
    if (k === degree) {
      assert(less(zeroBound, power(q(5 * (degree + 1), 6), degree)));
      continue;
    }
    assert(less(zeroBound, power(q(cutoff), k)));
    assert(less(multiply(topMultiplier, power(add(q(9), q(17 * (k + 1), 20)), k)), power(q(cutoff), k)));
    const pole = centeredPole(k, rho);
    let debit = add(epsilon, multiply(q(k * k, cutoff), largeMean));
    for (let i = 2; i <= k; i++) {
      debit = add(debit, divide(add(abs(pole[i]), centeredError), power(q(cutoff), i)));
    }
    assert(less(lowerFactor, subtract(q(1), debit)));
  }
  const last = power(z(degree, lower), degree);
  const penultimate = power(z(degree - 1, lower), degree - 1);
  const third = power(z(degree - 2, lower), degree - 2);
  const ratio = multiply(
    q(degree - 1, degree),
    divide(multiply(multiply(multiply(upperFactor, topMultiplier), third), last),
      power(multiply(lowerFactor, penultimate), 2)),
  );
  assert(less(ratio, multiply(edge, subtract(q(1), edge))));
  const far = multiply(multiply(edge, q(degree)),
    divide(multiply(lowerFactor, penultimate), multiply(topMultiplier, last)));
  assert(less(q(extreme), far));
  const leadDegree = degree - 3;
  const lead = multiply(q(extreme, factorial[leadDegree]),
    multiply(lowerFactor, power(z(leadDegree, upper), leadDegree)));
  let tail = q(0);
  for (let k = leadDegree - 1; k >= 0; k -= 2) {
    const maximum = less(z(k, lower), z(k, upper)) ? z(k, upper) : z(k, lower);
    const denominator = factorial[k] * BigInt(extreme) ** BigInt(leadDegree - 1 - k);
    tail = add(tail, divide(multiply(upperFactor, power(maximum, k)), q(denominator)));
  }
  assert(less(tail, lead));
}

for (const { degree, charts } of certificate.strips) {
  const bounds = coefficientBounds(degree);
  const originalU = [divide(base, add(q((degree - 1) * cutoff), q(31, 20))), q(1, degree - 2)];
  const leaves = new Map(charts.map(chart => [chart.path, chart]));
  assert.equal(charts.length, leaves.size);
  function visit(path, u, t) {
    const cell = leaves.get(path);
    if (cell) {
      leaves.delete(path);
      assert.deepEqual(u.map(format), cell.u);
      assert.deepEqual(t.map(format), cell.t);
      const margin = checkProbes(bounds, u, t, cell.probes_1e5);
      assert.equal(String(margin), cell.lower_integer_1e42);
      return;
    }
    assert(charts.some(chart => chart.path.startsWith(path) && chart.path !== path));
    if (path.length % 3 === 2) {
      const middle = midpoint(...t);
      visit(path + '0', u, [t[0], middle]);
      visit(path + '1', u, [middle, t[1]]);
    } else {
      const middle = midpoint(...u);
      visit(path + '0', [u[0], middle], t);
      visit(path + '1', [middle, u[1]], t);
    }
  }
  visit('', originalU, [q(0), q(1)]);
  assert.equal(leaves.size, 0);
  checkExtreme(degree, originalU);
  console.log(JSON.stringify({ degree, cutoff, certified_charts: charts.length, extreme }));
}
