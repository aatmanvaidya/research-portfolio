<!-- Where each kind of request goes: median share sent to ChatGPT rather than Google. -->
<script lang="ts">
	import info from '#lib/data/info.json';

	const rows = [...info.routing].sort((a, b) => a.median - b.median);
	let W = $state(300);
	const row = 21;
	const H = rows.length * row + 24;
	const x0 = 104;
	const sx = (v: number) => x0 + v * (W - x0 - 8);
</script>

<div bind:clientWidth={W}>
	<svg width={W} height={H} viewBox="0 0 {W} {H}" aria-hidden="true">
		{#each rows as r, i (r.key)}
			{@const y = i * row + 11}
			<text x={x0 - 8} {y} dy="0.33em" text-anchor="end">{r.intent}</text>
			<line x1={sx(0)} x2={sx(1)} y1={y} y2={y} class="track" />
			<line x1={sx(r.q25)} x2={sx(r.q75)} y1={y} y2={y} class="iqr" />
			<circle cx={sx(r.median)} cy={y} r="4.6" />
		{/each}
		<text x={sx(0)} y={H - 3} class="end">← all Google</text>
		<text x={sx(1)} y={H - 3} class="end" text-anchor="end">all ChatGPT →</text>
	</svg>
</div>

<style>
	svg {
		display: block;
		overflow: visible;
	}
	text {
		font-family: var(--f-ui);
		font-size: 13px;
		fill: var(--ink-2);
	}
	.end {
		font-size: 11px;
		font-weight: 600;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		fill: var(--ink-3);
	}
	.track {
		stroke: var(--rule);
		stroke-dasharray: 2 3;
	}
	.iqr {
		stroke: color-mix(in oklab, var(--neel) 30%, transparent);
		stroke-width: 7;
		stroke-linecap: round;
	}
	circle {
		fill: var(--neel);
		stroke: var(--card);
		stroke-width: 1.5;
	}
</style>
