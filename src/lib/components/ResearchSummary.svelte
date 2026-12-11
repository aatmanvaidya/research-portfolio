<script lang="ts">
	import ListChecks from '@lucide/svelte/icons/list-checks';
	let { findings, note }: { findings: string[]; note?: string } = $props();
</script>

<aside class="summary" aria-label="Research at a glance">
	<div class="findings">
		<p class="rubric ui"><ListChecks class="icon" aria-hidden="true" /> Key findings</p>
		<ul>
			{#each findings as item}<li>{item}</li>{/each}
		</ul>
		{#if note}<p class="note">{note}</p>{/if}
	</div>
</aside>

<style>
	.summary {
		background: color-mix(in oklab, var(--bg) 55%, white);
		border-block: 1px solid var(--rule);
		border-left: 3px solid var(--accent);
		padding: 1rem 1.2rem;
		margin: 0.4rem 0 1.35rem;
		line-height: 1.5;
		color: var(--ink);
		font-size: 1rem;
	}
	.rubric {
		display: flex;
		gap: 0.4rem;
		align-items: center;
		font-size: 0.76rem;
		letter-spacing: 0.07em;
		text-transform: uppercase;
		font-weight: 750;
		color: var(--accent-text);
		margin: 0 0 0.5rem;
	}
	ul {
		list-style: disc;
		margin: 0;
		padding-left: 1.15rem;
	}
	li + li {
		margin-top: 0.35rem;
	}
	.note {
		font-size: 0.84rem;
		color: var(--ink-2);
		margin: 0.6rem 0 0;
	}
	@media (max-width: 46rem) {
		.summary {
			padding: 0.9rem;
		}
	}
</style>
