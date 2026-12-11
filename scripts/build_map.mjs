// Projects the EU and the UK from Natural Earth (world-atlas, 1:50m) into SVG paths for the
// Europe story's map, so the page ships plain path strings and no geo code.
//   node scripts/build_map.mjs   ->  src/lib/data/europe_map.json
import { readFileSync, writeFileSync } from 'node:fs';
import { geoAzimuthalEqualArea, geoPath, geoCentroid } from 'd3-geo';
import { feature } from 'topojson-client';

const W = 760;
const H = 700;
const world = JSON.parse(
	readFileSync(new URL('../node_modules/world-atlas/countries-50m.json', import.meta.url))
);
const ISO = {
	'040': 'AT',
	'056': 'BE',
	100: 'BG',
	191: 'HR',
	196: 'CY',
	203: 'CZ',
	208: 'DK',
	233: 'EE',
	246: 'FI',
	250: 'FR',
	276: 'DE',
	300: 'GR',
	348: 'HU',
	372: 'IE',
	380: 'IT',
	428: 'LV',
	440: 'LT',
	442: 'LU',
	470: 'MT',
	528: 'NL',
	616: 'PL',
	620: 'PT',
	642: 'RO',
	703: 'SK',
	705: 'SI',
	724: 'ES',
	752: 'SE',
	826: 'GB'
};

// Keep only the European parts (drops French Guiana, Réunion, the Canaries, Svalbard, ...).
const inEurope = ([lon, lat]) => lon > -25 && lon < 45 && lat > 34 && lat < 71.5;
function trim(f) {
	const g = f.geometry;
	if (!g) return null;
	const polys = g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
	const kept = polys.filter((p) => inEurope(geoCentroid({ type: 'Polygon', coordinates: p })));
	if (!kept.length) return null;
	return { ...f, geometry: { type: 'MultiPolygon', coordinates: kept } };
}

const all = feature(world, world.objects.countries).features;
const ours = all
	.filter((f) => ISO[f.id])
	.map(trim)
	.filter(Boolean);
const projection = geoAzimuthalEqualArea()
	.rotate([-12, -52])
	.fitExtent(
		[
			[8, 8],
			[W - 8, H - 8]
		],
		{ type: 'FeatureCollection', features: ours.filter((f) => !['CY'].includes(ISO[f.id])) }
	)
	.clipExtent([
		[0, 0],
		[W, H]
	]);
const path = geoPath(projection).digits(1);

const countries = ours.map((f) => {
	const [cx, cy] = path.centroid(f);
	const [[x0, y0], [x1, y1]] = path.bounds(f);
	return {
		id: ISO[f.id],
		d: path(f),
		cx: Math.round(cx * 10) / 10,
		cy: Math.round(cy * 10) / 10,
		small: Math.max(x1 - x0, y1 - y0) < 14
	};
});
// Everything else in view, as one grey backdrop.
const others = all
	.filter((f) => !ISO[f.id])
	.map(trim)
	.filter(Boolean);
const land = others
	.map((f) => path(f))
	.filter(Boolean)
	.join('');

writeFileSync(
	new URL('../src/lib/data/europe_map.json', import.meta.url),
	JSON.stringify({ width: W, height: H, land, countries })
);
console.log(
	`europe_map.json: ${countries.length} countries, ${(land.length / 1024).toFixed(0)} KB backdrop`
);
