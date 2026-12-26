/**
 * A pen line with pressure. SVG strokes have one width from end to end, which is what makes drawn
 * faces look mechanical; this turns a centre line into a filled outline that swells and tapers.
 *
 * `d` is an open path in absolute M, L, Q and C commands. `width` is the full width of the line, and
 * `press` is the pressure along it: factors of `width`, spread evenly from start to end.
 *   pen('M0 0 Q5 -4 10 0', 1.6)                  thin, full, thin
 *   pen('M0 0 Q5 -4 10 0', 1.6, [0.4, 1, 1.8])   pressed into a dot at the end
 */
type Point = [number, number];

/** Points along the path, `n` per curve, with straight lines kept as they are. */
function trace(d: string, n: number): Point[] {
	const tokens = d.match(/[MLQC]|-?\d*\.?\d+/g) ?? [];
	const out: Point[] = [];
	let cmd = '';
	let i = 0;
	const point = (): Point => [Number(tokens[i++]), Number(tokens[i++])];
	while (i < tokens.length) {
		if (/[MLQC]/.test(tokens[i])) cmd = tokens[i++];
		if (cmd === 'M' || cmd === 'L') {
			out.push(point());
			continue;
		}
		const p = [out[out.length - 1], point(), point()];
		if (cmd === 'C') p.push(point());
		for (let k = 1; k <= n; k++) {
			// de Casteljau: halve towards the point at t, one level at a time
			let q = p;
			while (q.length > 1) {
				q = q
					.slice(1)
					.map((b, j) => [
						q[j][0] + ((b[0] - q[j][0]) * k) / n,
						q[j][1] + ((b[1] - q[j][1]) * k) / n
					]);
			}
			out.push(q[0]);
		}
	}
	return out;
}

const r = (v: number) => String(Math.round(v * 100) / 100);

export function pen(d: string, width: number, press = [0.35, 1, 0.35], detail = 6): string {
	const pts = trace(d, detail);
	const run = [0];
	for (let i = 1; i < pts.length; i++) {
		run.push(run[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
	}
	const total = run[run.length - 1] || 1;
	const half = (i: number) => {
		const at = (run[i] / total) * (press.length - 1);
		const k = Math.min(Math.floor(at), press.length - 2);
		return ((press[k] + (press[k + 1] - press[k]) * (at - k)) * width) / 2;
	};
	const left: Point[] = [];
	const right: Point[] = [];
	pts.forEach(([x, y], i) => {
		const a = pts[Math.max(0, i - 1)];
		const b = pts[Math.min(pts.length - 1, i + 1)];
		const len = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
		const nx = (-(b[1] - a[1]) / len) * half(i);
		const ny = ((b[0] - a[0]) / len) * half(i);
		left.push([x + nx, y + ny]);
		right.push([x - nx, y - ny]);
	});
	right.reverse();
	// Through the midpoints of the outline, so the samples do not show; round caps at both ends.
	const smooth = (side: Point[]) =>
		side
			.slice(1)
			.map((p, i) => {
				const next = side[i + 2];
				return next
					? `Q${r(p[0])} ${r(p[1])} ${r((p[0] + next[0]) / 2)} ${r((p[1] + next[1]) / 2)}`
					: `L${r(p[0])} ${r(p[1])}`;
			})
			.join('');
	const cap = (i: number, to: Point) =>
		`A${r(half(i))} ${r(half(i))} 0 0 0 ${r(to[0])} ${r(to[1])}`;
	return `M${r(left[0][0])} ${r(left[0][1])}${smooth(left)}${cap(pts.length - 1, right[0])}${smooth(right)}${cap(0, left[0])}Z`;
}
