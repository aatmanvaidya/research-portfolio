<!--
	How people use a chatbot and a search engine together, as the paper's close reading describes it:
	a situation goes to the chatbot, a plan comes back, its pieces go to search. Shares on each card are
	within-person medians from the routing analysis.
	Central figure drawn in pen and ink after Votes in a Name (InkDefs.svelte).
-->
<script lang="ts">
	import Bot from '@lucide/svelte/icons/bot';
	import Search from '@lucide/svelte/icons/search';
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import info from '#lib/data/info.json';
	import { intentIcon } from './intents.ts';

	const med = (k: string) => info.routing.find((r) => r.intent === k)!.median;
	const chat = ['Personal advice', 'Make me a thing', 'How-to', 'Concept'].map((k) => ({
		k,
		v: med(k)
	}));
	const search = ['Go to a site', 'Local context', 'Concrete fact', 'Comparison'].map((k) => ({
		k,
		v: 1 - med(k)
	}));
	const pct = (v: number) => `${Math.round(v * 100)}%`;
</script>

<div class="loop">
	<section class="card chat">
		<p class="hd ui"><span class="ic"><Bot class="icon" aria-hidden="true" /></span>Chatbots</p>
		<p class="sub ui">
			<BrandIcon name="chatgpt" tint />ChatGPT <BrandIcon name="gemini" tint />Gemini
		</p>
		<p class="what">Long prompts, often in Hinglish, about the person’s own situation</p>
		<p class="lbl ui">Sent to ChatGPT by the median person</p>
		<ul>
			{#each chat as c (c.k)}
				{@const I = intentIcon(c.k)}
				<li>
					<span class="e">
						{#if I}<I class="icon" aria-hidden="true" />{/if}
					</span>
					<span class="k ui">{c.k}</span>
					<span class="bar"><i style:width={pct(c.v)}></i></span>
					<b class="ui">{pct(c.v)}</b>
				</li>
			{/each}
		</ul>
	</section>

	<div class="arrows left" aria-hidden="true">
		<div class="arr">
			<span class="say">a situation, in full sentences</span>
			<svg class="h-arr" viewBox="0 0 92 14">
				<path d="M90 7H5m7-5L5 7l7 5" />
			</svg>
			<svg class="v-arr" viewBox="0 0 14 32">
				<path d="M7 30V4M2 10l5-6 5 6" />
			</svg>
		</div>
		<div class="arr">
			<svg class="h-arr" viewBox="0 0 92 14">
				<path d="M2 7h85m-7-5 7 5-7 5" />
			</svg>
			<svg class="v-arr" viewBox="0 0 14 32">
				<path d="M7 2v26m-5-6 5 6 5-6" />
			</svg>
			<span class="say">a plan, a draft, a list of names</span>
		</div>
	</div>

	<div class="person">
		<svg class="ink-person" viewBox="0 0 144 134" aria-hidden="true">
			<rect x="3" y="3" width="138" height="128" rx="10" fill="var(--ink-paper)" />
			<rect x="3" y="3" width="138" height="128" rx="10" fill="url(#ink-stipple)" opacity="0.55" />
			<g filter="url(#ink-line-sm)">
				<!-- desk surface -->
				<rect x="4" y="102" width="136" height="28" rx="2" fill="var(--ink-paper)" />
				<rect x="4" y="102" width="136" height="28" fill="url(#ink-hatch-wide)" opacity="0.45" />
				<line x1="4" y1="102" x2="140" y2="102" stroke="var(--ink-line)" stroke-width="2.2" />

				<!-- person in checked shirt / kurta seated at the desk -->
				<g transform="translate(72 41)">
					<!-- neck -->
					<path d="M-6 8 L5 10 L5.5 22 L-6.5 22 Z" fill="var(--ink-paper)" />
					<path
						d="M-6 8 L-6.5 22 M5 10 L5.5 22"
						fill="none"
						stroke="var(--ink-line)"
						stroke-width="1.7"
					/>
					<!-- torso -->
					<path
						d="M-24 61 L-22 26 Q-20 19 -9 18 L9 18 Q20 19 22 26 L24 61 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2"
					/>
					<path
						d="M-24 61 L-22 26 Q-20 19 -9 18 L9 18 Q20 19 22 26 L24 61 Z"
						fill="url(#ink-check)"
					/>
					<path
						d="M-8 18 L0 27 L8 18 L4.5 15.5 L0 21 L-4.5 15.5 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.5"
					/>
					<!-- ear & three-quarter Votes-in-a-Name head -->
					<path
						d="M-9.5 -1.5 C-14.5 -3 -15 5 -9 5.5 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
					<path
						d="M-9 -10 C-8 -16.5 5 -18 10 -11 C12 -6.5 11.8 1 10.8 4.5 C9.8 10 6.2 14.8 1.8 15.2 C-3.5 15.6 -8 11.6 -9.8 6.2 C-11.2 1 -11.2 -5.5 -9 -10 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.9"
						stroke-linejoin="round"
					/>
					<g fill="none" stroke="var(--ink-line)" stroke-width="1.4" stroke-linecap="round">
						<path d="M-5 -6.2 Q-2.6 -7.8 -0.4 -6.5 M4.4 -6.7 Q6.8 -8.2 9 -6.8" />
						<path d="M4.2 -2 C3.3 1.8 7.8 4.5 6.8 6.8 C6.2 8.3 4.2 8.6 3.2 7.3" />
						<path d="M1.5 11 Q4.2 12.6 6.8 10.8" />
					</g>
					<g fill="var(--ink-line)">
						<circle cx="-0.4" cy="-1" r="1.15" />
						<circle cx="7.2" cy="-1.2" r="1.15" />
						<path
							d="M-10.8 -1 C-12 -12.5 -5.5 -17.5 1.8 -17.5 C8.2 -17.5 12 -12.5 11 -5.2 C8 -8.5 2.6 -9.8 -2.6 -8 C-5.5 -7 -7.8 -4.8 -8.6 -1 Z"
						/>
					</g>
					<!-- glasses -->
					<g fill="none" stroke="var(--ink-line)" stroke-width="1.4">
						<path d="M-9.8 -3 H10.2" />
						<rect x="-3.5" y="-3" width="5.8" height="4.2" rx="1" />
						<rect x="4.6" y="-3" width="5.4" height="4.2" rx="1" />
					</g>
				</g>

				<!-- open laptop on left (chatbot) -->
				<path
					d="M14 72 L38 72 L43 102 L19 102 Z"
					fill="var(--accent)"
					stroke="var(--ink-line)"
					stroke-width="1.9"
					stroke-linejoin="round"
				/>
				<path
					d="M21 81 H34 M23 87 H36 M24 93 H33"
					stroke="var(--ink-paper)"
					stroke-width="1.8"
					stroke-linecap="round"
				/>
				<rect x="17" y="100" width="33" height="4" rx="1.5" fill="var(--ink-line)" />

				<!-- phone + notebook slip in the middle-right (search) -->
				<rect
					x="93"
					y="82"
					width="18"
					height="23"
					rx="2.5"
					fill="var(--hot)"
					stroke="var(--ink-line)"
					stroke-width="1.8"
					transform="rotate(7 102 93)"
				/>
				<path
					d="M97 89 H107 M97 94 H104"
					stroke="var(--ink-paper)"
					stroke-width="1.6"
					stroke-linecap="round"
				/>

				<!-- steel chai tumbler on the desk corner -->
				<path
					d="M121 89 H133 L131.5 102 H122.5 Z"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.7"
					stroke-linejoin="round"
				/>
				<ellipse
					cx="127"
					cy="89"
					rx="6"
					ry="1.8"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.5"
				/>
				<path
					d="M125 83 q1.5 -3 0 -6 M129 84 q1.5 -3 0 -5.5"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="1.1"
					stroke-linecap="round"
				/>

				<!-- dotted arc carrying copied words from laptop to phone -->
				<path
					d="M42 75 Q70 58 95 77"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="1.6"
					stroke-dasharray="2.5 3"
				/>
				<rect
					x="3"
					y="3"
					width="138"
					height="128"
					rx="10"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2"
				/>
			</g>
		</svg>
		<span class="ui cap-t">One person, one task</span>
		<span class="paste ui">text carried by hand between the two</span>
	</div>

	<div class="arrows right" aria-hidden="true">
		<div class="arr">
			<span class="say">the names, as short queries</span>
			<svg class="h-arr" viewBox="0 0 92 14">
				<path d="M2 7h85m-7-5 7 5-7 5" />
			</svg>
			<svg class="v-arr" viewBox="0 0 14 32">
				<path d="M7 2v26m-5-6 5 6 5-6" />
			</svg>
		</div>
		<div class="arr">
			<svg class="h-arr" viewBox="0 0 92 14">
				<path d="M90 7H5m7-5L5 7l7 5" />
			</svg>
			<svg class="v-arr" viewBox="0 0 14 32">
				<path d="M7 30V4M2 10l5-6 5 6" />
			</svg>
			<span class="say">sites, prices, places, videos</span>
		</div>
	</div>

	<section class="card search">
		<p class="hd ui"><span class="ic"><Search class="icon" aria-hidden="true" /></span>Search</p>
		<p class="sub ui">
			<BrandIcon name="google" tint />Google Search <BrandIcon name="youtube" tint />YouTube
		</p>
		<p class="what">Two or three words naming a place, a product, a site or a fact</p>
		<p class="lbl ui">Kept on Google by the median person</p>
		<ul>
			{#each search as c (c.k)}
				{@const I = intentIcon(c.k)}
				<li>
					<span class="e">
						{#if I}<I class="icon" aria-hidden="true" />{/if}
					</span>
					<span class="k ui">{c.k}</span>
					<span class="bar"><i style:width={pct(c.v)}></i></span>
					<b class="ui">{pct(c.v)}</b>
				</li>
			{/each}
		</ul>
	</section>
</div>

<style>
	.loop {
		display: grid;
		grid-template-columns: minmax(0, 1fr) 6.8rem 9rem 6.8rem minmax(0, 1fr);
		align-items: center;
		gap: 0.25rem;
	}
	.card {
		padding: 1rem 1rem 0.9rem;
		border-radius: 12px;
		border: 1.5px solid var(--ink-line);
		background: var(--card);
	}
	.chat {
		border-top: 5px solid var(--accent);
	}
	.search {
		border-top: 5px solid var(--warm);
	}
	.hd {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		font-weight: 800;
		font-size: 1.1rem;
		margin: 0;
	}
	.ic {
		display: grid;
		place-items: center;
		width: 2rem;
		height: 2rem;
		border-radius: 50%;
		background: var(--accent-soft);
		color: var(--accent-text);
	}
	.search .ic {
		background: color-mix(in oklab, var(--warm) 20%, white);
		color: #9a4e1f;
	}
	.sub {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.3em;
		font-size: 0.84rem;
		font-weight: 650;
		color: var(--ink-2);
		margin: 0.15rem 0 0.5rem 2.5rem;
	}
	.what {
		font-size: 0.92rem;
		line-height: 1.45;
		color: var(--ink-2);
		margin: 0 0 0.7rem;
	}
	.lbl {
		font-size: 0.7rem;
		font-weight: 750;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--ink-3);
		margin: 0 0 0.3rem;
	}
	ul {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	li {
		display: grid;
		grid-template-columns: 1.4rem minmax(0, 7.2rem) minmax(0, 1fr) 2.4rem;
		align-items: center;
		gap: 0.35rem;
		padding: 0.18rem 0;
	}
	.k {
		font-size: 0.85rem;
		font-weight: 600;
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.bar {
		height: 0.5rem;
		background: var(--paper-2);
		border-radius: 999px;
		overflow: hidden;
	}
	.bar i {
		display: block;
		height: 100%;
		background: var(--accent);
		border-radius: 999px;
	}
	.search .bar i {
		background: var(--warm);
	}
	.e {
		display: inline-flex;
		color: var(--accent);
	}
	li b {
		font-size: 0.82rem;
		text-align: right;
		font-variant-numeric: tabular-nums;
	}
	.arrows {
		display: grid;
		gap: 1.25rem;
		padding: 0 0.25rem;
	}
	.arr {
		display: flex;
		flex-direction: column;
		gap: 0.2rem;
	}
	.h-arr,
	.v-arr {
		fill: none;
		stroke: var(--ink-line);
		stroke-width: 1.8;
		stroke-linecap: round;
		stroke-linejoin: round;
	}
	.h-arr {
		width: 100%;
		height: 0.85rem;
	}
	.v-arr {
		display: none;
		width: 0.9rem;
		height: 1.9rem;
		flex: none;
	}
	.say {
		font-family: var(--f-ui);
		font-size: 0.74rem;
		line-height: 1.25;
		color: var(--ink-2);
		text-align: center;
	}
	.person {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 0.25rem;
		text-align: center;
	}
	.ink-person {
		width: 8.6rem;
		height: auto;
		display: block;
	}
	.cap-t {
		font-size: 0.82rem;
		font-weight: 800;
		line-height: 1.2;
		color: var(--ink);
	}
	.paste {
		font-size: 0.7rem;
		font-weight: 600;
		line-height: 1.25;
		color: var(--ink-3);
	}
	@media (max-width: 58rem) {
		.loop {
			grid-template-columns: minmax(0, 1fr);
			gap: 0.55rem;
		}
		.arrows {
			grid-template-columns: 1fr 1fr;
			gap: 0.75rem;
			padding: 0.15rem 0.5rem;
		}
		.arr {
			flex-direction: row;
			align-items: center;
			justify-content: center;
			gap: 0.45rem;
			background: var(--paper-2);
			border-radius: 8px;
			padding: 0.4rem 0.55rem;
		}
		.h-arr {
			display: none;
		}
		.v-arr {
			display: block;
		}
		.say {
			text-align: left;
			font-size: 0.76rem;
		}
		.person {
			flex-direction: row;
			justify-content: center;
			gap: 0.9rem;
			text-align: left;
			padding: 0.2rem 0;
		}
		.ink-person {
			width: 6.8rem;
			flex: none;
		}
	}
</style>
