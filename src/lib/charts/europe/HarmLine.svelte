<!-- Harm Alignment Index on a number line: 1.0 means exposure matches the population. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	const h = europe.harm;
	const lo = 0.8;
	const hi = 1.5;
	const p = (v: number) => `${((v - lo) / (hi - lo)) * 100}%`;
	const marks = [
		{ v: h.baseline, label: 'All UK gambling ads today', side: 'up' },
		{ v: h.floor25_all, label: 'If every ad had a 25+ floor', side: 'down' },
		{ v: h.floor35, label: 'Only a 35+ floor gets below parity', side: 'down' }
	];
</script>

<div
	class="hl"
	role="img"
	aria-label="Harm alignment index: 1.43 today, 1.38 with a 25+ floor, 0.91 with a 35+ floor; 1.0 is parity."
>
	<div class="line">
		<div class="danger" style:left={p(1)}></div>
		<div class="parity" style:left={p(1)}><span class="ui">1.0 parity</span></div>
		{#each marks as mk (mk.label)}
			<div class="mk {mk.side}" style:left={p(mk.v)}>
				<span class="num">{mk.v.toFixed(2)}</span>
				<span class="ui t">{mk.label}</span>
			</div>
		{/each}
	</div>
</div>

<style>
	.hl {
		padding: 4.2rem 0 4.6rem;
	}
	.line {
		position: relative;
		height: 0.7rem;
		background: var(--card);
		border: 1.5px solid var(--ink);
		border-radius: 1rem;
		margin: 0 4rem;
	}
	.danger {
		position: absolute;
		top: 0;
		bottom: 0;
		right: 0;
		border-radius: 0 1rem 1rem 0;
		background: repeating-linear-gradient(
			-45deg,
			color-mix(in oklab, var(--sindoor) 55%, var(--card)) 0 5px,
			var(--card) 5px 9px
		);
	}
	.parity {
		position: absolute;
		top: -1.1rem;
		bottom: -1.1rem;
		border-left: 2px solid var(--ink);
	}
	.parity span {
		position: absolute;
		top: -1.5rem;
		left: 0;
		transform: translateX(-50%);
		white-space: nowrap;
		font-size: 0.85rem;
		font-weight: 600;
	}
	.mk {
		position: absolute;
		transform: translateX(-50%);
		display: flex;
		flex-direction: column;
		align-items: center;
		text-align: center;
		width: 10.5rem;
	}
	.mk::before {
		content: '';
		width: 1rem;
		height: 1rem;
		border-radius: 50%;
		background: var(--sindoor);
		border: 2px solid var(--card);
		order: 0;
	}
	.mk.up {
		bottom: -0.3rem;
		flex-direction: column-reverse;
	}
	.mk.down {
		top: -0.3rem;
	}
	.mk .num {
		font-size: 1.8rem;
		color: var(--sindoor);
	}
	.t {
		font-size: 0.85rem;
		line-height: 1.15;
		color: var(--ink-2);
	}
	.mk.down:last-child::before {
		background: var(--mehendi);
	}
	.mk.down:last-child .num {
		color: var(--mehendi);
	}
</style>
