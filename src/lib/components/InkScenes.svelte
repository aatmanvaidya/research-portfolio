<!-- Original editorial sequences. Text remains HTML, so it reflows independently of the drawings. -->
<script lang="ts">
	import EditorialSketch, { type SketchKind } from './EditorialSketch.svelte';
	let {
		scene
	}: { scene: 'three-screens' | 'delivery-gate' | 'workshop-table' | 'whatsapp-tipline' } =
		$props();
	const scenes: Record<typeof scene, { kind: SketchKind; title: string; note: string }[]> = {
		'three-screens': [
			{ kind: 'ad-review', title: 'India', note: 'Ads and app reviews' },
			{ kind: 'same-ad', title: 'Europe & UK', note: 'Same ads, different audiences' },
			{ kind: 'tv', title: 'US television', note: 'Odds in the news' }
		],
		'delivery-gate': [
			{
				kind: 'targeting',
				title: 'Advertiser settings',
				note: 'All adult ages and genders eligible'
			},
			{ kind: 'delivery', title: 'Platform delivery', note: 'Advertiser and creative matter' },
			{
				kind: 'audience',
				title: 'Audience reached',
				note: '66–69% of reach under open targeting is male'
			}
		],
		'workshop-table': [
			{
				kind: 'workshop',
				title: 'Participatory workshops',
				note: '24 practitioners · 6 workshops'
			},
			{ kind: 'prompt-stack', title: 'Labelled prompt deck', note: '2,000 Hindi safety prompts' }
		],
		'whatsapp-tipline': [
			{ kind: 'tipline', title: 'Public tipline', note: 'Suspicious WhatsApp clips' },
			{ kind: 'cluster', title: 'Feluda', note: 'Find and cluster similar media' },
			{ kind: 'reviewer', title: 'Fact-checkers', note: 'Review across seven languages' }
		]
	};
</script>

<figure class="ink-scene" aria-label="Illustrated workflow">
	<div class="sequence" class:two={scenes[scene].length === 2}>
		{#each scenes[scene] as item, i (item.kind)}
			<div class="vignette">
				<EditorialSketch kind={item.kind} />
				<p class="label ui">
					<span class="index">{String(i + 1).padStart(2, '0')}</span>
					{item.title}
				</p>
				<p class="detail">{item.note}</p>
			</div>
		{/each}
	</div>
</figure>

<style>
	.ink-scene {
		margin: 1.4rem 0 1.6rem;
		border-block: 1px solid var(--rule);
		padding: 1rem 0;
	}
	.sequence {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: clamp(0.65rem, 2vw, 1.5rem);
	}
	.sequence.two {
		grid-template-columns: repeat(2, minmax(0, 1fr));
		max-width: 40rem;
		margin: auto;
	}
	.vignette {
		min-width: 0;
	}
	.vignette :global(svg) {
		width: 100%;
		max-width: 15rem;
		margin-inline: auto;
	}
	.label {
		margin: 0.35rem 0 0.25rem;
		font-size: 0.94rem;
		font-weight: 800;
	}
	.index {
		color: var(--accent-text);
		font-size: 0.76rem;
		margin-right: 0.25rem;
	}
	.detail {
		margin: 0;
		font-size: 0.87rem;
		color: var(--ink-2);
		line-height: 1.35;
	}
	@media (max-width: 34rem) {
		.sequence,
		.sequence.two {
			grid-template-columns: 1fr;
			gap: 0.65rem;
		}
		.vignette {
			display: grid;
			grid-template-columns: minmax(0, 0.85fr) minmax(0, 1fr);
			column-gap: 0.8rem;
			align-items: center;
		}
		.vignette :global(svg) {
			grid-row: span 2;
		}
		.label {
			align-self: end;
		}
		.detail {
			align-self: start;
		}
	}
</style>
