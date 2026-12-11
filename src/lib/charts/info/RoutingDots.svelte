<!-- Within-person routing between ChatGPT and Google: median and middle half of people, per intent,
     with the median within-person lift beside it. -->
<script lang="ts">
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import info from '#lib/data/info.json';
	import { intentIcon, intents } from './intents.ts';

	let { focus = null }: { focus?: string[] | null } = $props();
	const liftKey: Record<string, keyof typeof info.lift> = {
		'Personal advice': 'strategic',
		'Make me a thing': 'deliverable',
		'How-to': 'instructional',
		Concept: 'conceptual',
		'Concrete fact': 'concrete',
		'Local context': 'contextual',
		'Go to a site': 'access'
	};
	const rows = [...info.routing]
		.sort((a, b) => b.median - a.median || b.q75 - a.q75)
		.map((r) => ({
			...r,
			gloss: intents.find((i) => i.k === r.intent)?.gloss ?? '',
			lift: liftKey[r.intent] ? info.lift[liftKey[r.intent]] : null
		}));
	const pct = (v: number) => `${v * 100}%`;
	const fmtLift = (v: number) => `${v}×`;
</script>

<div class="routing">
	<div class="head ui">
		<span></span>
		<span class="scale">
			<span><BrandIcon name="google" tint /> all to Google</span><span>half and half</span><span>
				all to ChatGPT <BrandIcon name="chatgpt" tint />
			</span>
		</span>
		<span class="lh">weight on ChatGPT vs Google</span>
	</div>
	{#each rows as r (r.key)}
		{@const I = intentIcon(r.intent)}
		<div class="row" class:dim={focus && !focus.includes(r.intent)}>
			<span class="lab ui">
				<b>
					{#if I}<I class="icon ic" aria-hidden="true" />{/if}
					{r.intent}
				</b><small>
					{r.gloss}
				</small>
			</span>
			<span
				class="track"
				role="img"
				aria-label="{r.intent}: median {Math.round(
					r.median * 100
				)} percent to ChatGPT; middle half of people from {Math.round(r.q25 * 100)} to {Math.round(
					r.q75 * 100
				)} percent"
			>
				<span class="mid"></span>
				<span class="iqr" style="left:{pct(r.q25)};width:{pct(r.q75 - r.q25)}"></span>
				<span class="dot" style="left:{pct(r.median)}"></span>
				<span class="val num" style="left:{pct(r.median)}">{Math.round(r.median * 100)}%</span>
			</span>
			<span class="lift num">{r.lift === null ? '–' : fmtLift(r.lift)}</span>
		</div>
	{/each}
</div>
<p class="fig-note">
	For each person and kind of request, the share sent to ChatGPT rather than Google (pairs with at
	least 20 requests). Dot: the median person. Bar: the middle half of people. Right: how much more
	of a person’s ChatGPT use goes to that intent than of their Google use (the within-person lift,
	median; the paper does not report it for comparisons).
</p>

<style>
	.routing {
		background: var(--card);
		border: 1px solid var(--rule);
		padding: 0.8rem 1rem 0.6rem;
	}
	.head,
	.row {
		display: grid;
		grid-template-columns: 11rem minmax(0, 1fr) 6.5rem;
		gap: 1rem;
		align-items: center;
	}
	.head {
		font-size: 0.82rem;
		color: var(--ink-3);
		padding-bottom: 0.4rem;
		border-bottom: 1px solid var(--rule);
	}
	.scale {
		display: flex;
		justify-content: space-between;
	}
	.lh {
		text-align: right;
		line-height: 1.15;
	}
	.row {
		padding: 0.55rem 0;
		border-bottom: 1px dotted var(--rule);
		transition: opacity 0.3s;
	}
	.row:last-child {
		border-bottom: 0;
	}
	.row.dim {
		opacity: 0.3;
	}
	.lab {
		display: flex;
		flex-direction: column;
		line-height: 1.15;
	}
	.lab b {
		font-size: 1.05rem;
	}
	.lab b :global(.ic) {
		color: var(--accent);
		margin-right: 0.15em;
	}
	.lab small {
		font-size: 0.85rem;
		color: var(--ink-3);
	}
	.track {
		position: relative;
		height: 1.6rem;
		background: linear-gradient(var(--rule), var(--rule)) center / 100% 1px no-repeat;
	}
	.mid {
		position: absolute;
		left: 50%;
		top: 0.15rem;
		bottom: 0.15rem;
		border-left: 1px dashed var(--ink-3);
	}
	.iqr {
		position: absolute;
		top: 50%;
		height: 0.55rem;
		transform: translateY(-50%);
		background: color-mix(in oklab, var(--neel) 28%, transparent);
		border-radius: 2px;
	}
	.dot {
		position: absolute;
		top: 50%;
		width: 0.85rem;
		height: 0.85rem;
		border-radius: 50%;
		background: var(--neel);
		border: 2px solid var(--card);
		transform: translate(-50%, -50%);
	}
	.val {
		position: absolute;
		top: -0.55rem;
		transform: translateX(0.55rem);
		font-size: 1.02rem;
		color: var(--neel);
		background: var(--card);
		padding: 0 2px;
		border-radius: 2px;
	}
	.lift {
		text-align: right;
		font-size: 1.6rem;
		color: var(--ink);
	}
	@media (max-width: 640px) {
		.head,
		.row {
			grid-template-columns: 7.5rem minmax(0, 1fr) 3.2rem;
			gap: 0.6rem;
		}
		.lab small,
		.scale span:nth-child(2) {
			display: none;
		}
		.lift {
			font-size: 1.25rem;
		}
		.lh {
			font-size: 0.7rem;
		}
	}
</style>
