<!-- Event study around each person's first ChatGPT conversation: how much they search on Google, and
     what share of it a chatbot could have served. Coefficients relative to the two weeks before adoption. -->
<script lang="ts">
	import info from '#lib/data/info.json';

	let mode = $state<'volume' | 'mix'>('volume');
	let W = $state(640);
	const H = 320;
	const m = { t: 26, r: 14, b: 40, l: 48 };
	const C = info.composition;

	type P = { t: number; y: number; lo: number; hi: number };
	const conv = (series: { t: number; b: number; se: number }[], f: (v: number) => number): P[] => {
		const pts = series.map((d) => ({
			t: d.t,
			y: f(d.b),
			lo: f(d.b - 1.96 * d.se),
			hi: f(d.b + 1.96 * d.se)
		}));
		return [...pts, { t: -1, y: 0, lo: 0, hi: 0 }].sort((a, b) => a.t - b.t);
	};
	const pctChange = (b: number) => (Math.exp(b) - 1) * 100;
	const series = $derived(
		mode === 'volume'
			? conv(info.event.log_total, pctChange)
			: conv(info.event.share_ai, (b) => b * 100)
	);
	const pooled = $derived(mode === 'volume' ? pctChange(C.volume) : C.beta * 100);
	const yr = $derived(mode === 'volume' ? [-46, 46] : [-5, 5]);
	const ticks = $derived(mode === 'volume' ? [-40, -20, 0, 20, 40] : [-4, -2, 0, 2, 4]);

	const x = (t: number) => m.l + ((t + 13.5) / 27) * (W - m.l - m.r);
	const y = $derived((v: number) => m.t + ((yr[1] - v) / (yr[1] - yr[0])) * (H - m.t - m.b));
	const line = $derived(
		series.map((p, i) => `${i ? 'L' : 'M'}${x(p.t).toFixed(1)},${y(p.y).toFixed(1)}`).join('')
	);
	const unit = $derived(mode === 'volume' ? '%' : ' pts');
	const fmt = (v: number) =>
		`${v > 0 ? '+' : v < 0 ? '−' : ''}${Math.abs(v).toFixed(mode === 'volume' ? 0 : 1)}`;
</script>

<div class="controls">
	<div class="toggle" role="group" aria-label="Measure">
		<button aria-pressed={mode === 'volume'} onclick={() => (mode = 'volume')}>
			How much they searched
		</button>
		<button aria-pressed={mode === 'mix'} onclick={() => (mode = 'mix')}>
			What they searched for
		</button>
	</div>
</div>

<div class="big ui">
	{#if mode === 'volume'}
		<span class="num">−11%</span>
		<span>
			Google searches after adopting ChatGPT, averaged over the 26 weeks that follow (p = {C.p_volume})
		</span>
	{:else}
		<span class="num">−0.4 pts</span>
		<span>
			change in the share of searches a chatbot could have served, from {(
				C.pre_share * 100
			).toFixed(1)}% before (p = {C.p})
		</span>
	{/if}
</div>

<div class="es" bind:clientWidth={W}>
	<svg
		class="chart"
		width={W}
		height={H}
		role="img"
		aria-label={mode === 'volume'
			? 'Google search volume before and after adopting ChatGPT: a modest decline of about 11 percent on average after adoption, with wide uncertainty.'
			: 'Share of chatbot-servable Google searches before and after adopting ChatGPT: flat, within half a percentage point.'}
	>
		<rect x={x(-0.5)} y={m.t} width={x(13.5) - x(-0.5)} height={H - m.t - m.b} class="after" />
		<g class="grid">
			{#each ticks as t (t)}
				<line x1={m.l} x2={W - m.r} y1={y(t)} y2={y(t)} class:zero={t === 0} />
				<text x={m.l - 6} y={y(t)} dy="0.32em" text-anchor="end">{fmt(t)}{unit}</text>
			{/each}
		</g>
		{#each series as p (p.t)}
			<line
				x1={x(p.t)}
				x2={x(p.t)}
				y1={y(Math.min(p.hi, yr[1]))}
				y2={y(Math.max(p.lo, yr[0]))}
				class="ci"
			/>
		{/each}
		<path d={line} class="ln" />
		{#each series as p (p.t)}
			<circle cx={x(p.t)} cy={y(p.y)} r={p.t === -1 ? 4 : 3.6} class:ref={p.t === -1} />
		{/each}
		<line x1={x(-0.5)} x2={x(13.5)} y1={y(pooled)} y2={y(pooled)} class="pooled" />
		<text
			x={x(13.3)}
			y={y(pooled) + (mode === 'volume' ? -12 : -10)}
			text-anchor="end"
			class="hand lab halo"
		>
			average after: {fmt(pooled)}{unit}
		</text>
		<line x1={x(-0.5)} x2={x(-0.5)} y1={m.t - 6} y2={H - m.b} class="adopt" />
		<text x={x(-0.5) + 6} y={m.t + 4} class="hand lab">first ChatGPT conversation</text>
		{#each [-12, -8, -4, 0, 4, 8, 12] as t (t)}
			<text x={x(t)} y={H - m.b + 18} text-anchor="middle" class="tick">
				{t === 0 ? '0' : `${t > 0 ? '+' : '−'}${Math.abs(t * 2)}`}
			</text>
		{/each}
		<text x={(W + m.l) / 2} y={H - 4} text-anchor="middle" class="tick">weeks from adoption</text>
	</svg>
</div>
<p class="fig-note">
	{info.event.adopters} adopters followed from 26 weeks before to 26 weeks after their first ChatGPT conversation,
	in two-week steps, with person and calendar fixed effects. Each point is relative to the two weeks just
	before adoption (hollow); lines are 95% intervals. “Chatbot-servable” means explanations and guidance.
	No pre-trend (p = {C.pretrend_p}).
</p>

<style>
	.controls {
		margin-bottom: 0.8rem;
	}
	.big {
		display: flex;
		align-items: baseline;
		gap: 0.8rem;
		margin: 0 0 0.6rem;
		font-size: 1.05rem;
		font-weight: 500;
		color: var(--ink-2);
		line-height: 1.3;
	}
	.big .num {
		font-size: 2.6rem;
		color: var(--neel);
		flex: none;
	}
	svg {
		display: block;
		overflow: visible;
	}
	.after {
		fill: color-mix(in oklab, var(--neel) 6%, transparent);
	}
	.grid line {
		stroke: var(--rule);
	}
	.grid line.zero {
		stroke: var(--ink-3);
	}
	.grid text,
	.tick {
		font-size: 13px;
	}
	.ci {
		stroke: color-mix(in oklab, var(--neel) 45%, transparent);
		stroke-width: 2;
	}
	.ln {
		fill: none;
		stroke: var(--neel);
		stroke-width: 1.5;
		opacity: 0.6;
	}
	circle {
		fill: var(--neel);
	}
	circle.ref {
		fill: var(--card);
		stroke: var(--neel);
		stroke-width: 2;
	}
	.pooled {
		stroke: var(--sindoor);
		stroke-width: 2.5;
		stroke-dasharray: 6 4;
	}
	.adopt {
		stroke: var(--ink);
		stroke-width: 1.5;
	}
	.lab {
		font-size: 14.5px;
		font-weight: 650;
		fill: var(--ink);
	}
	.halo {
		paint-order: stroke;
		stroke: var(--bg);
		stroke-width: 4px;
		stroke-linejoin: round;
	}
</style>
