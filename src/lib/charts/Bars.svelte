<!-- Labelled horizontal bars in HTML, so text stays crisp at any width. -->
<script lang="ts">
	import type { Component } from 'svelte';
	type Row = { label: string; value: number; sub?: string; hot?: boolean; icon?: Component };
	let {
		rows,
		max,
		fmt = (v: number) => `${Math.round(v * 100)}%`,
		tone = 'accent'
	}: {
		rows: Row[];
		max?: number;
		fmt?: (v: number) => string;
		tone?: 'accent' | 'ink' | 'sindoor' | 'marigold';
	} = $props();
	const M = $derived(max ?? Math.max(...rows.map((r) => r.value)));
</script>

<ul class="bars {tone}">
	{#each rows as r (r.label)}
		<li class:hot={r.hot}>
			<span class="l ui">
				<span class="lt">
					{#if r.icon}<r.icon class="icon ic" aria-hidden="true" />{/if}{r.label}
				</span>
				{#if r.sub}<small>{r.sub}</small>{/if}
			</span>
			<span class="t"><span class="f" style="width:{(r.value / M) * 100}%"></span></span>
			<span class="v num">{fmt(r.value)}</span>
		</li>
	{/each}
</ul>

<style>
	.bars {
		list-style: none;
		margin: 0;
		padding: 0;
		display: grid;
		gap: 0.45rem;
	}
	li {
		display: grid;
		grid-template-columns: minmax(8rem, 13rem) minmax(0, 1fr) 3.4rem;
		gap: 0.8rem;
		align-items: center;
	}
	.l {
		font-size: 1rem;
		font-weight: 600;
		line-height: 1.15;
		display: flex;
		flex-direction: column;
	}
	.l small {
		font-weight: 400;
		font-size: 0.82rem;
		color: var(--ink-3);
	}
	.lt {
		display: flex;
		align-items: center;
		gap: 0.4em;
	}
	.lt :global(.ic) {
		color: var(--accent);
	}
	.t {
		height: 0.85rem;
		border-radius: 999px;
		overflow: hidden;
		background: color-mix(in oklab, var(--rule) 45%, transparent);
	}
	.f {
		display: block;
		height: 100%;
		background: color-mix(in oklab, var(--accent) 55%, transparent);
		transition: width 0.6s ease;
	}
	.hot .f,
	.accent .hot .f {
		background: var(--accent);
	}
	.ink .f {
		background: color-mix(in oklab, var(--ink) 55%, transparent);
	}
	.sindoor .f {
		background: color-mix(in oklab, var(--sindoor) 70%, transparent);
	}
	.marigold .f {
		background: color-mix(in oklab, var(--marigold) 75%, transparent);
	}
	.v {
		font-size: 1.35rem;
		text-align: right;
	}
	@media (max-width: 560px) {
		li {
			grid-template-columns: 7rem minmax(0, 1fr) auto;
			gap: 0.5rem;
		}
		.l {
			font-size: 0.9rem;
		}
		.v {
			font-size: 1.05rem;
		}
	}
</style>
