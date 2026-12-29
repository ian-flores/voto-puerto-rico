// One continuous scale for the island, independent of party and election year.
// The legend, the web map and the film end cards all use these stops.
const stops = [
  [50, 38, 37, 35],
  [61, 93, 86, 78],
  [71, 148, 134, 114],
  [82.5, 197, 180, 153],
  [100, 234, 225, 205],
];

function rgb(channels) {
  return "rgb(" + channels.join(",") + ")";
}

export function shareColor(value) {
  const hi = stops.findIndex((stop, i) => i && value <= stop[0]);
  if (hi < 0) return rgb(stops.at(-1).slice(1));
  const a = stops[hi - 1];
  const b = stops[hi];
  const t = Math.max(0, (value - a[0]) / (b[0] - a[0]));
  return rgb([1, 2, 3].map((i) => Math.round(a[i] + (b[i] - a[i]) * t)));
}

export const shareLegend = stops
  .map(([value, ...channels]) => rgb(channels) + " " + (value - 50) * 2 + "%")
  .join(", ");
