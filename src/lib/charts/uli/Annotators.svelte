<!--
	Who labelled the Uli dataset, by language: the annotators who signed on, how many of them read
	each post, and how far they agreed. Numbers from the paper (Arora et al., WOAH 2024), Section 7 and
	Tables 4, 5 and 7.
-->
<script lang="ts">
	const groups = [
		{
			k: 'English',
			people: 7,
			posts: 7638,
			by: [6035, 484, 1112, 7],
			alpha: [0.402, 0.258, 0.35],
			note: 'The largest group when the project began'
		},
		{
			k: 'Hindi',
			people: 6,
			posts: 7714,
			by: [6074, 62, 1530, 46, 1],
			alpha: [0.396, 0.314, 0.501],
			note: 'Three senior and three early-career participants'
		},
		{
			k: 'Tamil',
			people: 6,
			posts: 7914,
			by: [6412, 13, 1086, 349, 48, 6],
			alpha: [0.488, 0.411, 0.721],
			note: 'More senior and middle-aged, and more spread across countries'
		}
	];
	const shades = [
		'var(--tattle-peach)',
		'var(--hl)',
		'var(--accent)',
		'var(--cool-2)',
		'var(--cool)',
		'var(--tattle-dark)'
	];
	const labels = [
		'Gendered abuse, not aimed',
		'Gendered abuse, if aimed',
		'Explicit or aggressive'
	];
	const f = (v: number) => v.toLocaleString('en-GB');
	// Simple person glyphs in Tattle's palette, so each group reads as people rather than a number.
	const tones = ['#e76d67', '#514e80', '#f3a444', '#7f7ab0', '#e99469', '#815089', '#4d5182'];
</script>

<div class="groups">
	{#each groups as g (g.k)}
		<section class="g">
			<p class="lang ui">{g.k}</p>
			<svg
				class="people"
				viewBox="0 0 {g.people * 30} 46"
				role="img"
				aria-label="{g.people} annotators"
			>
				{#each { length: g.people } as _, i (i)}
					<g transform="translate({i * 30 + 15} 0)" fill={tones[(i + g.k.length) % tones.length]}>
						<circle cx="0" cy="11" r="8" />
						<path d="M-13 46v-8c0-8 6-14 13-14s13 6 13 14v8z" />
					</g>
				{/each}
			</svg>
			<p class="cap ui"><b>{g.people}</b> annotators signed on</p>
			<p class="note">{g.note}</p>

			<p class="sub ui">{f(g.posts)} posts, by how many annotators read each</p>
			<div
				class="stack"
				role="img"
				aria-label="Posts by number of annotators: {g.by
					.map((n, i) => `${i + 1}: ${f(n)}`)
					.join(', ')}"
			>
				{#each g.by as n, i (i)}
					{#if n > 0}
						<span
							style:flex-grow={n}
							style:background={shades[i]}
							title="{i + 1} annotator{i ? 's' : ''}: {f(n)} posts"
						></span>
					{/if}
				{/each}
			</div>
			<p class="stack-k ui">
				<span>1: {f(g.by[0])}</span>
				<span>3+: {f(g.by.slice(2).reduce((a, b) => a + b, 0))}</span>
			</p>

			<p class="sub ui">Agreement among annotators (Krippendorff’s α)</p>
			<ul class="alpha">
				{#each g.alpha as a, i (i)}
					<li>
						<span class="al ui">{labels[i]}</span>
						<span class="at"><i style:width="{a * 100}%"></i></span>
						<b class="ui">{a.toFixed(2)}</b>
					</li>
				{/each}
			</ul>
		</section>
	{/each}
</div>
<p class="key ui">
	Bar colours: {#each ['1', '2', '3', '4', '5', '6'] as n, i (n)}<span>
			<i style:background={shades[i]}></i>{n}
		</span>{/each} annotators per post. α runs from 0 (chance) to 1 (full agreement).
</p>

<style>
	.groups {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 1rem;
	}
	@media (max-width: 52rem) {
		.groups {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.g {
		padding: 1rem 1rem 0.9rem;
		border: 1px solid var(--rule);
		border-radius: 12px;
		background: var(--card);
	}
	.lang {
		margin: 0 0 0.6rem;
		font-weight: 800;
		font-size: 1.1rem;
	}
	.people {
		display: block;
		height: 2.6rem;
		width: auto;
		max-width: 100%;
	}
	.cap {
		margin: 0.4rem 0 0.1rem;
		font-size: 0.9rem;
	}
	.cap b {
		font-size: 1.2rem;
	}
	.note {
		font-size: 0.85rem;
		line-height: 1.4;
		color: var(--ink-2);
		margin: 0 0 0.8rem;
		min-height: 2.4em;
	}
	.sub {
		font-size: 0.72rem;
		font-weight: 750;
		letter-spacing: 0.05em;
		text-transform: uppercase;
		color: var(--ink-3);
		margin: 0.6rem 0 0.3rem;
	}
	.stack {
		display: flex;
		height: 0.9rem;
		border-radius: 999px;
		overflow: hidden;
		gap: 1px;
	}
	.stack span {
		flex-basis: 0;
		min-width: 2px;
	}
	.stack-k {
		display: flex;
		justify-content: space-between;
		font-size: 0.75rem;
		color: var(--ink-3);
		margin: 0.2rem 0 0;
	}
	.alpha {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	.alpha li {
		display: grid;
		grid-template-columns: minmax(0, 1fr) 4rem 2.2rem;
		align-items: center;
		gap: 0.4rem;
		padding: 0.12rem 0;
	}
	.al {
		font-size: 0.8rem;
	}
	.at {
		height: 0.45rem;
		background: var(--paper-2);
		border-radius: 999px;
		overflow: hidden;
	}
	.at i {
		display: block;
		height: 100%;
		background: var(--cool);
	}
	.alpha b {
		font-size: 0.8rem;
		text-align: right;
	}
	.key {
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 0.6rem;
		align-items: center;
		font-size: 0.78rem;
		color: var(--ink-3);
		margin: 0.7rem 0 0;
	}
	.key i {
		display: inline-block;
		width: 0.7rem;
		height: 0.7rem;
		border-radius: 2px;
		margin-right: 0.2rem;
		vertical-align: -0.08em;
	}
</style>
