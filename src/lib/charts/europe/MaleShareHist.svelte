<!-- Paper Figure 3: ads open to all genders and adult ages, by the share of men they reached. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	let region = $state<'EU' | 'UK'>('EU');
	let W = $state(640);
	const H = 320;
	const m = { t: 70, r: 12, b: 38, l: 44 };

	const d = $derived(europe.hist[region]);
	const yMax = 0.3;
	const iw = $derived(W - m.l - m.r);
	const ih = H - m.t - m.b;
	const x = (v: number) => m.l + v * iw;
	const y = (v: number) => m.t + ih - (v / yMax) * ih;
	const pct = (v: number) => `${Math.round(v * 100)}%`;
</script>

<div class="toggle" role="group" aria-label="Region">
	{#each ['EU', 'UK'] as const as r (r)}
		<button aria-pressed={region === r} onclick={() => (region = r)}>
			{r === 'EU' ? 'EU (27 countries)' : 'United Kingdom'}
		</button>
	{/each}
</div>

<div class="wrap" bind:clientWidth={W}>
	<svg
		class="chart"
		width={W}
		height={H}
		role="img"
		aria-label="Histogram: {pct(
			d.majority_men
		)} of {d.ads} open-targeted {region} gambling ads reached a majority of men; platform users are {pct(
			d.users_men
		)} men."
	>
		<g class="grid">
			{#each [0.1, 0.2, 0.3] as t (t)}
				<line x1={m.l} x2={W - m.r} y1={y(t)} y2={y(t)} />
				<text x={m.l - 6} y={y(t)} dy="0.32em" text-anchor="end" class="tick">{pct(t)}</text>
			{/each}
		</g>
		{#each d.bins as b, i (i)}
			<rect
				class:men={i >= 10}
				x={x(i / 20) + 1.5}
				width={Math.max(0, iw / 20 - 3)}
				y={y(b)}
				height={y(0) - y(b)}
				style="transition: y .5s, height .5s"
			/>
		{/each}
		<line class="base" x1={m.l} x2={W - m.r} y1={y(0)} y2={y(0)} />
		{#each [0, 0.25, 0.5, 0.75, 1] as t (t)}
			<text x={x(t)} y={H - m.b + 18} text-anchor="middle" class="tick">{pct(t)}</text>
		{/each}
		<text x={m.l + iw / 2} y={H - 4} text-anchor="middle" class="axis-label">
			share of men among the accounts each ad reached →
		</text>
		<text x={m.l - 6} y={m.t - 14} text-anchor="start" class="axis-label" dx="-38">
			share of ads
		</text>

		<line class="users" x1={x(d.users_men)} x2={x(d.users_men)} y1={m.t - 30} y2={y(0)} />
		<text class="hand note-t" x={x(d.users_men) - 8} y={m.t - 34} text-anchor="end">
			users are {pct(d.users_men)} men
		</text>

		<text class="big num" x={W - m.r} y={m.t - 26} text-anchor="end">{pct(d.majority_men)}</text>
		<text class="hand note-t men-t" x={W - m.r} y={m.t - 6} text-anchor="end">
			of these ads reached mostly men
		</text>
	</svg>
</div>

<style>
	.toggle {
		margin-bottom: 0.6rem;
	}
	.wrap {
		width: 100%;
	}
	svg {
		display: block;
		overflow: visible;
	}
	rect {
		fill: var(--rule);
	}
	rect.men {
		fill: var(--neel);
	}
	.base {
		stroke: var(--ink);
		stroke-width: 1.5;
	}
	.users {
		stroke: var(--ink);
		stroke-width: 1.5;
		stroke-dasharray: 4 4;
	}
	.tick {
		font-size: 13px;
	}
	.axis-label {
		font-size: 13px;
		font-weight: 600;
		fill: var(--ink-2);
	}
	.note-t {
		font-family: var(--f-hand);
		font-size: 16px;
		fill: var(--ink);
	}
	.men-t {
		fill: var(--neel);
	}
	.big {
		font-family: var(--f-num);
		font-size: 46px;
		fill: var(--neel);
	}
</style>
