// Small DOM helpers used across stories.

/** Adds the class "in" once the element scrolls into view (pairs with .reveal in global.css). */
export function reveal(node: HTMLElement, opts: { threshold?: number; delay?: number } = {}) {
	node.classList.add('reveal');
	if (opts.delay) node.style.transitionDelay = `${opts.delay}ms`;
	const io = new IntersectionObserver(
		(entries) => {
			for (const e of entries) {
				if (e.isIntersecting) {
					node.classList.add('in');
					io.disconnect();
				}
			}
		},
		{ threshold: opts.threshold ?? 0.15 }
	);
	io.observe(node);
	return { destroy: () => io.disconnect() };
}

/** Calls back once with true when the element first becomes visible. Used to start chart animations. */
export function onVisible(node: HTMLElement, cb: (seen: boolean) => void) {
	const io = new IntersectionObserver(
		(entries) => {
			if (entries.some((e) => e.isIntersecting)) {
				cb(true);
				io.disconnect();
			}
		},
		{ threshold: 0.25 }
	);
	io.observe(node);
	return { destroy: () => io.disconnect() };
}

/** Tracks an element's content width, for responsive SVG charts. */
export function width(node: HTMLElement, cb: (w: number) => void) {
	const ro = new ResizeObserver(([e]) => cb(Math.round(e.contentRect.width)));
	ro.observe(node);
	return { destroy: () => ro.disconnect() };
}

export const fmt = {
	int: (n: number) => n.toLocaleString('en-GB'),
	pct: (x: number, d = 0) => `${(x * 100).toFixed(d)}%`,
	m: (n: number) => `${(n / 1e6).toFixed(n >= 1e8 ? 0 : 1)}M`
};
