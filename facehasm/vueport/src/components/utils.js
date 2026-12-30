export function interpolate(points, y) {
  let lo = 0, hi = points.length - 1;

  while (hi - lo > 1) {
    const mid = (lo + hi) >> 1;
    if (points[mid][1] < y) lo = mid;
    else hi = mid;
  }

  const [x1, y1] = points[lo];
  const [x2, y2] = points[hi];

  return x1 + (y - y1) * (x2 - x1) / (y2 - y1);
}
export const chartColors = [
  '#38BDF8',
  '#FB7185',
  '#4ADE80',
  '#FBBF24',
  '#C084FC',
  '#2DD4BF',
  '#F472B6',
  '#A3E635',
  '#818CF8',
  '#FB923C',
];
