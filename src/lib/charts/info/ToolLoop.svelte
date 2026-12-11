<!--
	How people use a chatbot and a search engine together, as the paper's close reading describes it:
	a situation goes to the chatbot, a plan comes back, its pieces go to search. Shares on each card are
	within-person medians from the routing analysis.
-->
<script lang="ts">
	import Bot from '@lucide/svelte/icons/bot';
	import Search from '@lucide/svelte/icons/search';
	import UserRound from '@lucide/svelte/icons/user-round';
	import ClipboardPaste from '@lucide/svelte/icons/clipboard-paste';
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
		<div class="arr to-l">
			<span class="say">a situation, in full sentences</span>
			<svg viewBox="0 0 100 12" preserveAspectRatio="none"><path d="M100 6H4m6-5L4 6l6 5" /></svg>
		</div>
		<div class="arr to-r">
			<svg viewBox="0 0 100 12" preserveAspectRatio="none"><path d="M0 6h96m-6-5 6 5-6 5" /></svg>
			<span class="say">a plan, a draft, a list of names</span>
		</div>
	</div>

	<div class="person">
		<span class="me"><UserRound class="icon" aria-hidden="true" /></span>
		<span class="ui">One person,<br />one task</span>
		<span class="paste ui">
			<ClipboardPaste class="icon" aria-hidden="true" /> text carried by hand between the two
		</span>
	</div>

	<div class="arrows right" aria-hidden="true">
		<div class="arr to-r">
			<span class="say">the names, as short queries</span>
			<svg viewBox="0 0 100 12" preserveAspectRatio="none"><path d="M0 6h96m-6-5 6 5-6 5" /></svg>
		</div>
		<div class="arr to-l">
			<svg viewBox="0 0 100 12" preserveAspectRatio="none"><path d="M100 6H4m6-5L4 6l6 5" /></svg>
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
		grid-template-columns: minmax(0, 1fr) 7.5rem 6.5rem 7.5rem minmax(0, 1fr);
		align-items: center;
		gap: 0;
	}
	@media (max-width: 54rem) {
		.loop {
			grid-template-columns: minmax(0, 1fr);
			gap: 0.4rem;
		}
	}
	.card {
		padding: 1rem 1rem 0.9rem;
		border-radius: 12px;
		border: 1px solid var(--rule);
		background: var(--card);
	}
	.chat {
		border-top: 4px solid var(--accent);
	}
	.search {
		border-top: 4px solid var(--warm);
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
		background: color-mix(in oklab, var(--warm) 18%, white);
		color: #9a4e1f;
	}
	.sub {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.3em;
		font-size: 0.85rem;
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
		grid-template-columns: 1.5rem minmax(0, 7.5rem) minmax(0, 1fr) 2.4rem;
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
		gap: 1.4rem;
		padding: 0 0.3rem;
	}
	.arr {
		display: flex;
		flex-direction: column;
		gap: 0.15rem;
	}
	.arr svg {
		width: 100%;
		height: 0.8rem;
		fill: none;
		stroke: var(--ink-2);
		stroke-width: 1.6;
		stroke-linecap: round;
		stroke-linejoin: round;
		vector-effect: non-scaling-stroke;
		overflow: visible;
	}
	.arr svg path {
		vector-effect: non-scaling-stroke;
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
		gap: 0.35rem;
		text-align: center;
		font-size: 0.8rem;
		font-weight: 700;
		color: var(--ink-2);
	}
	.me {
		display: grid;
		place-items: center;
		width: 3.4rem;
		height: 3.4rem;
		border-radius: 50%;
		background: var(--ink);
		color: white;
		font-size: 1.6rem;
	}
	.paste {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 0.15rem;
		font-size: 0.68rem;
		font-weight: 600;
		color: var(--ink-3);
		margin-top: 0.4rem;
		padding-top: 0.4rem;
		border-top: 1px dashed var(--rule);
	}
	@media (max-width: 54rem) {
		.arrows {
			grid-template-columns: 1fr 1fr;
			gap: 1rem;
			padding: 0.2rem 1rem;
		}
		.arr svg {
			transform: rotate(90deg);
			width: 2.2rem;
			margin: 0.3rem auto;
		}
		.arrows.left .to-l svg,
		.arrows.right .to-l svg {
			transform: rotate(90deg);
		}
		.arrows.left .to-r svg,
		.arrows.right .to-r svg {
			transform: rotate(90deg);
		}
		.person {
			flex-direction: row;
			justify-content: center;
		}
		.paste {
			border-top: 0;
			margin: 0 0 0 0.8rem;
			padding: 0;
		}
	}
</style>
