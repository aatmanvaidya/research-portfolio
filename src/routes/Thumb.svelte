<!--
  Small pen-and-ink tiles for the home page, for projects without a picture of their own. Black
  line and hatching from InkDefs.svelte, with one spot colour: the accent of the theme class on the
  list item they sit in, so each tile matches its story.
-->
<script lang="ts" module>
	export type Art = 'overview' | 'health' | 'info' | 'indic' | 'feluda';
</script>

<script lang="ts">
	let { kind }: { kind: Art } = $props();

	const ink = 'var(--ink-line)';
	const paper = 'var(--ink-paper)';
	const spot = 'var(--accent)';
</script>

<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false">
	<rect width="64" height="64" fill={paper} />
	<rect width="64" height="64" fill="url(#ink-stipple)" opacity="0.55" />
	<g filter="url(#ink-line-sm)">
		{#if kind === 'overview'}
			<!-- the same ad in three markets: two cards behind, the front one with a die -->
			<g transform="rotate(-13 18 33)">
				<rect
					x="5"
					y="15"
					width="24"
					height="34"
					rx="3"
					fill={paper}
					stroke={ink}
					stroke-width="2"
				/>
				<rect x="5" y="15" width="24" height="34" rx="3" fill="url(#ink-hatch)" />
			</g>
			<g transform="rotate(13 46 33)">
				<rect
					x="35"
					y="15"
					width="24"
					height="34"
					rx="3"
					fill={paper}
					stroke={ink}
					stroke-width="2"
				/>
				<rect x="35" y="15" width="24" height="34" rx="3" fill="url(#ink-cross)" />
			</g>
			<rect x="22" y="19" width="26" height="38" rx="3" fill={ink} />
			<rect
				x="19"
				y="16"
				width="26"
				height="38"
				rx="3"
				fill={paper}
				stroke={ink}
				stroke-width="2.2"
			/>
			<rect
				x="22"
				y="19"
				width="20"
				height="20"
				rx="2"
				fill={spot}
				stroke={ink}
				stroke-width="1.6"
			/>
			<g transform="rotate(-12 32 29)">
				<rect
					x="26"
					y="23"
					width="12"
					height="12"
					rx="2.5"
					fill={paper}
					stroke={ink}
					stroke-width="1.5"
				/>
				<circle cx="29" cy="26" r="1.3" fill={ink} />
				<circle cx="32" cy="29" r="1.3" fill={ink} />
				<circle cx="35" cy="32" r="1.3" fill={ink} />
			</g>
			<rect x="22" y="44" width="20" height="6" rx="3" fill={ink} />
		{:else if kind === 'health'}
			<!-- a strip of capsules, two taken, and a question about them with a pulse in it -->
			<g transform="rotate(-14 21 43)">
				<rect
					x="6"
					y="27"
					width="30"
					height="32"
					rx="3"
					fill={paper}
					stroke={ink}
					stroke-width="2"
				/>
				<rect x="6" y="27" width="30" height="32" rx="3" fill="url(#ink-hatch-wide)" />
				{#each [0, 1, 2, 3, 4, 5] as i (i)}
					<rect
						x={9.5 + (i % 2) * 13.5}
						y={31 + Math.floor(i / 2) * 9.5}
						width="9.5"
						height="6"
						rx="3"
						fill={i === 1 || i === 4 ? ink : paper}
						stroke={ink}
						stroke-width="1.5"
					/>
				{/each}
			</g>
			<path
				d="M24 5h30a5 5 0 0 1 5 5v14a5 5 0 0 1-5 5H38l-8 7v-7h-6a5 5 0 0 1-5-5V10a5 5 0 0 1 5-5z"
				fill={spot}
				stroke={ink}
				stroke-width="2.2"
				stroke-linejoin="round"
			/>
			<polyline
				points="23,17 29,17 32,10 37,24 41,13 44,17 55,17"
				fill="none"
				stroke={paper}
				stroke-width="2.4"
				stroke-linecap="round"
				stroke-linejoin="round"
			/>
		{:else if kind === 'info'}
			<!-- a search box, a chatbot's reply and a video: one task across all three -->
			<rect
				x="4"
				y="6"
				width="44"
				height="13"
				rx="6.5"
				fill={paper}
				stroke={ink}
				stroke-width="2.2"
			/>
			<circle cx="11.5" cy="12.5" r="3.1" fill="none" stroke={ink} stroke-width="1.8" />
			<path d="M13.8 14.8 L16.4 17.4" stroke={ink} stroke-width="2" stroke-linecap="round" />
			<path d="M21 12.5 H40" stroke={ink} stroke-width="2.4" stroke-linecap="round" />
			<path
				d="M24 24h31a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4h-3v6l-7-6H24a4 4 0 0 1-4-4V28a4 4 0 0 1 4-4z"
				fill={spot}
				stroke={ink}
				stroke-width="2.2"
				stroke-linejoin="round"
			/>
			<path d="M26 30 H53 M26 36 H44" stroke={paper} stroke-width="2.4" stroke-linecap="round" />
			<rect x="4" y="40" width="27" height="19" rx="3" fill={ink} />
			<path d="M14 44.5 L22 49.5 L14 54.5 Z" fill={paper} />
		{:else if kind === 'indic'}
			<!-- what a model can do, falling away across languages -->
			{#each [38, 29, 23, 18, 13, 9, 6] as h, i (i)}
				<rect
					x={7 + i * 7.4}
					y={54 - h}
					width="5.4"
					height={h}
					fill={i === 0 ? spot : paper}
					stroke={ink}
					stroke-width="1.6"
				/>
				{#if i > 0}
					<rect x={7 + i * 7.4} y={54 - h} width="5.4" height={h} fill="url(#ink-hatch-fine)" />
				{/if}
			{/each}
			<path d="M4 54.5 H60" stroke={ink} stroke-width="2.6" stroke-linecap="round" />
			<path
				d="M38 6h18a4 4 0 0 1 4 4v7a4 4 0 0 1-4 4h-9l-5 5v-5h-4a4 4 0 0 1-4-4v-7a4 4 0 0 1 4-4z"
				fill={paper}
				stroke={ink}
				stroke-width="2"
				stroke-linejoin="round"
			/>
			<g fill={ink}>
				<circle cx="42" cy="13.5" r="1.6" />
				<circle cx="47" cy="13.5" r="1.6" />
				<circle cx="52" cy="13.5" r="1.6" />
			</g>
		{:else if kind === 'feluda'}
			<!-- a wall of forwarded images, and a lens picking out the copies -->
			{#each Array.from({ length: 9 }, (_, i) => i) as i (i)}
				{@const x = 5 + (i % 3) * 14}
				{@const y = 5 + Math.floor(i / 3) * 14}
				<rect
					{x}
					{y}
					width="12"
					height="12"
					fill={i === 0 || i === 4 || i === 5 ? spot : paper}
					stroke={ink}
					stroke-width="1.6"
				/>
				{#if i === 1 || i === 6 || i === 8}
					<rect {x} {y} width="12" height="12" fill="url(#ink-hatch-fine)" />
				{:else if i === 2 || i === 3 || i === 7}
					<path d="M{x + 1.5} {y + 10.5} l3.5 -5 2.5 3 2 -2 2 4 Z" fill={ink} />
				{/if}
			{/each}
			<circle
				cx="40"
				cy="38"
				r="11.5"
				fill={paper}
				fill-opacity="0.55"
				stroke={ink}
				stroke-width="3.4"
			/>
			<path d="M48.5 46.5 L58 56" stroke={ink} stroke-width="5.4" stroke-linecap="round" />
		{/if}
	</g>
</svg>

<style>
	svg {
		display: block;
		width: 100%;
		height: 100%;
	}
</style>
