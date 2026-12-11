<!--
	Who labelled the Uli dataset, by language: the annotators who signed on, how many of them read
	each post, and how far they agreed. Numbers from the paper (Arora et al., WOAH 2024), Section 7 and
	Tables 4, 5 and 7.
	Portraits are drawn in pen and ink after Votes in a Name (InkDefs.svelte): three-quarter heads,
	hatched and checked garments, and the story's plum/coral spot accents.
-->
<script lang="ts">
	type PersonSpec = {
		hair: 'bun' | 'long' | 'braid' | 'crop' | 'bob' | 'part' | 'senior';
		glasses?: 'round' | 'rect';
		garment: 'dupatta' | 'kurta' | 'collar' | 'shawl';
		spot?: boolean;
		bindi?: boolean;
		flip?: boolean;
	};

	const groups: {
		k: string;
		people: number;
		roster: PersonSpec[];
		posts: number;
		by: number[];
		alpha: number[];
		note: string;
	}[] = [
		{
			k: 'English',
			people: 7,
			roster: [
				{ hair: 'long', garment: 'dupatta', spot: true, bindi: true },
				{ hair: 'crop', glasses: 'round', garment: 'collar' },
				{ hair: 'bun', garment: 'kurta', bindi: true },
				{ hair: 'bob', glasses: 'rect', garment: 'shawl', spot: true, flip: true },
				{ hair: 'braid', garment: 'dupatta' },
				{ hair: 'part', glasses: 'round', garment: 'kurta', flip: true },
				{ hair: 'long', garment: 'collar', spot: true }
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
				{ hair: 'senior', glasses: 'rect', garment: 'shawl', spot: true, bindi: true },
				{ hair: 'braid', garment: 'dupatta', bindi: true },
				{ hair: 'senior', glasses: 'round', garment: 'kurta', flip: true },
				{ hair: 'crop', garment: 'collar', spot: true },
				{ hair: 'bun', glasses: 'round', garment: 'dupatta', flip: true, bindi: true },
				{ hair: 'bob', garment: 'kurta' }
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
				{ hair: 'bun', garment: 'dupatta', spot: true, bindi: true },
				{ hair: 'senior', glasses: 'round', garment: 'shawl', bindi: true },
				{ hair: 'long', glasses: 'rect', garment: 'kurta', flip: true },
				{ hair: 'senior', garment: 'dupatta', spot: true, bindi: true },
				{ hair: 'part', glasses: 'round', garment: 'collar', flip: true },
				{ hair: 'braid', garment: 'kurta', bindi: true }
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

{#snippet bust(p: PersonSpec)}
	<!-- Shoulders and garment, centred at x=0, bottom at y=58 -->
	{#if p.garment === 'dupatta'}
		<path
			d="M-16 58 L-15 39 Q-14 34 -7 33 L7 33 Q14 34 15 39 L16 58 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.7"
		/>
		<path
			d="M-15 37 Q0 51 15 37 L14 45 Q0 58 -14 45 Z"
			fill={p.spot ? 'var(--accent)' : 'var(--hot)'}
			stroke="var(--ink-line)"
			stroke-width="1.5"
		/>
		<path
			d="M-15 37 Q0 51 15 37 L14 45 Q0 58 -14 45 Z"
			fill="url(#ink-hatch-wide)"
			opacity="0.45"
		/>
	{:else if p.garment === 'shawl'}
		<path
			d="M-17 58 L-15 38 Q-13 33 -6 33 L6 33 Q13 33 15 38 L17 58 Z"
			fill={p.spot ? 'var(--accent)' : 'var(--ink-paper)'}
			stroke="var(--ink-line)"
			stroke-width="1.7"
		/>
		<path
			d="M-17 58 L-15 38 Q-13 33 -6 33 L6 33 Q13 33 15 38 L17 58 Z"
			fill="url(#ink-cross)"
			opacity={p.spot ? '0.4' : '0.75'}
		/>
		<path
			d="M-6 33 L0 44 L6 33"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.4"
		/>
	{:else if p.garment === 'collar'}
		<path
			d="M-16 58 L-15 39 Q-14 34 -7 33 L7 33 Q14 34 15 39 L16 58 Z"
			fill={p.spot ? 'var(--hot)' : 'var(--ink-paper)'}
			stroke="var(--ink-line)"
			stroke-width="1.7"
		/>
		{#if !p.spot}
			<path d="M-16 58 L-15 39 Q-14 34 -7 33 L7 33 Q14 34 15 39 L16 58 Z" fill="url(#ink-check)" />
		{/if}
		<path
			d="M-6 33 L0 40 L6 33 L3.5 31 L0 35.5 L-3.5 31 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.3"
		/>
		<line x1="0" y1="40" x2="0" y2="58" stroke="var(--ink-line)" stroke-width="1.2" />
	{:else}
		<path
			d="M-16 58 L-15 39 Q-14 34 -7 33 L7 33 Q14 34 15 39 L16 58 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.7"
		/>
		<path
			d="M-16 58 L-15 39 Q-14 34 -7 33 L7 33 Q14 34 15 39 L16 58 Z"
			fill="url(#ink-hatch-wide)"
			opacity="0.7"
		/>
		<path d="M-5 33 Q0 41 5 33" fill="none" stroke="var(--ink-line)" stroke-width="1.4" />
	{/if}

	<!-- Back hair (behind neck & face) -->
	<g transform="translate(0 19)">
		{#if p.hair === 'long'}
			<path
				d="M-10 -5 C-13 -16 9 -18 11 -5 C12 3 11.5 11 14 23 Q0 27 -13 23 C-11.5 12 -11.5 2 -10 -5 Z"
				fill="var(--ink-line)"
			/>
		{:else if p.hair === 'bun' || p.hair === 'senior'}
			<circle
				cx="-11.5"
				cy="2"
				r="5.2"
				fill={p.hair === 'senior' ? 'var(--ink-paper)' : 'var(--ink-line)'}
				stroke="var(--ink-line)"
				stroke-width="1.6"
			/>
			{#if p.hair === 'senior'}
				<circle cx="-11.5" cy="2" r="5.2" fill="url(#ink-hatch-fine)" />
			{/if}
		{:else if p.hair === 'braid'}
			<path d="M-9 3 C-12 10 -12 19 -10 27 C-8 27 -6.5 20 -6.5 12 Z" fill="var(--ink-line)" />
			<circle cx="-10" cy="28" r="2" fill="var(--hot)" stroke="var(--ink-line)" stroke-width="1" />
		{:else if p.hair === 'bob'}
			<path
				d="M-11 -4 C-13 -15 9 -17 11 -4 C12 3 12 9 10 13 Q0 16 -11 13 C-12.5 8 -12 1 -11 -4 Z"
				fill="var(--ink-line)"
			/>
		{/if}

		<!-- Neck -->
		<path d="M-4.5 7 L4 8.5 L4.5 16 L-5 16 Z" fill="var(--ink-paper)" />
		<path
			d="M-4.5 7 L-5 16 M4 8.5 L4.5 16"
			fill="none"
			stroke="var(--ink-line)"
			stroke-width="1.5"
		/>

		<!-- Ear on far side -->
		<path
			d="M-7.8 -1 C-11.8 -2.5 -12 4.5 -7.5 5 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.5"
		/>
		<circle
			cx="-9.2"
			cy="5.5"
			r="1.3"
			fill="var(--hot)"
			stroke="var(--ink-line)"
			stroke-width="0.8"
		/>

		<!-- Three-quarter Votes-in-a-Name face -->
		<path
			d="M-7.5 -8 C-6.8 -13.5 4.5 -15 8.2 -9 C10 -5.2 9.8 0.8 9 3.8 C8.2 8.2 5.2 12.4 1.5 12.8 C-3 13.2 -6.8 9.8 -8.2 5.2 C-9.4 0.8 -9.4 -4.5 -7.5 -8 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.7"
			stroke-linejoin="round"
		/>

		<!-- Brows, nose, mouth -->
		<g fill="none" stroke="var(--ink-line)" stroke-width="1.25" stroke-linecap="round">
			{#if p.glasses}
				<path d="M-4 -5.2 Q-2 -6.6 -0.2 -5.4 M3.6 -5.6 Q5.6 -7 7.5 -5.7" />
			{:else}
				<path d="M-4.1 -1 Q-2.2 -3.6 -0.1 -1.8 M3.4 -1.8 Q5.3 -4.3 7.4 -2.2" />
			{/if}
			<path d="M3.5 -1.6 C2.8 1.5 6.5 3.8 5.7 5.7 C5.2 7 3.5 7.2 2.7 6.1" />
			<path d="M1.2 9.2 Q3.5 10.6 5.7 8.9" />
		</g>

		<!-- Eyes and optional bindi -->
		<g fill="var(--ink-line)">
			<circle cx="-0.4" cy="-1" r="1.05" />
			<circle cx="6.8" cy="-1.3" r="1.05" />
		</g>
		{#if p.bindi}
			<circle cx="3.3" cy="-4.2" r="1.15" fill="var(--hot)" />
		{/if}

		<!-- Hair crown -->
		{#if p.hair === 'crop'}
			<g fill="var(--ink-line)">
				<path
					d="M-8.8 -1 C-10 -10.5 -4.5 -14.5 1.5 -14.5 C6.8 -14.5 10 -10.5 9.2 -4.5 C6.5 -7.2 2 -8.2 -2.2 -6.8 C-4.5 -6 -6.4 -4.1 -7.2 -1 Z"
				/>
				{#each [[-8.4, -4, 2.5], [-7.2, -9, 3], [-3.5, -12.5, 3.2], [1.2, -13.5, 3.2], [5.8, -12.4, 2.9], [8.6, -8.8, 2.4]] as [cx, cy, r], idx (idx)}
					<circle {cx} {cy} {r} />
				{/each}
			</g>
		{:else if p.hair === 'senior'}
			<path
				d="M9.3 -3.8 C8.2 -8.2 4.5 -10.2 2.2 -9.8 C-1.5 -9 -5.2 -6.8 -6.8 -3 C-7.5 -0.8 -7.8 2.2 -8.6 5.2 L-9.9 5.2 C-11 -4.5 -8.2 -14.5 0.8 -14.8 C6.8 -14.8 10.5 -9.8 9.3 -3.8 Z"
				fill="var(--ink-paper)"
				stroke="var(--ink-line)"
				stroke-width="1.4"
			/>
			<path
				d="M9.3 -3.8 C8.2 -8.2 4.5 -10.2 2.2 -9.8 C-1.5 -9 -5.2 -6.8 -6.8 -3 C-7.5 -0.8 -7.8 2.2 -8.6 5.2 L-9.9 5.2 C-11 -4.5 -8.2 -14.5 0.8 -14.8 C6.8 -14.8 10.5 -9.8 9.3 -3.8 Z"
				fill="url(#ink-hatch-fine)"
			/>
		{:else if p.hair === 'part'}
			<path
				d="M-8.8 -0.5 C-9.8 -10 -4.8 -14.5 1.5 -14.5 C7.5 -14.5 10.4 -10 9.4 -4.2 C7 -8 3 -9.2 -0.5 -8.8 C-3.2 -6.2 -5.8 -4 -7.5 1.5 Z"
				fill="var(--ink-line)"
			/>
		{:else}
			<path
				d="M9.3 -3.8 C8.2 -8.2 4.5 -10.2 2.2 -9.8 C-1.5 -9 -5.2 -6.8 -6.8 -3 C-7.5 -0.8 -7.8 2.2 -8.6 5.2 L-9.9 5.2 C-11 -4.5 -8.2 -14.5 0.8 -14.8 C6.8 -14.8 10.5 -9.8 9.3 -3.8 Z"
				fill="var(--ink-line)"
			/>
		{/if}

		<!-- Glasses -->
		{#if p.glasses === 'round'}
			<g fill="none" stroke="var(--ink-line)" stroke-width="1.25">
				<circle cx="-0.5" cy="-1" r="2.7" />
				<circle cx="6.6" cy="-1.2" r="2.6" />
				<path d="M-7.8 -1.6 L-3.2 -1.2 M2.2 -1.2 L4 -1.2" />
			</g>
		{:else if p.glasses === 'rect'}
			<g fill="none" stroke="var(--ink-line)" stroke-width="1.25">
				<path d="M-8 -2.5 H8.8" />
				<rect x="-3.1" y="-2.5" width="5.2" height="3.6" rx="0.8" />
				<rect x="4.1" y="-2.6" width="4.8" height="3.5" rx="0.8" />
			</g>
		{/if}
	</g>
{/snippet}

<div class="groups">
	{#each groups as g (g.k)}
		{@const vw = g.people * 36 + 10}
		<section class="g">
			<p class="lang ui">{g.k}</p>
			<div class="portrait-strip">
				<svg
					class="people"
					viewBox="0 0 {vw} 60"
					role="img"
					aria-label="{g.people} expert annotators for {g.k}"
				>
					<path d="M0 43 H{vw} V60 H0Z" fill="var(--accent)" opacity=".12" />
					<g filter="url(#ink-line-sm)">
						{#each g.roster as person, i (i)}
							<g
								transform="translate({23 + i * 36} {2 + (i % 3) * 1.1}) scale({person.flip
									? -1
									: 1} {1 - (i % 3) * 0.019})"
							>
								{@render bust(person)}
							</g>
						{/each}
						<path d="M3 59 H{vw - 3}" stroke="var(--ink-line)" stroke-width="1.8" /><path
							d="M3 60 H{vw - 3}"
							stroke="var(--ink-line)"
							stroke-width="3"
							opacity=".5"
						/>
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
