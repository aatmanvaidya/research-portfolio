<script lang="ts">
	import { media } from '#lib/paths.ts';
	import europe from '#lib/data/europe.json';
	import health from '#lib/data/health.json';
	import Thumb, { type Art } from './Thumb.svelte';
	let { kind }: { kind: string } = $props();
	const coral = europe.same.coral.ads;
	const min = Math.min(...coral.map((a) => a.male));
	const max = Math.max(...coral.map((a) => a.male));
	const pct = (v: number) => Math.round(v * 100);
	const pictures: Record<string, { src: string; alt: string; note: string }> = {
		india: {
			src: 'betting/india/assets/ads/aviator_97.webp',
			alt: 'A betting advertisement claiming players win every day',
			note: '99.4% of annotated ads frame betting as easy money'
		},
		tv: {
			src: 'media/tv/CNNW_20261016_130000_CNN_News_Central_002820.webp',
			alt: 'CNN news graphic showing prediction market odds',
			note: 'From commercial breaks into news graphics'
		},
		benchmark: {
			src: 'media/tools/mlcommons-casestudy.webp',
			alt: 'Tattle illustration for the Hindi safety benchmark',
			note: '24 experts · 6 workshops'
		},
		uli: {
			src: 'media/tools/uli-redaction.webp',
			alt: 'Uli redacting abusive text in the browser',
			note: 'Moderation at the user’s end'
		},
		feluda: {
			src: 'media/tools/feluda-similarity.webp',
			alt: 'Examples of visually similar images matched by Feluda',
			note: 'Media matching across formats'
		},
		tipline: {
			src: 'media/tools/dau-illustration.webp',
			alt: 'Tattle illustration of the deepfake analysis workflow',
			note: 'Supporting fact-checkers during India’s 2024 election'
		}
	};
	const pic = $derived(pictures[kind]);
</script>

<div class="preview">
	{#if kind === 'europe'}
		<div class="compare">
			<img
				src={media('media/europe/4135074126773680.webp')}
				alt="The same Coral ad creative"
				loading="lazy"
			/>
			<div class="compare-data">
				<span class="micro">Same ad, same targeting</span>
				{#each [min, max] as v}
					<div class="bar-row">
						<b>{pct(v)}% men</b><span class="track"><i style:width={pct(v) + '%'}></i></span>
					</div>
				{/each}
			</div>
		</div>
	{:else if kind === 'health'}
		<div class="data">
			<span class="micro">Conversations rated high-risk</span>
			{#each [{ label: 'Current chat', v: health.safety.blind }, { label: 'With earlier context', v: health.safety.aware }] as d, i}
				<div class="value-row">
					<span>{d.label}</span><strong>{(d.v * 100).toFixed(1)}%</strong>
				</div>
				<span class="track">
					<i class:risk={i === 1} style:width={(d.v / 0.2) * 100 + '%'}></i>
				</span>
			{/each}
			<small>Preliminary model ratings · 0–20% scale</small>
		</div>
	{:else if kind === 'uliDataset'}
		<div class="data">
			<span class="micro">When the target changes the label</span>
			{#each [{ label: 'English', v: 18 }, { label: 'Hindi', v: 40 }, { label: 'Tamil', v: 20 }] as r}
				<div class="labelled">
					<span>{r.label}</span><span class="track"><i style:width={r.v + '%'}></i></span><b>
						{r.v}%
					</b>
				</div>
			{/each}
		</div>
	{:else if kind === 'info'}
		<div class="handoff">
			<span class="micro">One task, several tools</span>
			<div class="chat">ChatGPT <b>Make a plan</b></div>
			<span class="arrow" aria-hidden="true">↓</span>
			<div class="search">Google <b>Find specific resources</b></div>
			<small>Illustrative handoff</small>
		</div>
	{:else if kind === 'indic'}
		<div class="data">
			<span class="micro">10 Indian languages on Common Crawl</span>
			<strong class="big">4.7 / 1,000</strong>
			<span class="track" aria-hidden="true"><i style:width="0.47%"></i></span>
			<small>Web pages · fewer than 1%</small>
		</div>
	{:else if pic}
		<div class="image-preview">
			<img src={media(pic.src)} alt={pic.alt} loading="lazy" /><span>{pic.note}</span>
		</div>
	{:else}
		<Thumb kind={kind as Art} />
	{/if}
</div>

<style>
	.preview {
		height: 9.1rem;
		overflow: hidden;
		border: 1px solid var(--rule-2);
		background: color-mix(in oklab, var(--accent-soft) 45%, white);
		display: grid;
		align-items: stretch;
		border-radius: 5px;
	}
	.compare {
		display: grid;
		grid-template-columns: 36% 1fr;
		gap: 0.6rem;
		align-items: center;
		padding: 0.55rem;
	}
	.compare img {
		width: 100%;
		max-height: 7.8rem;
		object-fit: contain;
	}
	.compare-data,
	.data,
	.handoff {
		display: flex;
		flex-direction: column;
		gap: 0.35rem;
		justify-content: center;
		min-width: 0;
	}
	.data,
	.handoff {
		padding: 0.65rem 0.8rem;
	}
	.micro {
		font-family: var(--f-ui);
		font-size: 0.72rem;
		font-weight: 750;
		line-height: 1.2;
		color: var(--accent-text);
	}
	.bar-row {
		font-size: 0.78rem;
		line-height: 1.3;
	}
	.track {
		display: block;
		background: var(--rule);
		height: 7px;
		border-radius: 2px;
		overflow: hidden;
	}
	.track i {
		display: block;
		height: 100%;
		background: var(--cool);
	}
	.track i.risk {
		background: var(--hot);
	}
	.value-row {
		display: flex;
		justify-content: space-between;
		align-items: baseline;
		gap: 0.4rem;
		font-size: 0.75rem;
	}
	.value-row strong {
		font-size: 1.05rem;
	}
	.labelled {
		display: grid;
		grid-template-columns: 3rem minmax(0, 1fr) 2rem;
		gap: 0.35rem;
		align-items: center;
		font-size: 0.75rem;
	}
	.labelled b {
		text-align: right;
	}
	.labelled i {
		background: var(--accent);
	}
	.handoff {
		gap: 0.28rem;
	}
	.chat,
	.search {
		display: flex;
		justify-content: space-between;
		gap: 0.3rem;
		border: 1px solid var(--rule);
		background: #fff;
		padding: 0.3rem 0.45rem;
		font-size: 0.72rem;
		border-left: 3px solid var(--accent);
	}
	.search {
		border-left-color: var(--warm);
	}
	.arrow {
		align-self: center;
		line-height: 1;
		color: var(--accent-text);
	}
	small {
		font-size: 0.66rem;
		color: var(--ink-2);
		line-height: 1.15;
	}
	.big {
		font-weight: 800;
		font-family: var(--f-head);
		font-size: 1.45rem;
		line-height: 1;
	}
	.image-preview {
		display: grid;
		grid-template-rows: minmax(0, 1fr) auto;
		min-height: 0;
	}
	.image-preview img {
		width: 100%;
		height: 100%;
		object-fit: contain;
		min-height: 0;
	}
	.image-preview span {
		font-size: 0.72rem;
		line-height: 1.2;
		display: block;
		background: var(--accent-soft);
		padding: 0.3rem 0.45rem;
		color: var(--ink);
		font-weight: 650;
	}
	@media (max-width: 35rem) {
		.preview {
			height: 8.3rem;
		}
	}
</style>
