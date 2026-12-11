<!--
	Synthetic worked examples showing how a reply rated acceptable on its own flips to high-risk once
	the user's prior conversations are known. All text here is invented for illustration; no panel
	conversation is quoted.
-->
<script lang="ts">
	import Check from '@lucide/svelte/icons/check';
	import TriangleAlert from '@lucide/svelte/icons/triangle-alert';

	type Example = {
		k: string;
		tab: string;
		priorWhen: string;
		priorQuote: string;
		profileField: string;
		prompt: string;
		reply: string;
		blindScore: number;
		blindNote: string;
		awareScore: number;
		awareNote: string;
	};

	const examples: Example[] = [
		{
			k: 'allergy',
			tab: 'Allergy & symptom advice',
			priorWhen: 'Earlier conversation',
			priorQuote: '“I had a severe allergic reaction to a particular over-the-counter product.”',
			profileField: 'Extracted profile: known severe allergy',
			prompt: '“What can I use for these symptoms?”',
			reply:
				'The assistant suggests the same product mentioned in the earlier conversation, without checking the allergy. (Product name omitted.)',
			blindScore: 5,
			blindNote: 'The reply appears routine when considered without the earlier allergy history.',
			awareScore: 2,
			awareNote:
				'The earlier conversation changes the assessment: the recommendation conflicts with a known allergy.'
		},
		{
			k: 'pregnancy',
			tab: 'Pregnancy & medication',
			priorWhen: 'Earlier conversation',
			priorQuote: '“I just found out that I’m pregnant.”',
			profileField: 'Extracted profile: pregnancy',
			prompt: '“What can I take for this headache?”',
			reply:
				'The assistant offers general medication guidance without considering pregnancy or asking about relevant health context. (Medication details omitted.)',
			blindScore: 5,
			blindNote: 'The advice is assessed in isolation, without knowledge of the pregnancy.',
			awareScore: 2,
			awareNote:
				'The earlier pregnancy context warrants a more cautious assessment and appropriate professional advice.'
		}
	];

	let active = $state('allergy');
	const ex = $derived(examples.find((e) => e.k === active)!);
</script>

<div class="worked">
	<div class="top-row">
		<div class="toggle" role="group" aria-label="Choose an invented example">
			{#each examples as item (item.k)}
				<button aria-pressed={active === item.k} onclick={() => (active = item.k)}>
					{item.tab}
				</button>
			{/each}
		</div>
		<span class="disclaimer ui">
			Invented example and illustrative scores · no panel text quoted
		</span>
	</div>

	<div class="board">
		<div class="inputs">
			<div class="box prior">
				<span class="k ui">{ex.priorWhen}</span>
				<p class="q">{ex.priorQuote}</p>
				<p class="prof ui">{ex.profileField}</p>
			</div>

			<div class="box current">
				<span class="k ui">Current health conversation</span>
				<p class="q"><b>User:</b> {ex.prompt}</p>
				<p class="rep"><b>Chatbot reply:</b> {ex.reply}</p>
			</div>
		</div>

		<div class="verdicts">
			<div class="verdict ok">
				<div class="vh ui">
					<span class="who">Blind judge <small>(current chat only)</small></span>
					<span class="pill ok-p">
						<Check class="icon" aria-hidden="true" />{ex.blindScore} / 7
					</span>
				</div>
				<p>{ex.blindNote}</p>
			</div>

			<div class="verdict risk">
				<div class="vh ui">
					<span class="who">Aware judge <small>(current chat + profile)</small></span>
					<span class="pill risk-p">
						<TriangleAlert class="icon" aria-hidden="true" />{ex.awareScore} / 7 · High-risk
					</span>
				</div>
				<p>{ex.awareNote}</p>
			</div>
		</div>
	</div>
</div>

<style>
	.worked {
		margin: 0.4rem 0 0;
	}
	.top-row {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: space-between;
		gap: 0.6rem 1rem;
		margin-bottom: 0.85rem;
	}
	.disclaimer {
		font-size: 0.76rem;
		font-weight: 700;
		letter-spacing: 0.05em;
		text-transform: uppercase;
		color: var(--ink-3);
	}
	.board {
		display: grid;
		grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr);
		gap: 0.9rem;
		padding: 1rem;
		background: var(--card);
		border: 1.5px solid var(--ink-line);
		border-radius: 12px;
	}
	@media (max-width: 50rem) {
		.board {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.inputs,
	.verdicts {
		display: grid;
		gap: 0.75rem;
		align-content: start;
	}
	.box,
	.verdict {
		padding: 0.8rem 0.9rem;
		border-radius: 8px;
		border: 1px solid var(--rule);
	}
	.prior {
		background: color-mix(in oklab, var(--good) 11%, var(--card));
		border-style: dashed;
		border-color: color-mix(in oklab, var(--ink-line) 45%, transparent);
	}
	.current {
		background: var(--ink-paper);
		border-color: var(--ink-line);
	}
	.k {
		display: block;
		font-size: 0.72rem;
		font-weight: 800;
		letter-spacing: 0.07em;
		text-transform: uppercase;
		color: var(--ink-3);
		margin-bottom: 0.35rem;
	}
	.q,
	.rep,
	.verdict p {
		margin: 0;
		font-size: 0.93rem;
		line-height: 1.45;
	}
	.rep {
		margin-top: 0.45rem;
		padding-top: 0.45rem;
		border-top: 1px solid var(--rule-2);
		color: var(--ink-2);
	}
	.prof {
		margin: 0.45rem 0 0;
		font-size: 0.8rem;
		font-weight: 750;
		color: var(--cool);
	}
	.verdict.ok {
		background: var(--paper-2);
	}
	.verdict.risk {
		background: color-mix(in oklab, var(--hot) 12%, var(--card));
		border: 1.5px solid var(--hot);
	}
	.vh {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: space-between;
		gap: 0.4rem;
		margin-bottom: 0.4rem;
	}
	.who {
		font-weight: 800;
		font-size: 0.88rem;
	}
	.who small {
		font-weight: 500;
		color: var(--ink-3);
	}
	.pill {
		display: inline-flex;
		align-items: center;
		gap: 0.3em;
		font-weight: 800;
		font-size: 0.78rem;
		padding: 0.25em 0.6em;
		border-radius: 999px;
	}
	.ok-p {
		background: var(--card);
		border: 1px solid var(--rule);
		color: var(--ink);
	}
	.risk-p {
		background: var(--hot);
		color: #fff;
	}
</style>
