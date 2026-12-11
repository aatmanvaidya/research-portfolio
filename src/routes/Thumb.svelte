<!--
  Small drawn tiles for the home page, for projects without a picture of their own. They read the
  palette of the theme class on the list item they sit in.
-->
<script lang="ts" module>
	export type Art = 'overview' | 'health' | 'info' | 'indic' | 'feluda';
</script>

<script lang="ts">
	let { kind }: { kind: Art } = $props();
</script>

<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false">
	<rect width="64" height="64" fill="var(--accent-soft)" />
	{#if kind === 'overview'}
		<!-- three ad cards, one per market, with a die on the front one -->
		<rect
			x="7"
			y="13"
			width="24"
			height="34"
			rx="4"
			fill="var(--cool)"
			transform="rotate(-10 19 30)"
		/>
		<rect
			x="33"
			y="13"
			width="24"
			height="34"
			rx="4"
			fill="var(--cool-2)"
			transform="rotate(10 45 30)"
		/>
		<rect
			x="19"
			y="17"
			width="26"
			height="36"
			rx="4"
			fill="#fff"
			stroke="var(--hot)"
			stroke-width="2"
		/>
		<g fill="var(--hot)">
			<circle cx="26" cy="25" r="2.3" />
			<circle cx="38" cy="25" r="2.3" />
			<circle cx="32" cy="35" r="2.3" />
			<circle cx="26" cy="45" r="2.3" />
			<circle cx="38" cy="45" r="2.3" />
		</g>
	{:else if kind === 'health'}
		<!-- a question with a pulse line, and the reply -->
		<path
			d="M8 12h36a5 5 0 0 1 5 5v15a5 5 0 0 1-5 5H20l-8 7v-7H8a5 5 0 0 1-5-5V17a5 5 0 0 1 5-5z"
			fill="#fff"
		/>
		<polyline
			points="9,25 17,25 21,17 27,33 31,22 34,25 43,25"
			fill="none"
			stroke="var(--hot)"
			stroke-width="2.6"
			stroke-linecap="round"
			stroke-linejoin="round"
		/>
		<path
			d="M26 40h28a5 5 0 0 1 5 5v6a5 5 0 0 1-5 5h-3v5l-6-5H26a5 5 0 0 1-5-5v-6a5 5 0 0 1 5-5z"
			fill="var(--cool)"
		/>
		<g fill="#fff">
			<circle cx="32" cy="48" r="1.8" />
			<circle cx="39" cy="48" r="1.8" />
			<circle cx="46" cy="48" r="1.8" />
		</g>
	{:else if kind === 'info'}
		<!-- a search box, a chat reply and a video, joined in one task -->
		<path
			d="M20 22 L40 32 L24 46"
			fill="none"
			stroke="var(--cool-2)"
			stroke-width="2"
			stroke-dasharray="3 3"
		/>
		<rect
			x="5"
			y="9"
			width="38"
			height="13"
			rx="6.5"
			fill="#fff"
			stroke="var(--cool)"
			stroke-width="1.6"
		/>
		<circle cx="13" cy="15.5" r="3.2" fill="none" stroke="var(--cool)" stroke-width="1.8" />
		<line
			x1="15.4"
			y1="17.9"
			x2="17.6"
			y2="20.1"
			stroke="var(--cool)"
			stroke-width="1.8"
			stroke-linecap="round"
		/>
		<rect x="21" y="14.5" width="16" height="2.2" rx="1.1" fill="var(--cool-2)" />
		<path
			d="M30 26h24a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4h-2v5l-6-5H30a4 4 0 0 1-4-4v-8a4 4 0 0 1 4-4z"
			fill="var(--cool)"
		/>
		<rect x="31" y="31" width="20" height="2.2" rx="1.1" fill="#fff" />
		<rect x="31" y="36" width="13" height="2.2" rx="1.1" fill="#fff" />
		<rect x="8" y="42" width="24" height="16" rx="4" fill="var(--hot)" />
		<path d="M17 46 L25 50 L17 54 Z" fill="#fff" />
	{:else if kind === 'indic'}
		<!-- capability falling away across languages -->
		<line x1="8" y1="52" x2="58" y2="52" stroke="var(--ink-3)" stroke-width="1.4" />
		{#each [36, 27, 22, 17, 12, 9, 6] as h, i (i)}
			<rect
				x={10 + i * 7}
				y={52 - h}
				width="5"
				height={h}
				rx="1.2"
				fill={i === 0 ? 'var(--cool)' : 'var(--accent)'}
				opacity={i === 0 ? 1 : 1 - i * 0.09}
			/>
		{/each}
	{:else if kind === 'feluda'}
		<!-- a grid of media, a lens finding the matches -->
		{#each Array.from({ length: 9 }, (_, i) => i) as i (i)}
			<rect
				x={7 + (i % 3) * 14}
				y={7 + Math.floor(i / 3) * 14}
				width="11"
				height="11"
				rx="2"
				fill={i === 0 || i === 4 || i === 5 ? 'var(--hot)' : '#fff'}
				stroke="var(--cool-2)"
				stroke-width="1"
			/>
		{/each}
		<circle
			cx="38"
			cy="36"
			r="11"
			fill="rgb(255 255 255 / 0.55)"
			stroke="var(--cool)"
			stroke-width="3.2"
		/>
		<line
			x1="46"
			y1="44"
			x2="56"
			y2="54"
			stroke="var(--cool)"
			stroke-width="4.4"
			stroke-linecap="round"
		/>
	{/if}
</svg>

<style>
	svg {
		display: block;
		width: 100%;
		height: 100%;
	}
</style>
