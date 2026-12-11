<!-- Paper Figure 5: reach relative to users by age band. NL and UK against every other market. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	const { ages, curves } = europe.age_curves;
	const others = Object.entries(curves).filter(([k]) => !['NL', 'GB', 'pooled'].includes(k));
	let W = $state(620);
	const H = 320;
	// Short end labels on phones, and ample right margin on desktop so "Netherlands (24+ rule)" never clips.
	const narrow = $derived(W < 500);
	const m = $derived({ t: 22, r: narrow ? 72 : 154, b: 34, l: 40 });
	const iw = $derived(W - m.l - m.r);
	const ih = $derived(H - m.t - m.b);
	const yMax = 1.6;
	const x = (i: number) => m.l + (i / (ages.length - 1)) * iw;
	const y = (v: number) => m.t + ih - (v / yMax) * ih;
	const path = (vs: number[]) =>
		vs.map((v, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(' ');
</script>

<div bind:clientWidth={W}>
	<svg
		class="chart"
		width={W}
		height={H}
		role="img"
		aria-label="Among 18 to 24 year olds the Netherlands reaches 0.19 and the UK 0.26 of their share of users; both rise above other markets between 25 and 44."
	>
		<g class="grid">
			{#each [0, 0.5, 1, 1.5] as t (t)}
				<line x1={m.l} x2={m.l + iw} y1={y(t)} y2={y(t)} class:parity={t === 1} />
				<text x={m.l - 6} y={y(t)} dy="0.32em" text-anchor="end">{t}</text>
			{/each}
		</g>
		{#each ages as a, i (a)}
			<text x={x(i)} y={H - 10} text-anchor="middle" class="tick">{a.replace('-', '–')}</text>
		{/each}
		{#each others as [k, vs] (k)}
			<path d={path(vs)} class="other" />
		{/each}
		<path d={path(curves.pooled)} class="pooled" />
		<path d={path(curves.GB)} class="gb" />
		<path d={path(curves.NL)} class="nl" />
		{#each [['NL', curves.NL], ['GB', curves.GB]] as [k, vs] (k)}
			<circle cx={x(0)} cy={y((vs as number[])[0])} r="5" class={k === 'NL' ? 'nl-d' : 'gb-d'} />
			<text
				x={x(0) + (k === 'NL' ? 9 : -4)}
				y={y((vs as number[])[0])}
				dy={k === 'NL' ? '1.25em' : '-0.75em'}
				text-anchor="start"
				class="val num halo"
			>
				{(vs as number[])[0].toFixed(2)}
			</text>
		{/each}
		<text x={x(5) + 8} y={y(curves.NL[5])} dy="0.3em" class="lab nl-t">
			{narrow ? 'NL (24+)' : 'Netherlands (24+ rule)'}
		</text>
		<text x={x(5) + 8} y={y(curves.GB[5])} dy="0.3em" class="lab gb-t">
			{narrow ? 'UK (25+)' : 'UK (25+ code)'}
		</text>
		<text x={x(5) + 8} y={y(curves.pooled[5])} dy="0.3em" class="lab">
			{narrow ? 'other EU' : 'other EU, pooled'}
		</text>
		<text x={x(3)} y={y(1) - 8} text-anchor="middle" class="hand par halo">
			1.0 = in proportion to users
		</text>
	</svg>
</div>

<style>
	svg {
		display: block;
		overflow: visible;
	}
	text {
		font-size: 13px;
	}
	.halo {
		paint-order: stroke;
		stroke: var(--bg);
		stroke-width: 4px;
		stroke-linejoin: round;
	}
	.parity {
		stroke: var(--ink) !important;
		stroke-dasharray: none !important;
		opacity: 0.5;
	}
	path {
		fill: none;
		stroke-linejoin: round;
		stroke-linecap: round;
	}
	.other {
		stroke: var(--ink-3);
		stroke-width: 1;
		opacity: 0.35;
	}
	.pooled {
		stroke: var(--ink);
		stroke-width: 2;
		stroke-dasharray: 5 4;
	}
	.nl {
		stroke: var(--marigold);
		stroke-width: 3.5;
	}
	.gb {
		stroke: var(--neel);
		stroke-width: 3.5;
	}
	.nl-d {
		fill: var(--marigold);
	}
	.gb-d {
		fill: var(--neel);
	}
	.val {
		font-family: var(--f-num);
		font-size: 17px;
		font-weight: 800;
		fill: var(--ink);
	}
	.lab {
		font-weight: 650;
		fill: var(--ink-2);
	}
	.nl-t {
		fill: var(--turmeric);
	}
	.gb-t {
		fill: var(--neel);
	}
	.par {
		font-family: var(--f-hand);
		font-size: 13.5px;
		fill: var(--ink-2);
	}
</style>
