<!-- A left-to-right pipeline of steps joined by arrows (stacks on narrow screens). -->
<script lang="ts">
	import type { Component } from 'svelte';

	let {
		steps
	}: {
		steps: { icon: Component; title: string; text: string; n?: string }[];
	} = $props();
</script>

<ol class="flowsteps" style:--n={steps.length}>
	{#each steps as s, i (s.title)}
		{@const Icon = s.icon}
		<li>
			<span class="ic"><Icon class="icon" aria-hidden="true" /></span>
			{#if s.n}<span class="big ui">{s.n}</span>{/if}
			<span class="t ui">{s.title}</span>
			<span class="x">{s.text}</span>
			{#if i < steps.length - 1}
				<svg class="arrow" viewBox="0 0 24 12" aria-hidden="true">
					<path d="M1 6h20m-5-4.5L21 6l-5 4.5" />
				</svg>
			{/if}
		</li>
	{/each}
</ol>

<style>
	.flowsteps {
		list-style: none;
		margin: 0;
		padding: 0;
		display: grid;
		grid-template-columns: repeat(var(--n), minmax(0, 1fr));
		gap: 1.6rem;
	}
	@media (max-width: 46rem) {
		.flowsteps {
			grid-template-columns: minmax(0, 1fr);
			gap: 1.4rem;
		}
	}
	li {
		position: relative;
		display: flex;
		flex-direction: column;
		gap: 0.25rem;
		padding: 0.9rem 0.95rem 1rem;
		border: 1px solid var(--rule);
		border-radius: var(--radius);
		background: var(--card);
	}
	.ic {
		display: grid;
		place-items: center;
		width: 2.2rem;
		height: 2.2rem;
		border-radius: 50%;
		background: var(--accent-soft);
		color: var(--accent-text);
		font-size: 1.15rem;
		margin-bottom: 0.3rem;
	}
	.big {
		font-size: 1.5rem;
		font-weight: 800;
		line-height: 1.1;
		font-variant-numeric: tabular-nums;
		color: var(--accent-text);
	}
	.t {
		font-weight: 750;
		font-size: 0.95rem;
	}
	.x {
		font-size: 0.88rem;
		line-height: 1.45;
		color: var(--ink-2);
	}
	.arrow {
		position: absolute;
		top: 1.9rem;
		right: -1.5rem;
		width: 1.4rem;
		height: 0.8rem;
		fill: none;
		stroke: var(--ink-3);
		stroke-width: 1.6;
		stroke-linecap: round;
		stroke-linejoin: round;
		z-index: 1;
	}
	@media (max-width: 46rem) {
		.arrow {
			top: auto;
			bottom: -1.3rem;
			right: auto;
			left: 1.6rem;
			transform: rotate(90deg);
		}
	}
</style>
