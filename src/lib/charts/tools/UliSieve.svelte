<!-- The Uli dataset (Arora et al., WOAH 2024): from 1.3M scraped tweets to the posts experts labelled, and how often
     the verdict depended on who a post was aimed at. Numbers from the paper's tables 4 and 6. -->
<script lang="ts">
	const langs = [
		{ k: 'English', n: 7638, split: 1342 },
		{ k: 'Hindi', n: 7714, split: 3094 },
		{ k: 'Tamil', n: 7914, split: 1622 }
	];
	const total = langs.reduce((a, l) => a + l.n, 0);
	const split = langs.reduce((a, l) => a + l.split, 0);
	const f = (v: number) => v.toLocaleString('en-GB');
</script>

<ol class="sieve">
	<li>
		<b class="num">1.3 million</b>
		<span>
			public tweets, 2018 to 2021, found three ways: slurs crowdsourced from activists, accounts
			known for abuse, and replies to prominent women
		</span>
	</li>
	<li>
		<b class="num">{f(total)}</b>
		<span>
			posts read and labelled by activists and researchers who are women or queer, sampled so that
			abuse is not drowned out
		</span>
	</li>
	<li class="hot">
		<b class="num">{f(split)}</b>
		<span>
			posts where an annotator gave a different answer depending on whether the post was aimed at a
			woman or queer person
		</span>
	</li>
</ol>

<div class="langs">
	<p class="fig-title">Posts where the target changed the verdict, by language</p>
	{#each langs as l (l.k)}
		<div class="row">
			<span class="ui l">{l.k}<small>{f(l.n)} posts</small></span>
			<span class="t" role="img" aria-label="{l.k}: {Math.round((l.split / l.n) * 100)} percent">
				{#each { length: 20 } as _, i (i)}
					<i class:on={i < Math.round((l.split / l.n) * 20)}></i>
				{/each}
			</span>
			<span class="num v">{Math.round((l.split / l.n) * 100)}%</span>
		</div>
	{/each}
	<p class="fig-note">
		Each square is 5% of a language’s labelled posts. A post counts if at least one annotator
		answered the two “is it gendered abuse?” questions differently.
	</p>
</div>

<style>
	.sieve {
		list-style: none;
		margin: 0;
		padding: 0;
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 0;
	}
	.sieve li {
		position: relative;
		padding: 1rem 1.6rem 1rem 1rem;
		background: var(--card);
		border: 1px solid var(--rule);
		clip-path: polygon(
			0 0,
			calc(100% - 1.1rem) 0,
			100% 50%,
			calc(100% - 1.1rem) 100%,
			0 100%,
			1.1rem 50%
		);
		margin-left: -0.6rem;
		padding-left: 1.9rem;
	}
	.sieve li:first-child {
		clip-path: polygon(0 0, calc(100% - 1.1rem) 0, 100% 50%, calc(100% - 1.1rem) 100%, 0 100%);
		margin-left: 0;
		padding-left: 1rem;
	}
	.sieve li:nth-child(2) {
		background: color-mix(in oklab, var(--accent) 10%, var(--card));
	}
	.sieve li.hot {
		background: color-mix(in oklab, var(--accent) 24%, var(--card));
	}
	.sieve b {
		display: block;
		font-size: 2.2rem;
		line-height: 1;
		font-weight: 500;
		margin-bottom: 0.35rem;
	}
	.sieve span {
		font-size: 0.95rem;
		line-height: 1.4;
		display: block;
	}
	.langs {
		margin-top: 1.8rem;
		max-width: 40rem;
	}
	.row {
		display: grid;
		grid-template-columns: 6.5rem minmax(0, 1fr) 3rem;
		gap: 0.9rem;
		align-items: center;
		padding: 0.3rem 0;
	}
	.l {
		display: flex;
		flex-direction: column;
		font-weight: 600;
		line-height: 1.15;
	}
	.l small {
		font-weight: 400;
		font-size: 0.8rem;
		color: var(--ink-3);
	}
	.t {
		display: grid;
		grid-template-columns: repeat(20, minmax(0, 1fr));
		gap: 3px;
	}
	.t i {
		aspect-ratio: 1;
		max-height: 1.4rem;
		border: 1px solid color-mix(in oklab, var(--ink) 25%, transparent);
	}
	.t i.on {
		background: var(--accent);
		border-color: var(--accent);
	}
	.v {
		font-size: 1.4rem;
		text-align: right;
	}
	@media (max-width: 700px) {
		.sieve {
			grid-template-columns: minmax(0, 1fr);
			gap: 0.4rem;
		}
		.sieve li,
		.sieve li:first-child {
			clip-path: none;
			margin-left: 0;
			padding-left: 1rem;
		}
	}
</style>
