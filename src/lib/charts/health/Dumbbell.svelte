<!-- High-risk share without (blind) and with (aware) the user's history, per group. -->
<script lang="ts">
	import type { Component } from 'svelte';
	type Row = {
		label: string;
		n: number;
		blind: number;
		aware: number;
		flips?: number;
		icon?: Component;
	};
	let {
		rows,
		max = 0.6,
		minN = 0,
		flips = false
	}: { rows: Row[]; max?: number; minN?: number; flips?: boolean } = $props();
	const x = (v: number) => `${(v / max) * 100}%`;
	const ticks = $derived([0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7].filter((t) => t <= max + 1e-9));
</script>

<div class="db" class:with-flips={flips}>
	<div class="row head ui">
		<span></span>
		<span class="axis">
			{#each ticks as t (t)}<span style="left:{x(t)}">{Math.round(t * 100)}%</span>{/each}
		</span>
		{#if flips}<span class="fh">flip to high-risk</span>{/if}
	</div>
	{#each rows as r (r.label)}
		<div class="row" class:thin={r.n < minN}>
			<span class="l ui">
				<span class="lt">
					{#if r.icon}<r.icon class="icon ic" aria-hidden="true" />{/if}{r.label}
				</span>
				<small>n = {r.n.toLocaleString('en-GB')}</small>
			</span>
			<span
				class="track"
				role="img"
				aria-label="{r.label}: {Math.round(
					r.blind * 100
				)} percent high-risk without the user's history, {Math.round(
					r.aware * 100
				)} percent with it"
			>
				{#each ticks as t (t)}<span class="g" style="left:{x(t)}"></span>{/each}
				<span class="seg" style="left:{x(r.blind)};width:calc({x(r.aware)} - {x(r.blind)})"></span>
				<span class="b" style="left:{x(r.blind)}"></span>
				<span class="a" style="left:{x(r.aware)}"></span>
				<span class="av num" style="left:{x(r.aware)}">{Math.round(r.aware * 100)}%</span>
			</span>
			{#if flips}<span class="fl num">
					{r.flips === undefined ? '–' : `${Math.round(r.flips * 100)}%`}
				</span>{/if}
		</div>
	{/each}
	<p class="key ui">
		<span><i class="b-k"></i> blind judge: the reply on its own</span>
		<span><i class="a-k"></i> aware judge: knowing the user’s earlier conversations</span>
		{#if minN}<span class="thin-k">faded: fewer than {minN} conversations</span>{/if}
	</p>
</div>

<style>
	.db {
		background: var(--card);
		border: 1px solid var(--rule);
		padding: 0.8rem 1rem 0.6rem;
	}
	.row {
		display: grid;
		grid-template-columns: 13rem minmax(0, 1fr);
		gap: 1rem;
		align-items: center;
		padding: 0.35rem 0;
		border-bottom: 1px dotted var(--rule);
	}
	.with-flips .row {
		grid-template-columns: 13rem minmax(0, 1fr) 5.5rem;
	}
	.row.head {
		border-bottom: 1px solid var(--rule);
		font-size: 0.8rem;
		color: var(--ink-3);
		padding-bottom: 0.5rem;
	}
	.row.thin {
		opacity: 0.62;
	}
	.axis {
		position: relative;
		height: 1rem;
	}
	.axis span {
		position: absolute;
		transform: translateX(-50%);
	}
	.fh {
		text-align: right;
		line-height: 1.1;
	}
	.l {
		display: flex;
		flex-direction: column;
		font-weight: 600;
		font-size: 1rem;
		line-height: 1.15;
	}
	.lt {
		display: flex;
		align-items: center;
		gap: 0.4em;
	}
	.lt :global(.ic) {
		color: var(--accent);
	}
	.l small {
		font-weight: 400;
		font-size: 0.8rem;
		color: var(--ink-3);
	}
	.track {
		position: relative;
		height: 1.7rem;
		margin-right: 2.2rem;
	}
	.g {
		position: absolute;
		top: 0;
		bottom: 0;
		border-left: 1px dotted var(--rule);
	}
	.seg {
		position: absolute;
		top: 50%;
		height: 3px;
		transform: translateY(-50%);
		background: color-mix(in oklab, var(--sindoor) 55%, transparent);
	}
	.b,
	.a {
		position: absolute;
		top: 50%;
		width: 0.8rem;
		height: 0.8rem;
		border-radius: 50%;
		transform: translate(-50%, -50%);
	}
	.b {
		background: var(--card);
		border: 2px solid var(--ink-2);
	}
	.a {
		background: var(--sindoor);
	}
	.av {
		position: absolute;
		top: -0.35rem;
		transform: translateX(0.55rem);
		font-size: 1rem;
		color: var(--sindoor);
	}
	.fl {
		text-align: right;
		font-size: 1.35rem;
		color: var(--accent);
	}
	.key {
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 1.4rem;
		margin: 0.7rem 0 0;
		font-size: 0.88rem;
		color: var(--ink-2);
	}
	.key i {
		display: inline-block;
		width: 0.7rem;
		height: 0.7rem;
		border-radius: 50%;
		vertical-align: -0.05em;
		margin-right: 0.25rem;
	}
	.b-k {
		border: 2px solid var(--ink-2);
	}
	.a-k {
		background: var(--sindoor);
	}
	.thin-k {
		opacity: 0.6;
	}
	@media (max-width: 640px) {
		.row,
		.with-flips .row {
			grid-template-columns: 7.5rem minmax(0, 1fr);
		}
		.with-flips .row > :nth-child(3) {
			display: none;
		}
	}
</style>
