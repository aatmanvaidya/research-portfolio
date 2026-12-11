<!--
	One creative, many ads: the same picture or video run as several open-targeted ads, and the
	audience Meta delivered each one to. Dots are ads, sized by reach, coloured by advertiser network.
-->
<script lang="ts">
	import Building2 from '@lucide/svelte/icons/building-2';
	import Network from '@lucide/svelte/icons/network';
	import Play from '@lucide/svelte/icons/play';
	import Img from '#lib/components/Img.svelte';
	import { media } from '#lib/paths.ts';
	import europe from '#lib/data/europe.json';

	type Key = 'coral' | 'bwin' | 'slot';
	type Ad = (typeof europe.same.coral.ads)[number];

	const EX: Record<
		Key,
		{
			tab: string;
			who: string;
			place: string;
			media: string;
			video?: string;
			alt: string;
			text: string;
			quote?: string;
		}
	> = {
		coral: {
			tab: 'Coral, UK',
			who: 'One advertiser',
			place: 'United Kingdom',
			media: '4135074126773680',
			alt: 'Coral ad: two men in front of a blue background, “New season. Top offers. Get in.”',
			text: 'Coral ran this image as six ads, all launched on 8 August 2025 with the same open targeting. Four reached 55 to 58 percent men. Two reached 87 and 89 percent.'
		},
		bwin: {
			tab: 'bwin, Spain',
			who: 'One advertiser',
			place: 'Spain',
			media: '2740544539614309',
			alt: 'bwin ad in Spanish: two arm-wrestlers, with a first-bet refund offer',
			text: 'bwin ran this image as eight open-targeted ads in Spain between August and December 2025. Their audiences ranged from 59 to 84 percent men, and from 22 to 72 percent aged 55 or over.',
			quote:
				'“A good bettor never gets carried away by emotion. €100 guaranteed if you lose your first bet.” (Translated from Spanish.)'
		},
		slot: {
			tab: 'One video, 17 advertisers',
			who: 'Many advertisers',
			place: 'United Kingdom',
			media: '1491690035264005',
			video: '1491690035264005',
			alt: 'Slot-game video ad with a crossed-out GamStop badge in the corner',
			text: 'This slot-game video appeared in 610 UK ads from 17 advertiser networks. The 14 open-targeted ads that reached at least 5,000 accounts came from four of them, and ranged from 37 to 72 percent men.',
			quote:
				'The corner badge is the GamStop logo with “NON” stamped over it: a casino advertising that it sits outside the UK’s self-exclusion scheme.'
		}
	};
	const keys: Key[] = ['coral', 'bwin', 'slot'];
	const NET: Record<string, string> = {
		A: 'var(--hot)',
		B: 'var(--cool-2)',
		C: 'var(--warm)',
		D: 'var(--good)'
	};

	let k = $state<Key>('coral');
	let w = $state(560);
	let hover = $state<Ad | null>(null);
	const ex = $derived(EX[k]);
	const data = $derived(europe.same[k]);
	const users = $derived(
		data.region === 'UK' ? europe.hist.UK.users_men : europe.hist.EU.users_men
	);
	const nets = $derived([...new Set(data.ads.map((a) => a.net))].sort());

	const PAD = 14;
	const ROW = 92;
	const MID = 50;
	const x = (v: number) => PAD + v * (w - 2 * PAD);

	// Place dots on a line, nudging overlapping ones up or down.
	function dodge(ads: Ad[], v: (a: Ad) => number) {
		const maxR = Math.max(...ads.map((a) => a.reach));
		const placed: { a: Ad; cx: number; cy: number; r: number }[] = [];
		for (const a of [...ads].sort((p, q) => q.reach - p.reach)) {
			const r = 4 + 13 * Math.sqrt(a.reach / maxR);
			const cx = x(v(a));
			let cy = 0;
			for (let lane = 0; lane < 12; lane++) {
				const off = lane === 0 ? 0 : Math.ceil(lane / 2) * 9 * (lane % 2 ? -1 : 1);
				if (placed.every((p) => Math.hypot(p.cx - cx, p.cy - off) > p.r + r - 2)) {
					cy = off;
					break;
				}
			}
			placed.push({ a, cx, cy, r });
		}
		return placed;
	}
	const rows = $derived([
		{
			label: 'Share of men',
			dots: dodge(data.ads, (a) => a.male),
			base: users,
			baseLabel: 'men among users'
		},
		{
			label: 'Share aged 55 or over',
			dots: dodge(data.ads, (a) => a.old),
			base: null,
			baseLabel: ''
		}
	]);
	const pct = (v: number) => `${Math.round(v * 100)}%`;
	const day = (s: string) =>
		new Date(s + 'T12:00:00').toLocaleDateString('en-GB', {
			day: 'numeric',
			month: 'short',
			year: 'numeric'
		});
</script>

<div class="same">
	<div class="toggle" role="group" aria-label="Choose a creative">
		{#each keys as key (key)}
			<button aria-pressed={k === key} onclick={() => ((k = key), (hover = null))}>
				{#if key === 'slot'}<Network class="icon" aria-hidden="true" />{:else}<Building2
						class="icon"
						aria-hidden="true"
					/>{/if}
				{EX[key].tab}
			</button>
		{/each}
	</div>

	<div class="body">
		<figure class="creative">
			{#if ex.video}
				<!-- svelte-ignore a11y_media_has_caption -->
				<video
					src={media(`media/europe/${ex.video}.mp4`)}
					poster={media(`media/europe/${ex.media}.webp`)}
					controls
					muted
					loop
					playsinline
					preload="none"
					aria-label={ex.alt}
				></video>
				<figcaption class="ui">
					<Play class="icon" aria-hidden="true" /> 15-second excerpt, no sound
				</figcaption>
			{:else}
				{#key ex.media}
					<Img src="media/europe/{ex.media}.webp" alt={ex.alt} caption={ex.text} />
				{/key}
			{/if}
		</figure>

		<div class="words">
			<p class="who ui">{ex.who} · {ex.place} · {data.all_ads} ads with this creative</p>
			<p>{ex.text}</p>
			{#if ex.quote}<p class="q">{ex.quote}</p>{/if}

			<div class="compare-rows">
				<p class="row-l ui">Delivered share of men · select a copy for details</p>
				{#each [...data.ads].sort((a, b) => a.male - b.male) as ad, i (ad.id)}
					<button
						class="copy-row ui"
						class:chosen={hover?.id === ad.id}
						onclick={() => (hover = ad)}
						aria-pressed={hover?.id === ad.id}
					>
						<span>Ad {i + 1}{nets.length > 1 ? ' · ' + ad.net : ''}</span><span class="share-track">
							<i style:width={ad.male * 100 + '%'}></i>
						</span><b>{pct(ad.male)}</b>
					</button>
				{/each}
				{#if hover}<p class="read ui">
						{day(hover.start)} · {hover.reach.toLocaleString('en-GB')} accounts · {pct(hover.old)} aged
						55+
					</p>{/if}
			</div>
			<div class="chart" bind:clientWidth={w}>
				{#each rows as row (row.label)}
					<p class="row-l ui">{row.label}</p>
					<svg width={w} height={ROW} role="img" aria-label="{row.label} for each ad">
						<line class="axis" x1={x(0)} x2={x(1)} y1={MID} y2={MID} />
						{#each [0, 0.25, 0.5, 0.75, 1] as t (t)}
							<line class="tick" x1={x(t)} x2={x(t)} y1={MID - 4} y2={MID + 4} />
							<text class="tl" x={x(t)} y={ROW - 2}>{pct(t)}</text>
						{/each}
						{#if row.base !== null}
							<line class="base" x1={x(row.base)} x2={x(row.base)} y1="4" y2={ROW - 16} />
							<text class="bl" x={x(row.base) - 4} y="10" text-anchor="end">
								{pct(row.base)}
								{row.baseLabel}
							</text>
						{/if}
						{#each row.dots as d (d.a.id)}
							<circle
								cx={d.cx}
								cy={MID + d.cy}
								r={d.r}
								fill={NET[d.a.net]}
								class:on={hover?.id === d.a.id}
								role="presentation"
								onmouseenter={() => (hover = d.a)}
								onmouseleave={() => (hover = null)}
							/>
						{/each}
					</svg>
				{/each}
				<p class="read ui" aria-live="polite">
					{#if hover}
						Ad started {day(hover.start)} · {hover.reach.toLocaleString('en-GB')} accounts · {pct(
							hover.male
						)} men · {pct(hover.old)} aged 55+ · network {hover.net}
					{:else}
						Each dot is one ad, sized by reach. Select an ad above, or hover a dot for its numbers.
					{/if}
				</p>
				{#if nets.length > 1}
					<p class="nets ui">
						{#each nets as n (n)}<span><i style:background={NET[n]}></i>Network {n}</span>{/each}
					</p>
				{/if}
			</div>
		</div>
	</div>
</div>

<style>
	.compare-rows {
		border-top: 1px solid var(--rule);
		margin: 0.65rem 0;
		padding-top: 0.6rem;
		display: grid;
		gap: 0.25rem;
	}
	.copy-row {
		display: grid;
		grid-template-columns: 5rem minmax(0, 1fr) 2.5rem;
		gap: 0.5rem;
		align-items: center;
		background: transparent;
		border: 1px solid transparent;
		border-radius: 4px;
		text-align: left;
		padding: 0.3rem 0.2rem;
		font-size: 0.8rem;
		color: var(--ink);
		cursor: pointer;
	}
	.copy-row:hover,
	.copy-row.chosen {
		border-color: var(--rule);
		background: var(--card);
	}
	.copy-row b {
		text-align: right;
	}
	.share-track {
		height: 10px;
		background: var(--women);
		display: block;
		overflow: hidden;
		border-radius: 2px;
	}
	.share-track i {
		height: 100%;
		display: block;
		background: var(--men);
	}

	.toggle {
		margin-bottom: 1rem;
		flex-wrap: wrap;
	}
	.toggle button {
		display: inline-flex;
		align-items: center;
		gap: 0.35em;
	}
	.body {
		display: grid;
		grid-template-columns: minmax(0, 1fr);
		gap: 1rem 1.75rem;
		align-items: start;
	}
	@media (min-width: 50rem) {
		.body {
			grid-template-columns: minmax(0, 15rem) minmax(0, 1fr);
		}
	}
	.creative {
		margin: 0;
		max-width: 18rem;
	}
	.creative :global(img),
	video {
		display: block;
		width: 100%;
		border-radius: var(--radius);
		box-shadow: var(--shadow);
		background: var(--paper-2);
	}
	.creative figcaption {
		display: flex;
		align-items: center;
		gap: 0.35em;
		font-size: 0.78rem;
		color: var(--ink-3);
		margin-top: 0.4rem;
	}
	.words > p {
		font-size: 1rem;
		line-height: 1.55;
		margin: 0 0 0.6rem;
	}
	.who {
		font-size: 0.78rem !important;
		font-weight: 750;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--accent-text);
	}
	.q {
		font-size: 0.92rem !important;
		color: var(--ink-2);
		border-left: 3px solid var(--hl);
		padding-left: 0.8rem;
	}
	.chart {
		margin-top: 0.8rem;
	}
	.row-l {
		font-size: 0.8rem;
		font-weight: 700;
		color: var(--ink-2);
		margin: 0.3rem 0 0;
	}
	svg {
		display: block;
		overflow: visible;
	}
	.axis {
		stroke: var(--rule);
	}
	.tick {
		stroke: var(--rule);
	}
	.tl {
		font-family: var(--f-ui);
		font-size: 10px;
		fill: var(--ink-3);
		text-anchor: middle;
	}
	.base {
		stroke: var(--ink-2);
		stroke-dasharray: 3 3;
	}
	.bl {
		font-family: var(--f-ui);
		font-size: 10px;
		fill: var(--ink-2);
	}
	circle {
		fill-opacity: 0.8;
		stroke: white;
		stroke-width: 1.2;
		transition: cx 0.4s;
	}
	circle.on {
		fill-opacity: 1;
		stroke: var(--ink);
		stroke-width: 2;
	}
	.read {
		font-size: 0.82rem;
		color: var(--ink-2);
		min-height: 2.4em;
		margin: 0.4rem 0 0.2rem;
	}
	.nets {
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 0.9rem;
		font-size: 0.78rem;
		color: var(--ink-2);
		margin: 0;
	}
	.nets i {
		display: inline-block;
		width: 0.7rem;
		height: 0.7rem;
		border-radius: 50%;
		margin-right: 0.3em;
		vertical-align: -0.05em;
	}
</style>
