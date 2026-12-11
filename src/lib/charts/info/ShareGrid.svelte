<!-- Topic and intent shares by platform, as a ledger of bars. The toggle is the finding:
     by topic the platforms look alike, by intent they split. -->
<script lang="ts">
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import info from '#lib/data/info.json';
	import { intentIcon, intents, platforms, topicIcon } from './intents.ts';

	type Shares = Record<string, Record<string, number>>;
	let mode = $state<'topic' | 'intent'>('topic');
	const groups = [
		{
			key: 'topic',
			title: 'By topic',
			subtitle: 'Technology is prominent across platforms.',
			src: info.topics as Shares,
			rows: Object.keys(info.topics.chatgpt)
				.filter((t) => t !== 'Miscellaneous')
				.map((k) => ({ k, family: '' }))
		},
		{
			key: 'intent',
			title: 'By what people want',
			subtitle: 'Platforms diverge when grouped by what people want.',
			src: info.shares as Shares,
			rows: intents.map((i) => ({ k: i.k as string, family: i.family as string }))
		}
	];
	const group = $derived(groups[mode === 'topic' ? 0 : 1]);
	const rowMax = (src: Shares, k: string) => Math.max(...platforms.map((p) => src[p.k][k] ?? 0));
</script>

<div class="controls">
	<div class="toggle" role="group" aria-label="Group requests by">
		{#each groups as option (option.key)}
			<button
				type="button"
				aria-pressed={mode === option.key}
				onclick={() => (mode = option.key === 'topic' ? 'topic' : 'intent')}
			>
				{option.title}
			</button>
		{/each}
	</div>
	<p class="say" aria-live="polite">{group.subtitle}</p>
</div>
<div class="matrix-panel">
	<div class="scroll">
		<table class="grid">
			<thead>
				<tr>
					<th scope="col">{group.key === 'topic' ? 'Topic' : 'Intent'}</th>
					{#each platforms as p (p.k)}<th scope="col" class:ai={p.ai}>
							<span class="ph">
								<BrandIcon name={p.brand} tint />{p.label.replace(' Search', '')}
							</span>
						</th>{/each}
				</tr>
			</thead>
			<tbody>
				{#each group.rows as r, i (r.k)}
					{@const I = group.key === 'topic' ? topicIcon[r.k] : intentIcon(r.k)}
					{#if r.family && r.family !== group.rows[i - 1]?.family}<tr class="fam">
							<th colspan="5" scope="rowgroup">{r.family}</th>
						</tr>{/if}
					<tr>
						<th scope="row">
							<span class="emo">
								{#if I}<I class="icon" aria-hidden="true" />{/if}
							</span>{r.k}
						</th>
						{#each platforms as p (p.k)}
							{@const v = group.src[p.k][r.k]}
							<td class:ai={p.ai} class:top={v !== undefined && v === rowMax(group.src, r.k)}>
								{#if v === undefined}<span class="na">–</span>{:else}<span
										class="bar"
										style:width={v + '%'}
									></span><span class="v num">
										{v < 1 ? v.toFixed(1) : Math.round(v)}%
									</span>{/if}
							</td>
						{/each}
					</tr>
				{/each}
			</tbody>
		</table>
	</div>
</div>
<p class="fig-note">
	Both views use the same 0–100% bar scale. Mean share of each participant’s requests for the paired
	cohort of {info.cohort.paired} people; Gemini and YouTube where those archives were donated. Miscellaneous
	topics omitted. Bold: largest platform share in the row. A dash denotes an unavailable category.
</p>

<style>
	.controls {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.6rem 1.2rem;
		margin-bottom: 0.8rem;
	}
	.matrix-panel {
		min-width: 0;
	}
	.say {
		margin: 0;
		font-size: 0.98rem;
		color: var(--ink-2);
		flex: 1 1 18rem;
	}
	.scroll {
		overflow-x: auto;
	}
	.grid {
		width: 100%;
		border-collapse: collapse;
		table-layout: fixed;
		font-family: var(--f-ui);
		background: var(--card);
		border: 1px solid var(--rule);
	}
	th,
	td {
		padding: 0.45rem 0.6rem;
		border-bottom: 1px solid var(--rule-2);
		text-align: left;
		vertical-align: middle;
	}
	thead th {
		font-size: 0.9rem;
		border-bottom: 2px solid var(--ink);
		width: 18%;
	}
	thead th:first-child {
		width: 28%;
	}
	.ph {
		display: flex;
		flex-wrap: wrap;
		gap: 0.35rem;
		align-items: center;
		overflow-wrap: anywhere;
	}
	thead th.ai {
		color: var(--accent-text);
	}
	tbody th {
		font-size: 0.95rem;
		line-height: 1.2;
		font-weight: 650;
		overflow-wrap: anywhere;
	}
	tr.fam th {
		font-size: 0.68rem;
		text-transform: uppercase;
		letter-spacing: 0.06em;
		color: var(--ink-3);
	}
	.bar {
		display: block;
		height: 8px;
		background: var(--ink-3);
		border-radius: 1px;
	}
	td.ai .bar {
		background: var(--accent);
	}
	.v {
		display: block;
		font-size: 1rem;
		line-height: 1.1;
		margin-top: 0.2rem;
		color: var(--ink-2);
	}
	td.top .v {
		font-weight: 800;
		color: var(--ink);
	}
	.na {
		color: var(--ink-3);
	}
	.emo {
		display: inline-block;
		margin-right: 0.18rem;
		color: var(--accent-text);
	}
	@media (max-width: 32rem) {
		thead th:first-child {
			width: 36%;
		}
		thead th {
			width: 16%;
		}
		.ph {
			flex-direction: column;
			align-items: flex-start;
			gap: 0.2rem;
		}
		.bar {
			height: 5px;
		}
		.emo {
			display: none;
		}
		thead th {
			font-size: 0.64rem;
		}
		tbody th {
			font-size: 0.73rem;
		}
		.v {
			font-size: 0.75rem;
		}
		th,
		td {
			padding: 0.3rem 0.2rem;
		}
	}
</style>
