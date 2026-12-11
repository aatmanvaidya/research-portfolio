<!--
	The EU and the UK, coloured by how each country regulates gambling ads, or by gambling-ad
	exposures per adult user. Hover, tap or tab to a country to read its rule and its numbers.
-->
<script lang="ts">
	import Ban from '@lucide/svelte/icons/ban';
	import ShieldAlert from '@lucide/svelte/icons/shield-alert';
	import BadgeCheck from '@lucide/svelte/icons/badge-check';
	import CircleDashed from '@lucide/svelte/icons/circle-dashed';
	import shapes from '#lib/data/europe_map.json';
	import europe from '#lib/data/europe.json';
	import AdGallery, { type GalleryItem } from '#lib/components/AdGallery.svelte';
	let { examples = [] }: { examples?: GalleryItem[] } = $props();

	type Regime = 'ban' | 'limits' | 'licence' | null;
	type Row = (typeof europe.map)[number];

	const rows = europe.map as Row[];
	const byId = Object.fromEntries(rows.map((r) => [r.id, r])) as Record<string, Row>;
	const SMALL = new Set(['MT', 'LU', 'CY']);

	const regimes = [
		{ k: 'ban', label: 'Gambling ads banned', icon: Ban, color: 'var(--hot)' },
		{
			k: 'limits',
			label: 'Allowed with content limits',
			icon: ShieldAlert,
			color: 'var(--cool-2)'
		},
		{ k: 'licence', label: 'Allowed for licensed operators', icon: BadgeCheck, color: 'var(--hl)' },
		{ k: null, label: 'Under a million exposures', icon: CircleDashed, color: 'var(--rule-2)' }
	] as const;
	const regimeOf = (r: Regime) => regimes.find((x) => x.k === r)!;

	// EU median over the 26 member states with at least a million exposures (as in the paper).
	const euUsers = rows
		.filter((r) => r.id !== 'GB' && r.regime !== null)
		.map((r) => r.per_user)
		.sort((a, b) => a - b);
	const mid = euUsers.length / 2;
	const median =
		euUsers.length % 2 ? euUsers[Math.floor(mid)] : (euUsers[mid - 1] + euUsers[mid]) / 2;
	const maxPer = Math.max(...rows.map((r) => r.per_user));

	let mode = $state<'rules' | 'exposure' | 'absolute'>('rules');
	let current = $state('IT');
	const info = $derived(byId[current]);
	const gallery = europe.gallery as Record<
		string,
		(typeof europe.gallery)[keyof typeof europe.gallery]
	>;
	const selectedExamples = $derived(
		examples
			.filter((e) => gallery[e.src.split('/').at(-1)!.replace('.webp', '')]?.country === current)
			.slice(0, 3)
	);
	const maxTotal = Math.max(...rows.map((r) => r.exposures_m));

	const shade = (v: number, max = maxPer) => {
		const t = Math.log1p(v) / Math.log1p(max);
		return `color-mix(in oklab, var(--cool) ${Math.round(6 + Math.max(0, Math.min(1, t)) * 90)}%, white)`;
	};
	const fill = (id: string) => {
		const r = byId[id];
		if (!r) return 'var(--paper-2)';
		return mode === 'rules'
			? regimeOf(r.regime as Regime).color
			: mode === 'absolute'
				? shade(r.exposures_m, maxTotal)
				: shade(r.per_user);
	};
	const fmt = (n: number) => n.toLocaleString('en-GB');
	const pick = (id: string) => (current = id);
	const ranked = [...rows].sort((a, b) => b.per_user - a.per_user);
</script>

<div class="wrap">
	<div class="controls">
		<div class="toggle" role="group" aria-label="Colour the map by">
			<button aria-pressed={mode === 'rules'} onclick={() => (mode = 'rules')}>The rules</button>
			<button aria-pressed={mode === 'exposure'} onclick={() => (mode = 'exposure')}>
				Exposures per user
			</button>
			<button aria-pressed={mode === 'absolute'} onclick={() => (mode = 'absolute')}>
				Total exposures
			</button>
		</div>
		{#if mode === 'rules'}
			<ul class="legend ui">
				{#each regimes as g (g.label)}
					<li><span class="sw" style:background={g.color}></span>{g.label}</li>
				{/each}
			</ul>
		{:else}
			<div class="legend ui ramp">
				<span>fewer</span>
				<span class="bar"></span>
				<span>more {mode === 'absolute' ? 'total exposures' : 'exposures per adult user'}</span>
			</div>
		{/if}
	</div>

	<div class="pick-country ui">
		<label for="country-choice">Explore a country</label>
		<select id="country-choice" bind:value={current}>
			{#each [...rows].sort((a, b) => a.name.localeCompare(b.name)) as row}<option value={row.id}>
					{row.name}
				</option>{/each}
		</select>
	</div>
	<div class="grid">
		<svg
			class="map"
			viewBox="0 0 {shapes.width} {shapes.height}"
			role="group"
			aria-label="Map of the EU and the UK. Choose a country to see its rule and figures."
		>
			<path class="land" d={shapes.land} />
			{#each shapes.countries as c (c.id)}
				<path
					class="country"
					class:on={c.id === current}
					d={c.d}
					fill={fill(c.id)}
					role="button"
					tabindex="0"
					aria-label={byId[c.id]?.name ?? c.id}
					aria-pressed={c.id === current}
					onmouseenter={() => pick(c.id)}
					onfocus={() => pick(c.id)}
					onclick={() => pick(c.id)}
					onkeydown={(e) => {
						if (e.key === 'Enter' || e.key === ' ') {
							e.preventDefault();
							pick(c.id);
						}
					}}
				/>
			{/each}
			{#each shapes.countries.filter((c) => SMALL.has(c.id)) as c (c.id)}
				<circle
					class="dot"
					class:on={c.id === current}
					cx={c.cx}
					cy={c.cy}
					r="7"
					fill={fill(c.id)}
					role="presentation"
					onmouseenter={() => pick(c.id)}
				/>
			{/each}
			{#each shapes.countries as c (c.id)}
				{#if byId[c.id]?.regime === 'ban'}
					<text class="code" x={c.cx} y={c.cy + 4}>{c.id}</text>
				{/if}
			{/each}
		</svg>

		<aside class="panel" aria-live="polite">
			{#if info}
				{@const g = regimeOf(info.regime as Regime)}
				{@const Icon = g.icon}
				<p class="name">{info.name}</p>
				<p class="regime ui" style:--c={g.color}>
					<Icon class="icon" aria-hidden="true" />{g.label}
				</p>
				<p class="rule">{info.rule}</p>
				<dl class="stats ui">
					<div>
						<dt>Gambling ads</dt>
						<dd>{fmt(info.ads)}</dd>
					</div>
					<div>
						<dt>Exposures</dt>
						<dd>
							{info.exposures_m < 1 ? info.exposures_m.toFixed(1) : Math.round(info.exposures_m)}M
						</dd>
					</div>
					<div>
						<dt>Per adult user</dt>
						<dd>{info.per_user.toFixed(1)}</dd>
					</div>
				</dl>
				<p class="vs ui">
					{#if info.per_user >= median}
						{(info.per_user / median).toFixed(1)}× the EU median ({median.toFixed(2)} per user)
					{:else}
						{(info.per_user / median).toFixed(2)}× the EU median ({median.toFixed(2)} per user)
					{/if}
				</p>
				{#if info.indicator}
					<p class="found"><b>What we found.</b> {info.indicator}</p>
				{/if}
			{/if}
		</aside>
	</div>

	<section class="examples" aria-label="Selected-country examples">
		<p class="fig-title">Examples from {info?.name ?? 'the selected country'}</p>
		{#if selectedExamples.length}<AdGallery items={selectedExamples} cols={3} />
		{:else}<p class="fig-note">
				No curated creative from this country is included in the portfolio. The aggregate data above
				still cover the selected market.
			</p>{/if}
	</section>

	<div class="rank" aria-label="Exposures per adult user, all countries">
		<p class="ui rank-t">
			Exposures per adult Facebook and Instagram user, real-money gambling ads
		</p>
		<div class="bars">
			{#each ranked as r (r.id)}
				<button
					class="b"
					class:on={r.id === current}
					onmouseenter={() => pick(r.id)}
					onfocus={() => pick(r.id)}
					onclick={() => pick(r.id)}
					aria-label="{r.name}: {r.per_user.toFixed(1)} per user"
				>
					<span class="v ui">{r.id === current ? r.per_user.toFixed(1) : ''}</span>
					<span
						class="col"
						style:height="{(r.per_user / maxPer) * 100}%"
						style:background={regimeOf(r.regime as Regime).color}
					></span>
					<span class="id ui">{r.id}</span>
				</button>
			{/each}
		</div>
	</div>
</div>

<style>
	.pick-country {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.6rem;
		margin: 0.5rem 0 0.9rem;
		font-size: 0.9rem;
		font-weight: 650;
	}
	select {
		font: inherit;
		background: var(--card);
		color: var(--ink);
		border: 1px solid var(--rule);
		border-radius: 5px;
		padding: 0.4rem 0.6rem;
		max-width: 100%;
	}
	.examples {
		padding: 0.8rem 0;
		margin-top: 1rem;
		border-top: 1px solid var(--rule);
	}
	.examples :global(.gallery) {
		grid-template-columns: repeat(auto-fit, minmax(8rem, 13rem));
	}
	.examples :global(.pic img) {
		aspect-ratio: 4/3;
	}

	.controls {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.6rem 1.2rem;
		margin-bottom: 0.8rem;
	}
	.legend {
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 1rem;
		list-style: none;
		margin: 0;
		padding: 0;
		font-size: 0.82rem;
		color: var(--ink-2);
	}
	.legend li {
		display: inline-flex;
		align-items: center;
		gap: 0.4em;
	}
	.sw {
		width: 0.85rem;
		height: 0.85rem;
		border-radius: 3px;
		border: 1px solid rgb(0 0 0 / 0.08);
	}
	.ramp {
		align-items: center;
		gap: 0.5rem;
	}
	.ramp .bar {
		width: 7rem;
		height: 0.6rem;
		border-radius: 3px;
		background: linear-gradient(90deg, color-mix(in oklab, var(--cool) 6%, white), var(--cool));
	}
	.grid {
		display: grid;
		grid-template-columns: minmax(0, 1fr);
		gap: 1rem 1.5rem;
		align-items: start;
	}
	@media (min-width: 52rem) {
		.grid {
			grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr);
		}
	}
	.map {
		width: 100%;
		height: auto;
		display: block;
	}
	.land {
		fill: var(--paper-2);
		stroke: white;
		stroke-width: 0.6;
	}
	.country,
	.dot {
		stroke: white;
		stroke-width: 0.8;
		cursor: pointer;
		transition: fill 0.25s;
		outline: none;
	}
	.country.on,
	.dot.on,
	.country:focus-visible {
		stroke: var(--ink);
		stroke-width: 2;
		paint-order: stroke;
	}
	.code {
		font-family: var(--f-ui);
		font-size: 13px;
		font-weight: 800;
		fill: white;
		text-anchor: middle;
		pointer-events: none;
	}
	.panel {
		border-top: 4px solid var(--accent);
		background: var(--paper-2);
		border-radius: 0 0 var(--radius) var(--radius);
		padding: 1rem 1.1rem 1.1rem;
		min-height: 17rem;
	}
	.name {
		font-family: var(--f-head);
		font-weight: 800;
		font-size: 1.45rem;
		margin: 0 0 0.3rem;
	}
	.regime {
		display: inline-flex;
		align-items: center;
		gap: 0.4em;
		font-size: 0.85rem;
		font-weight: 700;
		margin: 0 0 0.6rem;
		padding: 0.25em 0.6em;
		border-radius: 999px;
		background: white;
		box-shadow: inset 0 0 0 2px var(--c);
	}
	.rule {
		font-size: 0.95rem;
		line-height: 1.5;
		margin: 0 0 0.8rem;
	}
	.stats {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 0.5rem;
		margin: 0 0 0.4rem;
	}
	.stats dt {
		font-size: 0.72rem;
		font-weight: 700;
		letter-spacing: 0.05em;
		text-transform: uppercase;
		color: var(--ink-3);
	}
	.stats dd {
		margin: 0;
		font-size: 1.35rem;
		font-weight: 800;
		font-variant-numeric: tabular-nums;
	}
	.vs {
		font-size: 0.82rem;
		color: var(--ink-3);
		margin: 0 0 0.6rem;
	}
	.found {
		font-size: 0.92rem;
		line-height: 1.5;
		margin: 0;
		padding-top: 0.6rem;
		border-top: 1px solid var(--rule);
	}
	.rank {
		margin-top: 1.2rem;
	}
	.rank-t {
		font-size: 0.82rem;
		font-weight: 650;
		color: var(--ink-2);
		margin: 0 0 0.4rem;
	}
	.bars {
		display: grid;
		grid-template-columns: repeat(28, minmax(0, 1fr));
		gap: 2px;
		height: 7.5rem;
	}
	.b {
		display: flex;
		flex-direction: column;
		justify-content: flex-end;
		align-items: center;
		border: 0;
		padding: 0;
		background: none;
		cursor: pointer;
		min-width: 0;
		height: 100%;
	}
	.col {
		width: 100%;
		border-radius: 2px 2px 0 0;
		min-height: 2px;
		opacity: 0.85;
	}
	.b.on .col {
		opacity: 1;
		outline: 2px solid var(--ink);
	}
	.v {
		font-size: 0.72rem;
		font-weight: 800;
		height: 1rem;
	}
	.id {
		font-size: 0.62rem;
		font-weight: 650;
		color: var(--ink-3);
		margin-top: 2px;
	}
	.b.on .id {
		color: var(--ink);
		font-weight: 800;
	}
</style>
