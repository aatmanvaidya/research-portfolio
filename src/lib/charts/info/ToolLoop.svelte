<!--
	How people use a chatbot and a search engine together, as the paper's close reading describes it:
	a situation goes to the chatbot, a plan comes back, its pieces go to search. Shares on each card are
	within-person medians from the routing analysis.
	Central figure drawn in pen and ink after Votes in a Name (InkDefs.svelte).
-->
<script lang="ts">
	import EditorialSketch from '#lib/components/EditorialSketch.svelte';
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
		<div class="ink-person"><EditorialSketch kind="research-desk" /></div>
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
