<!--
	Who labelled the Uli dataset, by language: the annotators who signed on, how many of them read
	each post, and how far they agreed. Numbers from the paper (Arora et al., WOAH 2024), Section 7 and
	Tables 4, 5 and 7.
	The portraits come from the site's face builder (InkPeople.svelte), with the story's plum and coral
	as spot colours. They stand for a group of people; none of them is a real annotator.
-->
<script lang="ts">
	import {
		backHair,
		bust,
		head,
		plait,
		type Person,
		type Wear
	} from '#lib/components/InkPeople.svelte';

	const plum = 'var(--accent)';
	const coral = 'var(--hot)';
	const ink = 'var(--ink-line)';

	/** `tilt` is the angle of the head; `flip` turns the person to face left. */
	type Sitter = Person & { wear: Wear; tilt?: number; flip?: boolean };

	const groups: {
		k: string;
		people: number;
		roster: Sitter[];
		posts: number;
		by: number[];
		alpha: number[];
		note: string;
	}[] = [
		{
			k: 'English',
			people: 7,
			roster: [
				{ hair: 'long', face: 'soft', nose: 'round', wear: { cut: 'dupatta', colour: plum } },
				{ hair: 'curly', glasses: 'round', tilt: 3, wear: { cut: 'shirt', print: 'check' } },
				{ hair: 'bob', nose: 'sharp', tilt: -3, wear: { cut: 'kurta', colour: coral } },
				{
					hair: 'fringe',
					face: 'soft',
					glasses: 'square',
					flip: true,
					wear: { cut: 'tee', print: 'stripe' }
				},
				{ hair: 'braid', cloth: coral, tilt: 2, wear: { cut: 'kurta', print: 'dots' } },
				{
					hair: 'crop',
					face: 'soft',
					nose: 'round',
					flip: true,
					wear: { cut: 'tee', colour: ink }
				},
				{ hair: 'wavy', glasses: 'round', tilt: -2, wear: { cut: 'hoodie', colour: plum } }
			],
			posts: 7638,
			by: [6035, 484, 1112, 7],
			alpha: [0.402, 0.258, 0.35],
			note: 'The largest group when the project began'
		},
		{
			k: 'Hindi',
			people: 6,
			roster: [
				{
					hair: 'bun',
					grey: true,
					face: 'soft',
					glasses: 'half',
					tilt: 3,
					wear: { cut: 'saree', colour: plum }
				},
				{ hair: 'scarf', cloth: coral, face: 'soft', wear: { cut: 'kurta', print: 'dots' } },
				{
					hair: 'bob',
					grey: true,
					nose: 'sharp',
					tilt: -3,
					flip: true,
					wear: { cut: 'shawl' }
				},
				{ hair: 'curly', nose: 'round', tilt: 2, wear: { cut: 'tee', colour: ink } },
				{
					hair: 'bun',
					glasses: 'square',
					earring: true,
					flip: true,
					wear: { cut: 'shirt', colour: coral }
				},
				{ hair: 'long', face: 'soft', tilt: -2, wear: { cut: 'dupatta', colour: plum } }
			],
			posts: 7714,
			by: [6074, 62, 1530, 46, 1],
			alpha: [0.396, 0.314, 0.501],
			note: 'Three senior and three early-career participants'
		},
		{
			k: 'Tamil',
			people: 6,
			roster: [
				{
					hair: 'bun',
					face: 'soft',
					nose: 'round',
					bindi: true,
					earring: true,
					wear: { cut: 'saree', colour: coral }
				},
				{
					hair: 'fringe',
					grey: true,
					glasses: 'round',
					tilt: 3,
					wear: { cut: 'kurta', colour: plum }
				},
				{ hair: 'wavy', nose: 'sharp', flip: true, wear: { cut: 'shirt', print: 'check' } },
				{
					hair: 'bun',
					grey: true,
					face: 'soft',
					bindi: true,
					tilt: -3,
					wear: { cut: 'saree' }
				},
				{ hair: 'swept', glasses: 'square', flip: true, wear: { cut: 'kurta', print: 'dots' } },
				{
					hair: 'braid',
					face: 'soft',
					cloth: coral,
					tilt: 2,
					wear: { cut: 'dupatta', colour: plum }
				}
			],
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
</script>

<div class="groups">
	{#each groups as g (g.k)}
		{@const vw = g.people * 40 + 8}
		<section class="g">
			<p class="lang ui">{g.k}</p>
			<div class="portrait-strip">
				<svg
					class="people"
					viewBox="0 0 {vw} 62"
					role="img"
					aria-label="{g.people} expert annotators for {g.k}"
				>
					<path d="M0 40 H{vw} V62 H0Z" fill="var(--accent)" opacity=".12" />
					<g filter="url(#ink-line-sm)">
						{#each g.roster as p, i (i)}
							<g
								transform="translate({24 + i * 40} {24.6 + ((i * 2) % 3) * 1.5}) scale({p.flip
									? -0.8
									: 0.8} 0.8)"
							>
								<g transform="rotate({p.tilt ?? 0} 0 14)">{@render backHair(p)}</g>
								{@render bust(p.wear)}
								{#if p.hair === 'braid'}{@render plait(p)}{/if}
								<g transform="rotate({p.tilt ?? 0} 0 14)">{@render head(p)}</g>
							</g>
						{/each}
					</g>
				</svg>
			</div>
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
		padding: 1rem 1rem 0.95rem;
		border: 1.5px solid var(--ink-line);
		border-radius: 12px;
		background: var(--card);
	}
	.lang {
		margin: 0 0 0.55rem;
		font-weight: 800;
		font-size: 1.1rem;
	}
	.portrait-strip {
		border: 1.5px solid var(--ink-line);
		border-radius: 7px;
		overflow: hidden;
		background: var(--ink-paper);
	}
	.people {
		display: block;
		width: 100%;
		height: auto;
	}
	.cap {
		margin: 0.55rem 0 0.1rem;
		font-size: 0.92rem;
	}
	.cap b {
		font-size: 1.25rem;
		font-weight: 800;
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
