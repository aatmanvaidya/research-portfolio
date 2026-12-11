<!-- Feluda's idea in one picture: media goes in, interchangeable "operators" turn it into something searchable, and
     the same engine serves different jobs. Pick a job to see which operators it uses. -->
<script lang="ts">
	import Img from '#lib/components/Img.svelte';
	type Job = {
		k: string;
		label: string;
		input: string;
		ops: { name: string; note: string }[];
		out: string;
		used?: string;
	};
	const jobs: Job[] = [
		{
			k: 'copies',
			label: 'Find copies of a viral image',
			input: 'Images forwarded on WhatsApp',
			ops: [
				{
					name: 'Image embedding',
					note: 'a neural network; matches crops, filters and screenshots'
				},
				{ name: 'Media hash', note: 'cheap and fast; matches near-exact copies' }
			],
			out: 'Earlier copies of the image, and any fact-check already written about it',
			used: 'Khoj, Tattle’s reverse image search for fact-checks'
		},
		{
			k: 'cluster',
			label: 'Group thousands of videos',
			input: 'Videos sent to a tipline',
			ops: [
				{ name: 'Video embedding', note: 'pulls the keyframes and embeds each with CLIP' },
				{ name: 'Cluster embeddings', note: 'groups clips that look alike' }
			],
			out: 'Groups of the same or similar clips, so a team reviews each story once',
			used: 'The deepfake tipline below'
		},
		{
			k: 'text',
			label: 'Read the words inside memes',
			input: 'Screenshots, posters and memes',
			ops: [{ name: 'Text in image', note: 'open-source OCR in English, Hindi, Tamil and Telugu' }],
			out: 'Images you can search and analyse by what they say'
		}
	];
	let k = $state('copies');
	const job = $derived(jobs.find((j) => j.k === k)!);
</script>

<div class="toggle" role="group" aria-label="Pick a job">
	{#each jobs as j (j.k)}
		<button aria-pressed={k === j.k} onclick={() => (k = j.k)}>{j.label}</button>
	{/each}
</div>

<div class="pipe" aria-live="polite">
	<div class="box in">
		<span class="tag ui">In</span>
		<p>{job.input}</p>
	</div>
	<span class="arr" aria-hidden="true"></span>
	<div class="ops">
		<span class="tag ui">Operators{job.ops.length > 1 ? ', mix and match' : ''}</span>
		{#each job.ops as o (o.name)}
			<div class="op">
				<b class="ui">{o.name}</b>
				<span>{o.note}</span>
			</div>
		{/each}
	</div>
	<span class="arr" aria-hidden="true"></span>
	<div class="box out">
		<span class="tag ui">Out</span>
		<p>{job.out}</p>
	</div>
</div>
{#if job.used}<p class="used ui">Used in: <b>{job.used}</b></p>{/if}

{#if k === 'copies'}
	<figure class="result">
		<p class="fig-title">Actual similarity-search results</p>
		<Img
			src="media/tools/feluda-similarity.webp"
			width={1200}
			height={630}
			alt="Two query images and their visually similar matches found by Feluda"
		/>
		<figcaption class="fig-note">
			Two input images (left in each pair) and the copies found by Feluda. The doctored ad on the
			right reads “Patanjali Ayurvedic chicken masala” (translated from Hindi). Tattle Civic Tech,
			CC BY 4.0.
		</figcaption>
	</figure>
{:else}
	<p class="fig-note">
		Workflow diagram; no live processing or curated result for this task is shown. The underlying
		project code is linked below.
	</p>
{/if}

<style>
	.result {
		margin: 1rem 0 0;
		padding-top: 0.8rem;
		border-top: 1px solid var(--rule);
	}
	.result :global(img) {
		max-height: 28rem;
		object-fit: contain;
		background: var(--card);
	}
	.pipe {
		display: grid;
		grid-template-columns: minmax(0, 1fr) 2.2rem minmax(0, 1.4fr) 2.2rem minmax(0, 1fr);
		align-items: center;
		margin-top: 1.2rem;
	}
	.box,
	.ops {
		position: relative;
		padding: 1.2rem 1rem 0.9rem;
		background: var(--card);
		border: 1px solid var(--rule);
		height: 100%;
		box-sizing: border-box;
	}
	.box p {
		margin: 0;
		font-size: 1rem;
		line-height: 1.4;
	}
	.out {
		border-color: var(--accent);
		box-shadow: 4px 4px 0 color-mix(in oklab, var(--accent) 30%, transparent);
	}
	.ops {
		display: grid;
		gap: 0.5rem;
		border-style: dashed;
		background: color-mix(in oklab, var(--accent) 8%, var(--card));
	}
	.op {
		display: flex;
		flex-direction: column;
		padding: 0.45rem 0.6rem;
		background: var(--card);
		border: 1px solid var(--rule);
		border-left: 4px solid var(--accent);
	}
	.op b {
		font-size: 1rem;
	}
	.op span {
		font-size: 0.9rem;
		color: var(--ink-2);
		line-height: 1.35;
	}
	.tag {
		position: absolute;
		top: -0.65rem;
		left: 0.8rem;
		padding: 0.1rem 0.45rem 0;
		background: var(--paper);
		font-weight: 700;
		font-size: 0.78rem;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		color: var(--ink-2);
	}
	.arr {
		position: relative;
		height: 100%;
	}
	.arr::before {
		content: '';
		position: absolute;
		left: 0.25rem;
		right: 0.55rem;
		top: 50%;
		border-top: 2px solid var(--ink-3);
	}
	.arr::after {
		content: '';
		position: absolute;
		right: 0.3rem;
		top: calc(50% - 0.32rem);
		border: 0.35rem solid transparent;
		border-left: 0.5rem solid var(--ink-3);
		border-right: 0;
	}
	.used {
		margin: 0.9rem 0 0;
		font-size: 0.95rem;
		color: var(--ink-2);
	}
	@media (max-width: 700px) {
		.pipe {
			grid-template-columns: minmax(0, 1fr);
			gap: 1.2rem;
		}
		.arr {
			display: none;
		}
	}
</style>
