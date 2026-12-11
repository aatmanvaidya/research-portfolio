<!-- Harm Alignment Index on a number line: 1.0 means exposure matches the population. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	const h = europe.harm;
	const lo = 0.8;
	const hi = 1.5;
	const p = (v: number) => `${((v - lo) / (hi - lo)) * 100}%`;
	const marks = [
		{ v: h.floor35, label: 'Only a 35+ floor gets below parity', side: 'down', good: true },
		{ v: h.floor25_all, label: 'If every ad had a 25+ floor', side: 'down', good: false },
		{ v: h.baseline, label: 'All UK gambling ads today', side: 'up', good: false }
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
			<div class="mk {mk.side}" class:good={mk.good} style:left={p(mk.v)}>
				<span class="num">{mk.v.toFixed(2)}</span>
				<span class="ui t">{mk.label}</span>
			</div>
		{/each}
	</div>

	<ul class="mobile-list ui">
		{#each [...marks].reverse() as mk (mk.label)}
			<li class:good={mk.good}>
				<div class="m-top">
					<span class="m-lab">{mk.label}</span>
					<b class="num">{mk.v.toFixed(2)}</b>
				</div>
				<div class="m-track">
					<span class="m-danger" style:left={p(1)}></span>
					<span class="m-par" style:left={p(1)}></span>
					<span class="m-dot" style:left={p(mk.v)}></span>
				</div>
			</li>
		{/each}
		<li class="m-key"><span>Dashed tick: 1.00 demographic parity · Shaded: excess risk</span></li>
	</ul>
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
		margin: 0 3.2rem;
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
		font-weight: 700;
	}
	.mk {
		position: absolute;
		transform: translateX(-50%);
		display: flex;
		flex-direction: column;
		align-items: center;
		text-align: center;
		width: 9.8rem;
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
		font-size: 1.75rem;
		font-weight: 800;
		color: var(--sindoor);
	}
	.t {
		font-size: 0.84rem;
		line-height: 1.2;
		color: var(--ink-2);
	}
	.mk.good::before {
		background: var(--mehendi);
	}
	.mk.good .num {
		color: var(--mehendi);
	}

	.mobile-list {
		display: none;
		list-style: none;
		margin: 0;
		padding: 0.85rem 1rem;
		background: var(--card);
		border: 1.5px solid var(--ink-line);
		border-radius: 10px;
		gap: 0.85rem;
	}
	.m-top {
		display: flex;
		justify-content: space-between;
		align-items: baseline;
		gap: 0.6rem;
		margin-bottom: 0.35rem;
	}
	.m-lab {
		font-size: 0.88rem;
		font-weight: 650;
		color: var(--ink);
	}
	.m-top .num {
		font-size: 1.35rem;
		font-weight: 800;
		color: var(--sindoor);
	}
	.mobile-list li.good .m-top .num {
		color: var(--mehendi);
	}
	.m-track {
		position: relative;
		height: 0.6rem;
		background: var(--paper-2);
		border: 1px solid var(--ink);
		border-radius: 999px;
	}
	.m-danger {
		position: absolute;
		top: 0;
		bottom: 0;
		right: 0;
		border-radius: 0 999px 999px 0;
		background: color-mix(in oklab, var(--sindoor) 28%, var(--card));
	}
	.m-par {
		position: absolute;
		top: -4px;
		bottom: -4px;
		border-left: 2px dashed var(--ink);
	}
	.m-dot {
		position: absolute;
		top: 50%;
		width: 0.85rem;
		height: 0.85rem;
		border-radius: 50%;
		background: var(--sindoor);
		border: 2px solid var(--card);
		transform: translate(-50%, -50%);
	}
	.mobile-list li.good .m-dot {
		background: var(--mehendi);
	}
	.m-key {
		font-size: 0.76rem;
		color: var(--ink-3);
		padding-top: 0.2rem;
		border-top: 1px solid var(--rule-2);
	}

	@media (max-width: 38rem) {
		.hl {
			padding: 0.4rem 0;
		}
		.line {
			display: none;
		}
		.mobile-list {
			display: grid;
		}
	}
</style>
