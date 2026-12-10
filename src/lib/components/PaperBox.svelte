<!-- "Read the paper" box with venue, status and a plain citation. -->
<script lang="ts">
	import { statusLabel, type Pub } from '#lib/site.ts';
	import Stamp from './Stamp.svelte';

	let { pub, note = '' }: { pub: Pub; note?: string } = $props();
</script>

<div class="paperbox card">
	<p class="kicker">The paper</p>
	<p class="title display">{pub.title}</p>
	<p class="ui authors">{pub.authors}</p>
	<p class="ui venue">
		{pub.venue}
		{#if pub.award}<Stamp size="sm" tilt={-2}>{pub.award}</Stamp>{/if}
		{#if pub.status !== 'published'}<Stamp size="sm" tone="ink" tilt={2}>
				{statusLabel[pub.status]}
			</Stamp>{/if}
	</p>
	{#if note}<p class="small muted">{note}</p>{/if}
	{#if pub.href}<a class="btn" href={pub.href}>Read the paper (PDF) →</a>{/if}
</div>

<style>
	.paperbox {
		padding: 1.3rem 1.4rem 1.2rem;
		border-left: 5px solid var(--accent);
	}
	.title {
		font-size: 1.5rem;
		line-height: 1.15;
		margin: 0.4rem 0 0.5rem;
	}
	.authors {
		font-size: 1rem;
		color: var(--ink-2);
		margin: 0 0 0.3rem;
	}
	.venue {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.8rem;
		font-weight: 600;
		font-size: 1.05rem;
	}
</style>
