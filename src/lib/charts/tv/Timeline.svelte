<!--
	Monthly CNN broadcasts with prediction-market odds on screen. `step` comes from the scrollytelling:
	0 the early years, 1 ads versus news graphics, 2 the 2026 climb, 3 all odds graphics for context.
-->
<script lang="ts">
	import tv from '#lib/data/tv.json';

	let { step = 0 }: { step?: number } = $props();

	const months = tv.months;
	let W = $state(640);
	const narrow = $derived(W < 520);
	let H = $state(440);
	const m = { t: 56, r: 16, b: 40, l: 44 };
	const iw = $derived(W - m.l - m.r);
	const ih = $derived(H - m.t - m.b);
	const bw = $derived(iw / months.length);
	const x = (i: number) => m.l + i * bw;

	const pctMax = $derived(step === 3 ? 55 : 32);
	const frameMax = 360;
	const yP = (v: number) => m.t + ih - (v / pctMax) * ih;
	const yF = (v: number) => m.t + ih - (v / frameMax) * ih;
	const mode = $derived(step === 1 ? 'frames' : 'pct');

	const idx = (k: string) => months.findIndex((d) => d.month === k);
	const dec25 = idx('2025-12');
	const oct26 = idx('2026-10');
	const nov26 = idx('2026-11');
	const years = ['2023', '2024', '2025', '2026'];

	const anyPath = $derived(
		months
			.map((d, i) => `${i ? 'L' : 'M'}${(x(i) + bw / 2).toFixed(1)},${yP(d.any_pct).toFixed(1)}`)
			.join(' ')
	);
	const ticks = $derived(
		mode === 'pct' ? (step === 3 ? [0, 10, 20, 30, 40, 50] : [0, 10, 20, 30]) : [0, 100, 200, 300]
	);
	const dim = (i: number) => (step === 0 ? i >= dec25 : step === 2 ? i < dec25 : false);
</script>

<div class="tl" bind:clientWidth={W} bind:clientHeight={H}>
	<svg
		class="chart"
		width={W}
		height={H}
		viewBox={`0 0 ${W} ${H}`}
		role="img"
		aria-label={mode === 'frames'
			? 'Monthly frames naming prediction markets, grouped by commercial placements and editorial news graphics.'
			: 'Share of CNN broadcasts per month showing a named prediction market, January 2023 to November 2026. It stays near or under 4 percent until late 2025, then climbs to 16 percent in October 2026 and 30 percent in early November.'}
	>
		<text x={m.l - 36} y={20} class="ylab">
			{mode === 'pct'
				? narrow
					? 'broadcasts naming a prediction market'
					: 'share of broadcasts showing a named prediction market'
				: narrow
					? 'frames naming a market, by placement'
					: 'frames naming a prediction market, by where they appear'}
		</text>
		<g class="grid">
			{#each ticks as t (t)}
				{@const yy = mode === 'pct' ? yP(t) : yF(t)}
				<line x1={m.l} x2={W - m.r} y1={yy} y2={yy} />
				<text x={m.l - 6} y={yy} dy="0.32em" text-anchor="end">{t}{mode === 'pct' ? '%' : ''}</text>
			{/each}
		</g>

		{#each months as d, i (d.month)}
			{#if mode === 'pct'}
				<rect
					x={x(i) + 1}
					width={Math.max(1, bw - 2)}
					y={yP(d.named_pct)}
					height={yP(0) - yP(d.named_pct)}
					class="bar"
					class:dim={dim(i)}
					class:partial={d.month === '2026-11'}
				/>
			{:else}
				{@const c = yF(0) - yF(d.commercial)}
				{@const e = yF(0) - yF(d.editorial)}
				<rect x={x(i) + 1} width={Math.max(1, bw - 2)} y={yF(d.commercial)} height={c} class="ad" />
				<rect
					x={x(i) + 1}
					width={Math.max(1, bw - 2)}
					y={yF(d.commercial) - e}
					height={e}
					class="news"
				/>
			{/if}
		{/each}

		{#if step === 3}
			<path d={anyPath} class="any" />
			<text
				x={x(oct26) - 6}
				y={yP(months[oct26].any_pct) - 10}
				text-anchor="end"
				class="hand note any-t"
			>
				any betting odds on screen
			</text>
		{/if}

		<line x1={m.l} x2={W - m.r} y1={m.t + ih} y2={m.t + ih} class="base" />
		{#each years as yv (yv)}
			{@const i = idx(`${yv}-01`)}
			<line x1={x(i)} x2={x(i)} y1={m.t + ih} y2={m.t + ih + 6} class="base" />
			<text x={x(i) + 2} y={m.t + ih + 22} class="tick">{yv}</text>
		{/each}

		{#if step === 0}
			{#if narrow}
				<text x={m.l + 6} y={yP(14)} class="hand note">
					at most about 4% <tspan x={m.l + 6} dy="1.15em">of broadcasts a month</tspan>
				</text>
			{:else}
				<text x={x(12)} y={yP(9)} class="hand note">at most about 4% of broadcasts a month</text>
			{/if}
		{:else if step === 1}
			<line x1={x(dec25) + bw / 2} x2={x(dec25) + bw / 2} y1={yF(110)} y2={yF(200)} class="lead" />
			{#if narrow}
				<text x={x(dec25) - 4} y={yF(250)} text-anchor="end" class="hand note">
					Dec 2025: odds move <tspan x={x(dec25) - 4} dy="1.15em">into CNN’s own graphics</tspan>
				</text>
			{:else}
				<text x={x(dec25) - 4} y={yF(212)} text-anchor="end" class="hand note">
					Dec 2025: odds move into CNN’s own graphics
				</text>
			{/if}
			<g transform="translate({m.l + 6},{m.t - 4})" class="key">
				<rect width="11" height="11" class="news" y="-9" /><text x="16">news graphics</text>
				<rect width="11" height="11" class="ad" x="120" y="-9" /><text x="136">ads</text>
			</g>
		{:else if step === 2}
			<text
				x={x(oct26) + bw / 2}
				y={yP(months[oct26].named_pct) - 8}
				text-anchor="end"
				class="num big"
			>
				16%
			</text>
			<text
				x={x(oct26) - 34}
				y={yP(months[oct26].named_pct) + 14}
				text-anchor="end"
				class="hand note"
			>
				Oct 2026
			</text>
			<text x={x(nov26) + bw} y={yP(months[nov26].named_pct) - 8} text-anchor="end" class="num big">
				30%
			</text>
			<text
				x={x(nov26) + bw}
				y={yP(months[nov26].named_pct) - 40}
				text-anchor="end"
				class="hand note"
			>
				first half of Nov, the midterms
			</text>
		{/if}
	</svg>
</div>

<style>
	.tl {
		width: 100%;
		height: min(70svh, 520px);
	}
	@media (max-width: 60rem) {
		.tl {
			height: min(40svh, 290px);
		}
	}
	svg {
		display: block;
		max-width: 100%;
		overflow: hidden;
	}
	.ylab {
		font-size: 13px;
		font-weight: 600;
	}
	.grid text,
	.tick {
		font-size: 13px;
	}
	.base {
		stroke: var(--ink);
		stroke-width: 1.5;
	}
	.bar {
		fill: var(--hot);
		transition:
			y 0.5s,
			height 0.5s,
			opacity 0.4s;
	}
	.bar.dim {
		opacity: 0.25;
	}
	.bar.partial {
		fill: color-mix(in oklab, var(--hot) 60%, var(--card));
		stroke: var(--hot);
		stroke-dasharray: 3 2;
	}
	.ad {
		fill: var(--warm);
	}
	.news {
		fill: var(--hot);
	}
	.any {
		fill: none;
		stroke: var(--ink);
		stroke-width: 2.2;
		stroke-dasharray: 5 3;
	}
	.note {
		font-family: var(--f-hand);
		font-size: 16px;
		fill: var(--ink);
	}
	.any-t {
		fill: var(--ink-2);
	}
	.big {
		font-family: var(--f-num);
		font-size: 30px;
		fill: var(--hot);
	}
	.lead {
		stroke: var(--ink);
		stroke-width: 1.2;
	}
	.key text {
		font-size: 13px;
		fill: var(--ink-2);
	}
</style>
