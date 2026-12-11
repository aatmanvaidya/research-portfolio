<!--
	How little of Common Crawl is in Indian languages: 1,000 squares for all of Common Crawl's pages,
	with the share in ten Indian languages filled in. Shares from Table 2 of "Analysis of Indic Language
	Capabilities in LLMs" (Vaidya et al., 2025).
-->
<script lang="ts">
	const langs = [
		['Hindi', 0.1967],
		['Bengali', 0.1075],
		['Tamil', 0.0439],
		['Urdu', 0.0298],
		['Malayalam', 0.0244],
		['Marathi', 0.0241],
		['Telugu', 0.0181],
		['Kannada', 0.0145],
		['Gujarati', 0.0113],
		['Assamese', 0.0023]
	] as const;
	const total = 0.4726;
	const N = 1000;
	const filled = (total / 100) * N; // 4.7 squares
	const cells = Array.from({ length: N }, (_, i) => Math.max(0, Math.min(1, filled - i)));
	const max = langs[0][1];
</script>

<div class="gap">
	<div
		class="waffle"
		role="img"
		aria-label="Of every 1,000 Common Crawl web pages, fewer than 5 are in an Indian language."
	>
		{#each cells as c, i (i)}
			<span class:on={c > 0} style:--f={c}></span>
		{/each}
	</div>
	<div class="side">
		<p class="big ui"><b>4.7</b> of every 1,000</p>
		<p class="say">
			web pages in Common Crawl are in one of these ten Indian languages, together spoken by well
			over a billion people.
		</p>
		<ul>
			{#each langs as [l, v] (l)}
				<li>
					<span class="l ui">{l}</span>
					<span class="t"><i style:width="{(v / max) * 100}%"></i></span>
					<span class="v ui">{v.toFixed(3)}%</span>
				</li>
			{/each}
		</ul>
	</div>
</div>

<style>
	.gap {
		display: grid;
		grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr);
		gap: 1.25rem 2rem;
		align-items: start;
	}
	@media (max-width: 48rem) {
		.gap {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.waffle {
		display: grid;
		grid-template-columns: repeat(40, 1fr);
		gap: 2px;
	}
	.waffle span {
		aspect-ratio: 1;
		background: var(--rule-2);
		border-radius: 1px;
	}
	.waffle span.on {
		background: linear-gradient(
			90deg,
			var(--accent) calc(var(--f) * 100%),
			var(--rule-2) calc(var(--f) * 100%)
		);
	}
	.big {
		margin: 0;
		font-size: 1.1rem;
		font-weight: 650;
	}
	.big b {
		font-size: 2.2rem;
		font-weight: 800;
		color: var(--accent);
		margin-right: 0.2rem;
	}
	.say {
		font-size: 0.95rem;
		line-height: 1.5;
		color: var(--ink-2);
		margin: 0.2rem 0 0.8rem;
	}
	ul {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	li {
		display: grid;
		grid-template-columns: 5.5rem minmax(0, 1fr) 3.6rem;
		align-items: center;
		gap: 0.5rem;
		padding: 0.12rem 0;
	}
	.l {
		font-size: 0.85rem;
		font-weight: 600;
	}
	.t {
		height: 0.55rem;
		background: var(--paper-2);
		border-radius: 999px;
		overflow: hidden;
	}
	.t i {
		display: block;
		height: 100%;
		background: var(--cool-2);
		border-radius: 999px;
	}
	.v {
		font-size: 0.78rem;
		text-align: right;
		color: var(--ink-2);
		font-variant-numeric: tabular-nums;
	}
</style>
