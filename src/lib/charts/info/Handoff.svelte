<!-- One task, two tools: cases from the paper's close reading of full histories, drawn as two lanes. -->
<script lang="ts">
	import BrandIcon from '#lib/components/BrandIcon.svelte';

	type Step = { on: 'chat' | 'search'; text: string; quoted?: boolean };
	const cases: { k: string; label: string; steps: Step[]; moral: string }[] = [
		{
			k: 'meal',
			label: 'A meal plan',
			steps: [
				{
					on: 'chat',
					text: 'Over an evening, designs a seven-day Jain meal plan with macro- and micronutrient targets'
				},
				{ on: 'search', text: 'The Encyclopedia of Modern Bodybuilding PDF', quoted: true },
				{ on: 'search', text: '40 40 20 vegetarian meal plan', quoted: true },
				{ on: 'search', text: 'food database with calories', quoted: true }
			],
			moral:
				'The assistant built the plan around the person’s diet. Search found the references to check it against.'
		},
		{
			k: 'career',
			label: 'A freelance career',
			steps: [
				{
					on: 'chat',
					text: 'Which skills to highlight, how to master logo design, a professional objective'
				},
				{
					on: 'search',
					text: 'Behance, Pexels, Unsplash, an Adobe Illustrator download, Internshala, Upwork'
				},
				{ on: 'chat', text: 'Drafts a career summary' },
				{
					on: 'search',
					text: 'Pastes an edited version into Google, to compare it with other people’s profiles'
				},
				{ on: 'chat', text: 'Back to the assistant to write proposals for clients' }
			],
			moral:
				'A plan is a list of things to find on the web, so the assistant creates search work as well as replacing it.'
		},
		{
			k: 'code',
			label: 'A WordPress plugin',
			steps: [
				{
					on: 'chat',
					text: 'A conversation over several days to write and debug WooCommerce and WordPress plugins'
				},
				{
					on: 'search',
					text: 'Google Cloud Console, web hosting portals, the WordPress plugin directory'
				}
			],
			moral:
				'The assistant supplied the logic. Search supplied the doors to the places where the code has to run.'
		}
	];
	let current = $state('career');
	const c = $derived(cases.find((x) => x.k === current)!);
</script>

<div class="toggle" role="group" aria-label="Choose a task">
	{#each cases as x (x.k)}
		<button aria-pressed={current === x.k} onclick={() => (current = x.k)}>{x.label}</button>
	{/each}
</div>

<div class="lanes" style="--n:{c.steps.length}">
	<span class="lane-l ui chat-l"><BrandIcon name="chatgpt" tint />ChatGPT</span>
	<span class="lane-l ui search-l"><BrandIcon name="google" tint />Google Search</span>
	{#each c.steps as s, i (current + i)}
		<div class="step {s.on}" style="grid-column:{i + 2};grid-row:{s.on === 'chat' ? 1 : 2}">
			<span class="n num">{i + 1}</span><span class="step-platform ui">
				{s.on === 'chat' ? 'ChatGPT' : 'Google Search'}
			</span>
			{#if s.quoted}<span class="q">“{s.text}”</span>{:else}<span>{s.text}</span>{/if}
		</div>
	{/each}
</div>
<p class="moral">{c.moral}</p>
<p class="fig-note">
	Paraphrased from the paper’s close reading of fifteen participants’ complete histories; quoted
	searches appear in the paper as rephrased examples.
</p>

<style>
	.step-platform {
		display: none;
	}
	@media (max-width: 62rem) {
		.lanes {
			display: flex !important;
			flex-direction: column;
			gap: 0.55rem;
			background: transparent !important;
			overflow: visible !important;
		}
		.lane-l {
			display: none !important;
		}
		.step {
			min-height: 0 !important;
		}
		.step-platform {
			display: block;
			font-weight: 750;
			font-size: 0.74rem;
			color: var(--accent-text);
			margin-bottom: 0.3rem;
		}
	}

	.toggle {
		margin-bottom: 1rem;
	}
	.lanes {
		display: grid;
		grid-template-columns: 7rem repeat(var(--n), minmax(9rem, 1fr));
		grid-template-rows: auto auto;
		gap: 0.7rem;
		overflow-x: auto;
		padding: 0.8rem;
		background:
			linear-gradient(
				to bottom,
				color-mix(in oklab, var(--neel) 7%, transparent) 50%,
				color-mix(in oklab, var(--ink-3) 8%, transparent) 50%
			),
			var(--card);
		border: 1px solid var(--rule);
	}
	.lane-l {
		grid-column: 1;
		align-self: center;
		display: flex;
		align-items: center;
		gap: 0.4em;
		font-weight: 700;
		font-size: 0.95rem;
	}
	.chat-l {
		grid-row: 1;
		color: var(--neel);
	}
	.search-l {
		grid-row: 2;
		color: var(--ink-2);
	}
	.step {
		position: relative;
		font-size: 0.95rem;
		line-height: 1.4;
		padding: 0.6rem 0.7rem 0.6rem 2rem;
		min-height: 5.5rem;
	}
	.step.chat {
		background: color-mix(in oklab, var(--neel) 12%, #fff);
		border: 1px solid color-mix(in oklab, var(--neel) 35%, transparent);
		border-radius: 0.9rem 0.9rem 0.9rem 0.2rem;
	}
	.step.search {
		background: #fff;
		border: 1px solid var(--rule);
		border-radius: 0.5rem;
		font-family: var(--f-ui);
		font-size: 1rem;
	}
	.n {
		position: absolute;
		left: 0.6rem;
		top: 0.45rem;
		font-size: 1.3rem;
		color: var(--ink-3);
	}
	.q {
		font-weight: 500;
	}
	.moral {
		font-family: var(--f-hand);
		font-size: 1.25rem;
		line-height: 1.35;
		color: var(--neel);
		margin: 1rem 0 0.4rem;
	}
</style>
