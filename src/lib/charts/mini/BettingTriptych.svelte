<!-- Three small charts, one per act, drawn from each study's data. -->
<script lang="ts">
	import india from '#lib/data/india_derived.json';
	import europe from '#lib/data/europe.json';
	import tv from '#lib/data/tv.json';

	const W = 200;
	const H = 92;

	const series = india.series as [string, number][];
	const iMax = Math.max(...series.map((d) => d[1]));
	const bw = W / series.length;

	const bins = europe.hist.EU.bins as number[];
	const eMax = Math.max(...bins);
	const users = europe.hist.EU.users_men;

	const months = tv.months.filter((m) => m.month < '2026-11');
	const tMax = 20;
	const tvPath = months
		.map(
			(m, i) =>
				`${i ? 'L' : 'M'}${((i / (months.length - 1)) * W).toFixed(1)},${(H - (m.named_pct / tMax) * (H - 6)).toFixed(1)}`
		)
		.join(' ');
</script>

<div class="trip" aria-hidden="true">
	<figure>
		<svg viewBox="0 0 {W} {H}">
			{#each series as d, i (d[0])}
				<rect
					x={i * bw + 1}
					width={bw - 2}
					y={H - (d[1] / iMax) * (H - 4)}
					height={(d[1] / iMax) * (H - 4)}
				/>
			{/each}
		</svg>
		<figcaption><b>India</b> new betting ads a month, 2024–25</figcaption>
	</figure>
	<figure>
		<svg viewBox="0 0 {W} {H}">
			{#each bins as b, i (i)}
				<rect
					class:men={i >= 10}
					x={i * (W / 20) + 1}
					width={W / 20 - 2}
					y={H - (b / eMax) * (H - 4)}
					height={(b / eMax) * (H - 4)}
				/>
			{/each}
			<line x1={users * W} x2={users * W} y1="0" y2={H} />
		</svg>
		<figcaption><b>Europe</b> open-targeted ads, by share of men reached</figcaption>
	</figure>
	<figure>
		<svg viewBox="0 0 {W} {H}">
			<path d="{tvPath} L{W},{H} L0,{H} Z" class="area" />
			<path d={tvPath} class="line" />
		</svg>
		<figcaption><b>US TV</b> CNN broadcasts showing market odds, 2023–26</figcaption>
	</figure>
</div>

<style>
	.trip {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 1rem;
	}
	svg {
		display: block;
		width: 100%;
		height: auto;
		overflow: visible;
		border-bottom: 1.5px solid var(--ink);
	}
	rect {
		fill: color-mix(in oklab, var(--sindoor) 82%, var(--paper));
	}
	rect.men {
		fill: var(--neel);
	}
	figure:nth-child(2) rect:not(.men) {
		fill: var(--rule);
	}
	line {
		stroke: var(--ink);
		stroke-dasharray: 3 3;
		stroke-width: 1.2;
	}
	.area {
		fill: color-mix(in oklab, var(--sindoor) 22%, transparent);
	}
	.line {
		fill: none;
		stroke: var(--sindoor);
		stroke-width: 2;
		stroke-linejoin: round;
	}
	figcaption {
		font-family: var(--f-ui);
		font-size: 0.8rem;
		line-height: 1.2;
		color: var(--ink-2);
		margin-top: 0.35rem;
	}
	figcaption b {
		color: var(--ink);
		font-weight: 700;
	}
</style>
