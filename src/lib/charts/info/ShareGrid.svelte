<!-- Topic and intent shares by platform, as a ledger of bars. The toggle is the finding:
     by topic the platforms look alike, by intent they split. -->
<script lang="ts">
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import info from '#lib/data/info.json';
	import { intentIcon, intents, platforms, topicIcon } from './intents.ts';

	type Shares = Record<string, Record<string, number>>;
	let mode = $state<'topic' | 'intent'>('topic');

	const topicRows = Object.keys(info.topics.chatgpt).filter((t) => t !== 'Miscellaneous');
	const src = $derived((mode === 'topic' ? info.topics : info.shares) as Shares);
	const rows = $derived(
		mode === 'topic'
			? topicRows.map((k) => ({ k, family: '' }))
			: intents.map((i) => ({ k: i.k as string, family: i.family as string }))
	);
	const max = $derived(Math.max(...rows.flatMap((r) => platforms.map((p) => src[p.k][r.k] ?? 0))));
	const rowMax = (k: string) => Math.max(...platforms.map((p) => src[p.k][k] ?? 0));
	// A zero means the category does not exist for that source (searches are never classed as writing help).
</script>

<div class="controls">
	<div class="toggle" role="group" aria-label="Group requests by">
		<button aria-pressed={mode === 'topic'} onclick={() => (mode = 'topic')}>By topic</button>
		<button aria-pressed={mode === 'intent'} onclick={() => (mode = 'intent')}>
			By what people want
		</button>
	</div>
	<p class="ui say">
		{#if mode === 'topic'}
			By subject, the four look alike: technology leads on three of them, and every topic appears
			everywhere.
		{:else}
			By intent, they split. Half of Google is getting to a site; the largest share of ChatGPT is
			making something.
		{/if}
	</p>
</div>

<div class="scroll">
	<table class="grid">
		<thead>
			<tr>
				<th scope="col"><span class="sr-only">{mode === 'topic' ? 'Topic' : 'Intent'}</span></th>
				{#each platforms as p (p.k)}
					<th scope="col" class:ai={p.ai}>
						<span class="ph"><BrandIcon name={p.brand} tint />{p.label}</span>
					</th>
				{/each}
			</tr>
		</thead>
		<tbody>
			{#each rows as r, i (r.k)}
				{@const I = mode === 'topic' ? topicIcon[r.k] : intentIcon(r.k)}
				{#if r.family && r.family !== rows[i - 1]?.family}
					<tr class="fam"><th colspan="5" scope="rowgroup">{r.family}</th></tr>
				{/if}
				<tr>
					<th scope="row">
						<span class="emo">
							{#if I}<I class="icon" aria-hidden="true" />{/if}
						</span>{r.k}
					</th>
					{#each platforms as p (p.k)}
						{@const v = src[p.k][r.k]}
						<td class:ai={p.ai} class:top={v !== undefined && v === rowMax(r.k)}>
							{#if !v}
								<span class="na">–</span>
							{:else}
								<span class="bar" style="width:{(v / max) * 100}%"></span>
								<span class="v num">{v < 1 ? v.toFixed(1) : Math.round(v)}%</span>
							{/if}
						</td>
					{/each}
				</tr>
			{/each}
		</tbody>
	</table>
</div>
<p class="fig-note">
	Mean share of each participant’s requests, {mode === 'topic'
		? 'by topic (Miscellaneous not shown)'
		: 'by intent'}. Paired cohort of {info.cohort.paired} people; Gemini and YouTube where they donated
	those archives too. Bold: the platform where the row is largest. A dash: the category does not apply
	to that source.
</p>

<style>
	.controls {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.6rem 1.2rem;
		margin-bottom: 1rem;
	}
	.say {
		margin: 0;
		font-size: 1.05rem;
		font-weight: 500;
		color: var(--ink-2);
		flex: 1 1 18rem;
	}
	.scroll {
		overflow-x: auto;
	}
	.grid {
		width: 100%;
		min-width: 38rem;
		border-collapse: collapse;
		font-family: var(--f-ui);
		background: var(--card);
		border: 1px solid var(--rule);
	}
	th,
	td {
		padding: 0.45rem 0.7rem;
		border-bottom: 1px solid var(--rule-2, var(--rule));
		text-align: left;
		vertical-align: middle;
	}
	thead th {
		font-size: 0.95rem;
		font-weight: 700;
		letter-spacing: 0.02em;
		border-bottom: 2px solid var(--ink);
		width: 19%;
	}
	.ph {
		display: inline-flex;
		align-items: center;
		gap: 0.4em;
	}
	thead th:first-child {
		width: 24%;
	}
	thead th.ai {
		color: var(--neel);
	}
	tbody th {
		font-weight: 600;
		font-size: 1rem;
		white-space: nowrap;
	}
	tr.fam th {
		font-size: 0.75rem;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-3);
		padding-top: 0.8rem;
		padding-bottom: 0.2rem;
	}
	td {
		position: relative;
	}
	.bar {
		display: block;
		height: 0.7rem;
		background: color-mix(in oklab, var(--ink-3) 55%, transparent);
		border-radius: 1px;
		transition: width 0.5s ease;
		min-width: 1px;
	}
	td.ai .bar {
		background: color-mix(in oklab, var(--neel) 70%, transparent);
	}
	td.top .bar {
		background: var(--ink);
	}
	td.ai.top .bar {
		background: var(--neel);
	}
	.v {
		display: block;
		font-size: 1.15rem;
		line-height: 1;
		margin-top: 0.2rem;
		color: var(--ink-2);
	}
	td.top .v {
		color: var(--ink);
		font-weight: 600;
	}
	.na {
		color: var(--ink-3);
	}
	.emo {
		display: inline-block;
		width: 1.6em;
		color: var(--accent);
	}
</style>
