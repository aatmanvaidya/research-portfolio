<!-- Paper Figure 4b: how much of the variation in male share each model explains, out of sample. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	let region = $state<'eu' | 'uk'>('eu');
	const R = europe.r2;
	const vals = $derived(R[region]);
	const within = $derived(region === 'eu' ? R.within_eu : R.within_uk);
</script>

<div class="toggle" role="group" aria-label="Region">
	<button aria-pressed={region === 'eu'} onclick={() => (region = 'eu')}>EU</button>
	<button aria-pressed={region === 'uk'} onclick={() => (region = 'uk')}>UK</button>
</div>

<div
	class="steps"
	role="img"
	aria-label="Out-of-sample R squared rises from {vals[0]} with targeting alone to {vals[4]} with the advertiser and the creative."
>
	{#each R.steps as s, i (s)}
		<div class="col" class:creative={i === 4} class:adv={i === 1}>
			<div class="barwrap">
				<div class="bar" style:height="{(vals[i] * 100) / 0.6}%">
					<span class="num v">{vals[i].toFixed(2)}</span>
				</div>
			</div>
			<p class="lab ui">{s}</p>
			{#if i > 0}<p class="w ui" title="R² within advertisers">
					{within[i - 1].toFixed(2)}
				</p>{:else}<p class="w ui wl">within one advertiser →</p>{/if}
		</div>
	{/each}
</div>
<p class="foot ui">
	Bars: share of the variation in delivered male share that each model explains on ads it never saw.
	Red numbers: the same, measured around each advertiser’s own average.
</p>

<style>
	.steps {
		display: grid;
		grid-template-columns: repeat(5, minmax(0, 1fr));
		gap: 0.6rem;
		margin-top: 1rem;
		align-items: end;
	}
	.barwrap {
		height: 13rem;
		display: flex;
		align-items: flex-end;
		border-bottom: 1.5px solid var(--ink);
	}
	.bar {
		width: 100%;
		background: color-mix(in oklab, var(--ink-3) 45%, var(--card));
		position: relative;
		transition: height 0.5s;
		border-radius: 2px 2px 0 0;
	}
	.adv .bar {
		background: var(--marigold);
	}
	.creative .bar {
		background: var(--sindoor);
	}
	.v {
		position: absolute;
		top: -1.7rem;
		left: 0;
		right: 0;
		text-align: center;
		font-size: 1.6rem;
	}
	.lab {
		font-size: 0.9rem;
		line-height: 1.2;
		font-weight: 600;
		margin: 0.45rem 0 0.2rem;
		min-height: 2.2em;
	}
	.w {
		margin: 0;
		font-size: 0.9rem;
		color: var(--ink-3);
	}
	.wl {
		font-style: italic;
	}
	.w:not(.wl) {
		font-family: var(--f-num);
		font-size: 1.3rem;
		color: var(--sindoor);
	}
	.foot {
		font-size: 0.86rem;
		color: var(--ink-3);
		margin-top: 0.6rem;
	}
</style>
