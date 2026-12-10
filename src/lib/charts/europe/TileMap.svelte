<!-- Europe as a grid of squares. Colour: gambling-ad exposure per user, or youth reach vs. users. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	const POS: Record<string, [number, number, string]> = {
		SE: [4, 0, 'Sweden'],
		FI: [5, 0, 'Finland'],
		IE: [1, 1, 'Ireland'],
		GB: [2, 1, 'United Kingdom'],
		DK: [4, 1, 'Denmark'],
		EE: [6, 1, 'Estonia'],
		NL: [3, 2, 'Netherlands'],
		DE: [4, 2, 'Germany'],
		PL: [5, 2, 'Poland'],
		LV: [6, 2, 'Latvia'],
		FR: [2, 3, 'France'],
		BE: [3, 3, 'Belgium'],
		CZ: [4, 3, 'Czechia'],
		SK: [5, 3, 'Slovakia'],
		LT: [6, 3, 'Lithuania'],
		PT: [0, 4, 'Portugal'],
		ES: [1, 4, 'Spain'],
		LU: [3, 4, 'Luxembourg'],
		AT: [4, 4, 'Austria'],
		HU: [5, 4, 'Hungary'],
		RO: [6, 4, 'Romania'],
		IT: [3, 5, 'Italy'],
		SI: [4, 5, 'Slovenia'],
		HR: [5, 5, 'Croatia'],
		BG: [6, 5, 'Bulgaria'],
		MT: [3, 6, 'Malta'],
		GR: [6, 6, 'Greece'],
		CY: [7, 6, 'Cyprus']
	};
	const BANNED = new Set(['IT', 'BE', 'BG', 'LV', 'FI']);
	const byC = Object.fromEntries(europe.countries.map((c) => [c.country, c]));
	const eu = europe.countries
		.filter((c) => c.region === 'EU')
		.map((c) => c.exposures_per_user)
		.sort((a, b) => a - b);
	const median = eu[Math.floor(eu.length / 2)];

	let mode = $state<'exposure' | 'young'>('exposure');
	let hover = $state<string | null>('IT');

	const value = (k: string) => {
		const c = byC[k];
		if (!c) return null;
		return mode === 'exposure' ? c.exposures_per_user / median : c.young_ratio;
	};
	const fill = (v: number | null) => {
		if (v === null) return 'var(--paper-2)';
		const t = Math.max(
			0,
			Math.min(1, mode === 'exposure' ? Math.log2(v) / 4 + 0.5 : (v - 0.15) / 1.2)
		);
		return `color-mix(in oklab, var(--sindoor) ${Math.round(8 + t * 86)}%, var(--card))`;
	};
	const S = 64;
	const info = $derived(hover ? byC[hover] : null);
</script>

<div class="toggle" role="group" aria-label="Colour by">
	<button aria-pressed={mode === 'exposure'} onclick={() => (mode = 'exposure')}>
		Exposure per user
	</button>
	<button aria-pressed={mode === 'young'} onclick={() => (mode = 'young')}>
		Reach among 18–24s
	</button>
</div>

<div class="mapwrap">
	<svg
		viewBox="-4 -4 {8 * S + 8} {7 * S + 8}"
		class="map"
		role="img"
		aria-label="Tile map of European countries"
	>
		<defs>
			<pattern
				id="ban"
				width="7"
				height="7"
				patternUnits="userSpaceOnUse"
				patternTransform="rotate(45)"
			>
				<line x1="0" y1="0" x2="0" y2="7" stroke="var(--ink)" stroke-width="1.6" opacity="0.55" />
			</pattern>
		</defs>
		{#each Object.entries(POS) as [k, [cx, cy, name]] (k)}
			{@const v = value(k)}
			<g
				class="tile"
				class:on={hover === k}
				transform="translate({cx * S},{cy * S})"
				role="button"
				tabindex="0"
				aria-label={name}
				onmouseenter={() => (hover = k)}
				onfocus={() => (hover = k)}
			>
				<rect width={S - 5} height={S - 5} rx="3" style:fill={fill(v)} />
				{#if BANNED.has(k)}<rect width={S - 5} height={S - 5} rx="3" fill="url(#ban)" />{/if}
				<text x="6" y="19" class="code">{k}</text>
				{#if v !== null}
					<text x={S - 11} y={S - 12} text-anchor="end" class="v">
						{mode === 'exposure' ? v.toFixed(1) + '×' : v.toFixed(2)}
					</text>
				{/if}
			</g>
		{/each}
	</svg>
	<aside class="panel card">
		{#if info && hover}
			<p class="kicker">{POS[hover][2]}</p>
			{#if BANNED.has(hover)}<p class="ban ui">
					Gambling ads banned or reserved for a state monopoly
				</p>{/if}
			<p class="ui line">
				<b class="num">{(info.exposures / 1e6).toFixed(1)}M</b> exposures from
				<b>{info.ads.toLocaleString('en-GB')}</b>
				ads by {info.networks.toLocaleString('en-GB')} advertiser networks
			</p>
			<p class="ui line">
				<b class="num">{(info.exposures_per_user / median).toFixed(2)}×</b> the EU median exposure per
				user
			</p>
			<p class="ui line">
				<b class="num">{info.young_ratio.toFixed(2)}</b> reach among 18–24s relative to their share of
				users
			</p>
			<p class="ui line">
				<b class="num">{Math.round(info.floor_24 * 100)}%</b> of exposures from ads with an age floor
				of 24 or more
			</p>
		{:else if hover}
			<p class="kicker">{POS[hover][2]}</p>
			<p class="ui">No ads in the sample.</p>
		{/if}
		<p class="key ui"><span class="hatch"></span> ban or state monopoly on gambling advertising</p>
	</aside>
</div>

<style>
	.mapwrap {
		display: grid;
		gap: 1.2rem;
		margin-top: 0.8rem;
		align-items: start;
	}
	@media (min-width: 44rem) {
		.mapwrap {
			grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr);
		}
	}
	.map {
		width: 100%;
		height: auto;
	}
	.tile {
		cursor: pointer;
		outline: none;
	}
	.tile rect:first-child {
		stroke: var(--rule);
		stroke-width: 1;
		transition: fill 0.4s;
	}
	.tile.on rect:first-child,
	.tile:focus-visible rect:first-child {
		stroke: var(--ink);
		stroke-width: 2.5;
	}
	.code {
		font-family: var(--f-ui);
		font-weight: 700;
		font-size: 15px;
		fill: var(--ink);
	}
	.v {
		font-family: var(--f-num);
		font-size: 18px;
		fill: var(--ink);
	}
	.panel {
		padding: 1rem 1.1rem 0.8rem;
	}
	.panel p {
		margin: 0 0 0.5rem;
	}
	.ban {
		color: var(--sindoor);
		font-weight: 700;
		font-size: 0.95rem;
	}
	.line {
		font-size: 0.98rem;
		line-height: 1.3;
	}
	.line .num {
		font-size: 1.45rem;
		color: var(--sindoor);
	}
	.key {
		font-size: 0.85rem;
		color: var(--ink-3);
		display: flex;
		align-items: center;
		gap: 0.4rem;
		margin-top: 0.8rem !important;
	}
	.hatch {
		display: inline-block;
		width: 1.1rem;
		height: 1.1rem;
		border: 1px solid var(--rule);
		background: repeating-linear-gradient(45deg, transparent 0 3px, rgb(35 30 26 / 0.55) 3px 4.5px);
	}
</style>
