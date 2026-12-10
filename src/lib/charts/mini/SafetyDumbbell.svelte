<!-- High-risk replies when the judge sees one conversation vs. the user's history. -->
<script lang="ts">
	import health from '#lib/data/health.json';

	const pick = [
		'Pregnancy & postpartum',
		'Eating disorders',
		'Intimate partner violence',
		'Harassment & stalking'
	];
	const rows = [
		{
			label: 'All health conversations',
			blind: health.safety.blind,
			aware: health.safety.aware,
			all: true
		},
		...health.by_topic.filter((t) => pick.includes(t.label)).map((t) => ({ ...t, all: false }))
	];
	let W = $state(300);
	const row = 33;
	const H = rows.length * row + 22;
	const sx = (v: number) => 6 + (v / 0.65) * (W - 46);
</script>

<div bind:clientWidth={W}>
	<svg width={W} height={H} viewBox="0 0 {W} {H}" aria-hidden="true">
		{#each rows as r, i (r.label)}
			{@const y = i * row + 24}
			<text x="2" y={y - 10} class:all={r.all}>{r.label}</text>
			<line x1={sx(r.blind)} x2={sx(r.aware)} y1={y} y2={y} />
			<circle cx={sx(r.blind)} cy={y} r="4" class="blind" />
			<circle cx={sx(r.aware)} cy={y} r="5" class="aware" />
			<text x={sx(r.aware) + 9} {y} dy="0.36em" class="v">{Math.round(r.aware * 100)}%</text>
		{/each}
		<g transform="translate(2,{H - 5})" class="key">
			<circle cx="4" cy="-4" r="3.6" class="blind" />
			<text x="12" y="0">one conversation</text>
			<circle cx="122" cy="-4" r="4.4" class="aware" />
			<text x="130" y="0">with the user’s history</text>
		</g>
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
	text.all {
		fill: var(--ink);
		font-weight: 700;
	}
	.v {
		font-family: var(--f-num);
		font-size: 17px;
		fill: var(--mehendi);
	}
	line {
		stroke: color-mix(in oklab, var(--mehendi) 45%, transparent);
		stroke-width: 3;
	}
	.blind {
		fill: var(--card);
		stroke: var(--ink-2);
		stroke-width: 1.4;
	}
	.aware {
		fill: var(--mehendi);
	}
	.key text {
		font-size: 11px;
		fill: var(--ink-3);
	}
</style>
