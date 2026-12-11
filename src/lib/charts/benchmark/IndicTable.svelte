<!--
	Speakers, web-corpus share and evaluated LLM capabilities across 12 Indian languages, from
	Tables 1, 2 and 4 of Vaidya et al., "Analysis of Indic Language Capabilities in LLMs" (arXiv:2501.13912, 2025).
-->
<script lang="ts">
	type Tier = 'High' | 'Medium' | 'Low';
	type Row = {
		lang: string;
		speakersM: number;
		wiki: number;
		cc: number | null;
		nlu: Tier;
		nlg: Tier;
		top5?: boolean;
	};

	// Ordered by number of speakers in India (Census 2011), matching Table 4 of the paper.
	const rows: Row[] = [
		{
			lang: 'Hindi',
			speakersM: 528.3,
			wiki: 0.256,
			cc: 0.1967,
			nlu: 'High',
			nlg: 'High',
			top5: true
		},
		{
			lang: 'Bengali',
			speakersM: 97.2,
			wiki: 0.25,
			cc: 0.1075,
			nlu: 'High',
			nlg: 'High',
			top5: true
		},
		{
			lang: 'Marathi',
			speakersM: 83.0,
			wiki: 0.154,
			cc: 0.0241,
			nlu: 'High',
			nlg: 'High',
			top5: true
		},
		{
			lang: 'Telugu',
			speakersM: 81.1,
			wiki: 0.159,
			cc: 0.0181,
			nlu: 'High',
			nlg: 'High',
			top5: true
		},
		{
			lang: 'Tamil',
			speakersM: 69.0,
			wiki: 0.265,
			cc: 0.0439,
			nlu: 'High',
			nlg: 'High',
			top5: true
		},
		{ lang: 'Gujarati', speakersM: 55.5, wiki: 0.048, cc: 0.0113, nlu: 'Medium', nlg: 'Medium' },
		{ lang: 'Urdu', speakersM: 50.8, wiki: 0.336, cc: 0.0298, nlu: 'High', nlg: 'High' },
		{ lang: 'Kannada', speakersM: 43.7, wiki: 0.052, cc: 0.0145, nlu: 'Medium', nlg: 'Medium' },
		{ lang: 'Oriya (Odia)', speakersM: 37.5, wiki: 0.029, cc: null, nlu: 'Low', nlg: 'Low' },
		{ lang: 'Malayalam', speakersM: 34.8, wiki: 0.135, cc: 0.0244, nlu: 'Medium', nlg: 'Medium' },
		{ lang: 'Punjabi', speakersM: 33.1, wiki: 0.086, cc: null, nlu: 'Low', nlg: 'Low' },
		{ lang: 'Assamese', speakersM: 15.3, wiki: 0.022, cc: 0.0023, nlu: 'Medium', nlg: 'Medium' }
	];

	const maxSpk = rows[0].speakersM;
</script>

<div class="indic-wrap">
	<ul class="summary ui">
		<li>
			<b class="num">28 <small>of 400+</small></b>
			<span>
				LLMs surveyed had documented support for any Indian language (across 14 organisations)
			</span>
		</li>
		<li>
			<b class="num">10</b>
			<span>
				Indic-specific models; all 10 cover Hindi, while most omit open training-data licences
			</span>
		</li>
		<li>
			<b class="num">Top 5</b>
			<span>languages where speaker population and high NLU/NLG performance clearly align</span>
		</li>
	</ul>

	<div class="scroll">
		<table class="ledger indic">
			<thead>
				<tr>
					<th>Language</th>
					<th>Speakers in India</th>
					<th class="r">Wikipedia</th>
					<th class="r">Common Crawl</th>
					<th>Understanding</th>
					<th>Generation</th>
				</tr>
			</thead>
			<tbody>
				{#each rows as r, i (r.lang)}
					<tr class:top5={r.top5} class:cutoff={i === 4}>
						<th scope="row">
							<span class="lname">
								{r.lang}
								{#if r.top5}<span class="rec ui">Benchmark pick</span>{/if}
							</span>
						</th>
						<td data-label="Speakers in India">
							<div class="spk">
								<span class="bar"><i style:width="{(r.speakersM / maxSpk) * 100}%"></i></span>
								<span class="num">{r.speakersM.toFixed(1)}M</span>
							</div>
						</td>
						<td class="n" data-label="Wikipedia">{r.wiki.toFixed(3)}%</td>
						<td class="n" data-label="Common Crawl">
							{r.cc !== null ? `${r.cc.toFixed(3)}%` : '–'}
						</td>
						<td data-label="Understanding">
							<span class="tier ui {r.nlu.toLowerCase()}">{r.nlu}</span>
						</td>
						<td data-label="Generation">
							<span class="tier ui {r.nlg.toLowerCase()}">{r.nlg}</span>
						</td>
					</tr>
				{/each}
			</tbody>
		</table>
	</div>

	<p class="fig-note">
		Source: Tables 1, 2 and 4 of Vaidya et al. (2025); speaker counts from the 2011 Census of India.
		Capability buckets (High, Medium, Low) summarize relative performance across 14 published Indic
		evaluation studies — all 12 languages still trail English substantially. Dashed rule separates
		the five recommended benchmark languages from languages where population and model performance
		diverge.
	</p>
</div>

<style>
	.summary {
		list-style: none;
		margin: 0 0 1rem;
		padding: 0;
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 0.75rem;
	}
	@media (max-width: 48rem) {
		.summary {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.summary li {
		padding: 0.85rem 1rem;
		background: var(--card);
		border: 1.5px solid var(--ink-line);
		border-top: 4px solid var(--accent);
		border-radius: 10px;
		display: flex;
		flex-direction: column;
		gap: 0.25rem;
	}
	.summary b {
		font-size: 1.65rem;
		font-weight: 800;
		color: var(--ink);
	}
	.summary b small {
		font-size: 0.95rem;
		font-weight: 650;
		color: var(--ink-3);
	}
	.summary span {
		font-size: 0.85rem;
		line-height: 1.4;
		color: var(--ink-2);
	}
	.scroll {
		overflow-x: auto;
		background: var(--card);
		border: 1.5px solid var(--ink-line);
		border-radius: 10px;
		padding: 0.2rem 0.6rem 0.4rem;
	}
	.indic {
		min-width: 39rem;
	}
	.indic th.r {
		text-align: right;
	}
	.indic tbody th {
		font-size: 0.92rem;
		font-weight: 700;
		color: var(--ink);
		letter-spacing: 0;
		text-transform: none;
		border-bottom: 1px solid var(--rule-2);
	}
	.cutoff th,
	.cutoff td {
		border-bottom: 2px dashed var(--accent) !important;
	}
	.lname {
		display: inline-flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.4rem;
	}
	.rec {
		font-size: 0.68rem;
		font-weight: 800;
		letter-spacing: 0.05em;
		text-transform: uppercase;
		padding: 0.18em 0.5em;
		border-radius: 999px;
		background: var(--accent-soft);
		color: var(--accent-text);
	}
	.spk {
		display: grid;
		grid-template-columns: minmax(4.5rem, 1fr) 3.8rem;
		align-items: center;
		gap: 0.5rem;
	}
	.bar {
		height: 0.55rem;
		background: var(--paper-2);
		border-radius: 999px;
		overflow: hidden;
	}
	.bar i {
		display: block;
		height: 100%;
		background: var(--cool-2);
		border-radius: 999px;
	}
	.top5 .bar i {
		background: var(--accent);
	}
	.spk .num {
		text-align: right;
		font-size: 0.86rem;
		font-weight: 700;
	}
	.tier {
		display: inline-block;
		font-size: 0.76rem;
		font-weight: 800;
		padding: 0.22em 0.6em;
		border-radius: 999px;
	}
	.tier.high {
		background: color-mix(in oklab, var(--good) 18%, white);
		color: #055b3c;
	}
	.tier.medium {
		background: color-mix(in oklab, var(--hl) 55%, white);
		color: #6b4700;
	}
	.tier.low {
		background: color-mix(in oklab, var(--hot) 22%, white);
		color: #8f221d;
	}

	@media (max-width: 48rem) {
		.scroll {
			padding: 0;
			border: 0;
			background: transparent;
			border-radius: 0;
		}
		.indic {
			min-width: 0;
			display: block;
		}
		.indic thead {
			position: absolute;
			width: 1px;
			height: 1px;
			overflow: hidden;
			clip: rect(0, 0, 0, 0);
		}
		.indic tbody {
			display: grid;
			gap: 0.65rem;
		}
		.indic tr {
			display: grid;
			grid-template-columns: repeat(2, minmax(0, 1fr));
			border: 1px solid var(--rule);
			background: var(--card);
			padding: 0.7rem;
			border-radius: 5px;
			gap: 0.3rem;
		}
		.indic tbody th {
			grid-column: 1/-1;
			border-bottom: 1px solid var(--rule);
			padding: 0.2rem 0.3rem 0.45rem;
		}
		.indic td {
			display: block;
			border: 0;
			padding: 0.3rem;
			font-size: 0.85rem;
			min-width: 0;
			text-align: left;
		}
		.indic td:before {
			content: attr(data-label);
			display: block;
			color: var(--ink-3);
			font-size: 0.68rem;
			line-height: 1.2;
			font-weight: 600;
			margin-bottom: 0.2rem;
		}
		.indic td:nth-child(2) {
			grid-column: 1/-1;
		}
		.indic tr.cutoff td,
		.indic tr.cutoff th {
			border-bottom: 0 !important;
		}
		.indic tr.cutoff {
			border-bottom: 2px dashed var(--accent);
		}
		.spk {
			grid-template-columns: minmax(0, 1fr) auto;
		}
	}
</style>
