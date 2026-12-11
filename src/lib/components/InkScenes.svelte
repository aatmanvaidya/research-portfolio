<!--
	Narrative pen-and-ink illustrations across the story pages, drawn in the same Votes-in-a-Name
	idiom as HomeArt.svelte and Thumb.svelte: warm black ink (#ink-line), stipple and diagonal
	hatching from InkDefs.svelte, and each story's own spot accent.
-->
<script lang="ts">
	let {
		scene
	}: {
		scene: 'three-screens' | 'delivery-gate' | 'workshop-table' | 'whatsapp-tipline';
	} = $props();
</script>

{#snippet smallHead(flip: boolean, glasses: boolean, longHair: boolean)}
	<g transform="scale({flip ? -1 : 1} 1)">
		{#if longHair}
			<path
				d="M-8 -4 C-10 -13 7 -15 9 -4 C10 2 9.5 9 11.5 19 Q0 22 -11 19 C-9.5 10 -9.5 2 -8 -4 Z"
				fill="var(--ink-line)"
			/>
		{/if}
		<path d="M-4 6 L3.5 7.5 L4 15 L-4.5 15 Z" fill="var(--ink-paper)" />
		<path
			d="M-4 6 L-4.5 15 M3.5 7.5 L4 15"
			fill="none"
			stroke="var(--ink-line)"
			stroke-width="1.5"
		/>
		<path
			d="M-7 -1 C-10.5 -2.2 -10.8 4 -6.8 4.5 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.4"
		/>
		<path
			d="M-6.8 -7 C-6 -12 4 -13.5 7.4 -8 C9 -4.5 8.8 0.8 8 3.5 C7.3 7.4 4.6 11.2 1.2 11.5 C-2.8 11.8 -6 8.8 -7.4 4.6 C-8.5 0.6 -8.5 -4 -6.8 -7 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="1.6"
			stroke-linejoin="round"
		/>
		<g fill="none" stroke="var(--ink-line)" stroke-width="1.2" stroke-linecap="round">
			<path d="M-3.5 -1 Q-1.8 -3.2 -0.1 -1.6 M3 -1.6 Q4.8 -3.8 6.6 -2" />
			<path d="M3.1 -1.4 C2.5 1.4 5.8 3.4 5.1 5.1 C4.6 6.2 3.1 6.4 2.4 5.5" />
			<path d="M1 8.2 Q3.1 9.5 5.1 8" />
		</g>
		<g fill="var(--ink-line)">
			<circle cx="-0.3" cy="-0.9" r="0.95" />
			<circle cx="6.1" cy="-1.2" r="0.95" />
			{#if longHair}
				<path
					d="M8.3 -3.4 C7.3 -7.3 4 -9 2 -8.7 C-1.3 -8 -4.6 -6 -6 -2.6 C-6.6 -0.6 -6.9 2 -7.6 4.6 L-8.8 4.6 C-9.8 -4 -7.3 -13 0.7 -13.2 C6 -13.2 9.4 -8.7 8.3 -3.4 Z"
				/>
			{:else}
				<path
					d="M-7.8 -0.8 C-9 -9.5 -4 -13 1.4 -13 C6.2 -13 9 -9.5 8.3 -4 C6 -6.4 2 -7.4 -2 -6 C-4 -5.3 -5.7 -3.6 -6.4 -0.8 Z"
				/>
			{/if}
		</g>
		{#if glasses}
			<g fill="none" stroke="var(--ink-line)" stroke-width="1.15">
				<path d="M-7.2 -2.2 H8" />
				<rect x="-2.8" y="-2.2" width="4.6" height="3.2" rx="0.7" />
				<rect x="3.6" y="-2.2" width="4.3" height="3.2" rx="0.7" />
			</g>
		{/if}
	</g>
{/snippet}

{#if scene === 'three-screens'}
	<figure
		class="ink-scene"
		aria-label="Three records of gambling promotion: phone ads and app reviews in India, algorithmic delivery in Europe, and news graphics on US cable television"
	>
		<svg viewBox="0 0 680 186" role="img" aria-hidden="true">
			<rect x="4" y="4" width="672" height="178" rx="10" fill="var(--ink-paper)" />
			<rect x="4" y="4" width="672" height="178" rx="10" fill="url(#ink-stipple)" opacity="0.5" />
			<g filter="url(#ink-line)">
				<!-- dividers -->
				<line
					x1="228"
					y1="18"
					x2="228"
					y2="168"
					stroke="var(--ink-line)"
					stroke-width="1.6"
					stroke-dasharray="4 4"
				/>
				<line
					x1="452"
					y1="18"
					x2="452"
					y2="168"
					stroke="var(--ink-line)"
					stroke-width="1.6"
					stroke-dasharray="4 4"
				/>

				<!-- PANEL 1: INDIA (Ad promise vs 1-star review) -->
				<g transform="translate(22 24)">
					<rect x="4" y="4" width="66" height="106" rx="8" fill="url(#ink-hatch)" />
					<rect
						width="66"
						height="106"
						rx="8"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2.2"
					/>
					<rect
						x="7"
						y="14"
						width="52"
						height="44"
						rx="3"
						fill="var(--hot)"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
					<path
						d="M12 50 Q30 48 41 34 T54 21"
						fill="none"
						stroke="var(--ink-paper)"
						stroke-width="2.4"
						stroke-linecap="round"
					/>
					<path
						transform="translate(53 21) rotate(-30)"
						d="M5 0 L-4 -2 L-6 -4 L-5 0 L-6 3 L-2 2 Z"
						fill="var(--ink-paper)"
					/>
					<path
						d="M11 68 H52 M11 76 H40"
						stroke="var(--ink-line)"
						stroke-width="2"
						stroke-linecap="round"
					/>
					<rect x="9" y="85" width="48" height="12" rx="6" fill="var(--ink-line)" />

					<!-- curved arrow to 1-star review card -->
					<path
						d="M76 56 H98 M93 51 L99 56 L93 61"
						fill="none"
						stroke="var(--ink-line)"
						stroke-width="1.9"
						stroke-linecap="round"
						stroke-linejoin="round"
					/>

					<g transform="translate(104 24)">
						<rect x="4" y="4" width="84" height="68" rx="5" fill="url(#ink-hatch-wide)" />
						<rect
							width="84"
							height="68"
							rx="5"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2"
						/>
						<circle cx="14" cy="15" r="4.5" fill="var(--hot)" />
						<circle
							cx="27"
							cy="15"
							r="3.5"
							fill="none"
							stroke="var(--ink-line)"
							stroke-width="1.3"
						/>
						<circle
							cx="38"
							cy="15"
							r="3.5"
							fill="none"
							stroke="var(--ink-line)"
							stroke-width="1.3"
						/>
						<circle
							cx="49"
							cy="15"
							r="3.5"
							fill="none"
							stroke="var(--ink-line)"
							stroke-width="1.3"
						/>
						<circle
							cx="60"
							cy="15"
							r="3.5"
							fill="none"
							stroke="var(--ink-line)"
							stroke-width="1.3"
						/>
						<path
							d="M10 30 H74 M10 39 H66 M10 48 H52"
							stroke="var(--ink-line)"
							stroke-width="1.9"
							stroke-linecap="round"
						/>
						<rect x="10" y="55" width="38" height="6" rx="2" fill="var(--hot)" />
					</g>
				</g>

				<!-- PANEL 2: EUROPE (Open gate -> Algorithmic chute -> Young men) -->
				<g transform="translate(244 24)">
					<!-- Open targeting card -->
					<rect
						x="0"
						y="28"
						width="52"
						height="58"
						rx="5"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2"
					/>
					<rect
						x="7"
						y="36"
						width="8"
						height="8"
						rx="1.5"
						fill="var(--cool)"
						stroke="var(--ink-line)"
						stroke-width="1.3"
					/>
					<path
						d="M9 40 l2 2 3.5 -4"
						fill="none"
						stroke="var(--ink-paper)"
						stroke-width="1.5"
						stroke-linecap="round"
					/>
					<path
						d="M20 40 H44 M7 53 H43 M7 62 H36 M7 71 H41"
						stroke="var(--ink-line)"
						stroke-width="1.8"
						stroke-linecap="round"
					/>

					<!-- Sorting funnel -->
					<path
						d="M64 24 L98 42 V72 L64 90 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2"
						stroke-linejoin="round"
					/>
					<path d="M64 24 L98 42 V72 L64 90 Z" fill="url(#ink-cross)" opacity="0.45" />
					<!-- 3 rays going up to young men, 1 faint dashed ray below -->
					<path
						d="M102 48 L136 26 M102 55 L136 52 M102 61 L136 74"
						stroke="var(--hot)"
						stroke-width="2.4"
						stroke-linecap="round"
					/>
					<path
						d="M102 68 L136 102"
						stroke="var(--ink-line)"
						stroke-width="1.3"
						stroke-dasharray="3 3"
					/>

					<!-- Recipients -->
					<g transform="translate(158 18)">{@render smallHead(true, false, false)}</g>
					<g transform="translate(158 58)">{@render smallHead(true, true, false)}</g>
					<g transform="translate(158 98)" opacity="0.55">{@render smallHead(true, false, true)}</g>
				</g>

				<!-- PANEL 3: US TELEVISION (Wall-mounted news broadcast with odds chyron) -->
				<g transform="translate(474 22)">
					<rect x="6" y="6" width="176" height="106" rx="6" fill="var(--ink-line)" />
					<rect x="13" y="13" width="162" height="92" rx="2" fill="var(--ink-paper)" />
					<rect x="13" y="13" width="162" height="92" fill="url(#ink-hatch-wide)" opacity="0.4" />
					<!-- news anchor at desk -->
					<g transform="translate(52 44)">
						{@render smallHead(false, false, false)}
						<path d="M-19 36 Q-18 17 0 16 Q18 17 19 36 Z" fill="var(--ink-line)" />
						<path d="M-4 16 L0 26 L4 16" fill="var(--ink-paper)" />
					</g>
					<!-- odds chart card beside anchor -->
					<rect
						x="92"
						y="23"
						width="74"
						height="52"
						rx="3"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.8"
					/>
					<rect x="101" y="48" width="12" height="20" fill="var(--ink-line)" />
					<rect
						x="121"
						y="34"
						width="12"
						height="34"
						fill="var(--hot)"
						stroke="var(--ink-line)"
						stroke-width="1.4"
					/>
					<rect
						x="141"
						y="54"
						width="12"
						height="14"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.4"
					/>
					<!-- news ticker bar -->
					<rect x="13" y="84" width="162" height="21" fill="var(--hot)" />
					<path
						d="M22 94.5 H68 M78 94.5 H118 M128 94.5 H164"
						stroke="var(--ink-paper)"
						stroke-width="2.6"
						stroke-linecap="round"
					/>
					<!-- TV stand -->
					<path d="M76 112 H112 L120 122 H68 Z" fill="var(--ink-line)" />
				</g>

				<rect
					x="4"
					y="4"
					width="672"
					height="178"
					rx="10"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.4"
				/>
			</g>
			<!-- Crisp HTML-matched labels outside the displacement filter -->
			<g class="ink-labels ui" font-size="12" font-weight="750" fill="var(--ink)">
				<text x="114" y="166" text-anchor="middle">
					1 · India: pitch in the feed, harm in reviews
				</text>
				<text x="340" y="166" text-anchor="middle">
					2 · Europe: open targeting, skewed delivery
				</text>
				<text x="564" y="166" text-anchor="middle">3 · US TV: market odds inside the news</text>
			</g>
		</svg>
	</figure>
{:else if scene === 'delivery-gate'}
	<figure
		class="ink-scene"
		aria-label="An advertiser leaves targeting open to all genders and ages 18 to 65+, while the delivery algorithm steers most exposures to young men"
	>
		<svg viewBox="0 0 640 164" role="img" aria-hidden="true">
			<rect x="4" y="4" width="632" height="156" rx="10" fill="var(--ink-paper)" />
			<rect x="4" y="4" width="632" height="156" rx="10" fill="url(#ink-stipple)" opacity="0.5" />
			<g filter="url(#ink-line)">
				<!-- Left: advertiser targeting box -->
				<g transform="translate(24 24)">
					<rect x="4" y="4" width="142" height="100" rx="6" fill="url(#ink-hatch)" />
					<rect
						width="142"
						height="100"
						rx="6"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2.2"
					/>
					<rect
						x="12"
						y="14"
						width="11"
						height="11"
						rx="2"
						fill="var(--cool)"
						stroke="var(--ink-line)"
						stroke-width="1.5"
					/>
					<path
						d="M14.5 19.5 l2.2 2.2 4 -4.5"
						fill="none"
						stroke="var(--ink-paper)"
						stroke-width="1.8"
						stroke-linecap="round"
					/>
					<rect
						x="12"
						y="33"
						width="11"
						height="11"
						rx="2"
						fill="var(--cool)"
						stroke="var(--ink-line)"
						stroke-width="1.5"
					/>
					<path
						d="M14.5 38.5 l2.2 2.2 4 -4.5"
						fill="none"
						stroke="var(--ink-paper)"
						stroke-width="1.8"
						stroke-linecap="round"
					/>
					<path
						d="M30 20 H122 M30 39 H110 M14 62 H126 M14 74 H98"
						stroke="var(--ink-line)"
						stroke-width="2"
						stroke-linecap="round"
					/>
				</g>

				<!-- Middle: platform delivery funnel + creative card -->
				<path
					d="M178 74 H224 M218 68 L225 74 L218 80"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.2"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>
				<g transform="translate(234 20)">
					<path
						d="M0 16 L76 34 V88 L0 106 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2.3"
						stroke-linejoin="round"
					/>
					<path d="M0 16 L76 34 V88 L0 106 Z" fill="url(#ink-hatch-wide)" opacity="0.65" />
					<circle
						cx="36"
						cy="61"
						r="16"
						fill="var(--hot)"
						stroke="var(--ink-line)"
						stroke-width="1.9"
					/>
					<path
						d="M29 61 H43 M36 54 V68"
						stroke="var(--ink-paper)"
						stroke-width="2.2"
						stroke-linecap="round"
					/>
				</g>

				<!-- Delivery streams -->
				<path
					d="M318 66 C362 62 392 38 446 36"
					fill="none"
					stroke="var(--men)"
					stroke-width="4"
					stroke-linecap="round"
				/>
				<path
					d="M318 76 C366 76 398 74 446 74"
					fill="none"
					stroke="var(--men)"
					stroke-width="3.4"
					stroke-linecap="round"
				/>
				<path
					d="M318 88 C362 96 398 118 446 120"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="1.4"
					stroke-dasharray="3.5 3.5"
				/>

				<!-- Right: Delivered audience -->
				<g transform="translate(476 26)">
					{@render smallHead(true, false, false)}
					<rect
						x="18"
						y="-6"
						width="22"
						height="28"
						rx="3"
						fill="var(--men)"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
					<path
						d="M23 3 H35 M23 9 H32"
						stroke="var(--ink-paper)"
						stroke-width="1.6"
						stroke-linecap="round"
					/>
				</g>
				<g transform="translate(542 26)">
					{@render smallHead(true, true, false)}
					<rect
						x="18"
						y="-6"
						width="22"
						height="28"
						rx="3"
						fill="var(--men)"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
					<path
						d="M23 3 H35 M23 9 H32"
						stroke="var(--ink-paper)"
						stroke-width="1.6"
						stroke-linecap="round"
					/>
				</g>
				<g transform="translate(476 70)">
					{@render smallHead(true, false, false)}
					<rect
						x="18"
						y="-6"
						width="22"
						height="28"
						rx="3"
						fill="var(--men)"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
					<path
						d="M23 3 H35 M23 9 H32"
						stroke="var(--ink-paper)"
						stroke-width="1.6"
						stroke-linecap="round"
					/>
				</g>
				<g transform="translate(542 114)" opacity="0.55">
					{@render smallHead(true, false, true)}
				</g>

				<rect
					x="4"
					y="4"
					width="632"
					height="156"
					rx="10"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.4"
				/>
			</g>
			<g class="ui" font-size="11.5" font-weight="750" fill="var(--ink)">
				<text x="95" y="146" text-anchor="middle">Eligibility: all genders, 18–65+</text>
				<text x="272" y="146" text-anchor="middle">Delivery + creative</text>
				<text x="524" y="146" text-anchor="middle">Audience: 69–73% men</text>
			</g>
		</svg>
	</figure>
{:else if scene === 'workshop-table'}
	<figure
		class="ink-scene"
		aria-label="Participatory Hindi prompt-writing workshops with domain experts"
	>
		<svg viewBox="0 0 640 164" role="img" aria-hidden="true">
			<rect x="4" y="4" width="632" height="156" rx="10" fill="var(--ink-paper)" />
			<rect x="4" y="4" width="632" height="156" rx="10" fill="url(#ink-stipple)" opacity="0.5" />
			<g filter="url(#ink-line)">
				<!-- Three workshop participants around notebooks and prompt cards -->
				<g transform="translate(88 46)">
					{@render smallHead(false, true, true)}
					<path
						d="M-20 56 L-18 22 Q-16 16 -7 15 L7 15 Q16 16 18 22 L20 56 Z"
						fill="var(--accent)"
						stroke="var(--ink-line)"
						stroke-width="1.9"
					/>
					<path
						d="M-20 56 L-18 22 Q-16 16 -7 15 L7 15 Q16 16 18 22 L20 56 Z"
						fill="url(#ink-hatch-wide)"
						opacity="0.4"
					/>
				</g>
				<g transform="translate(184 44)">
					{@render smallHead(false, false, false)}
					<path
						d="M-20 58 L-18 22 Q-16 16 -7 15 L7 15 Q16 16 18 22 L20 58 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.9"
					/>
					<path
						d="M-20 58 L-18 22 Q-16 16 -7 15 L7 15 Q16 16 18 22 L20 58 Z"
						fill="url(#ink-check)"
					/>
				</g>
				<g transform="translate(280 46)">
					{@render smallHead(true, true, true)}
					<path
						d="M-20 56 L-18 22 Q-16 16 -7 15 L7 15 Q16 16 18 22 L20 56 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.9"
					/>
					<path
						d="M-19 20 Q0 36 19 20 L18 29 Q0 44 -18 29 Z"
						fill="var(--hot)"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
				</g>

				<!-- Table surface with prompt cards and chai cups -->
				<line x1="36" y1="102" x2="334" y2="102" stroke="var(--ink-line)" stroke-width="2.2" />
				<rect x="36" y="102" width="298" height="24" fill="url(#ink-hatch-wide)" opacity="0.45" />
				<rect
					x="112"
					y="88"
					width="32"
					height="16"
					rx="2"
					fill="var(--hl)"
					stroke="var(--ink-line)"
					stroke-width="1.5"
					transform="rotate(-5 128 96)"
				/>
				<rect
					x="214"
					y="88"
					width="32"
					height="16"
					rx="2"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.5"
					transform="rotate(4 230 96)"
				/>

				<!-- Arrow to tagged prompt deck -->
				<path
					d="M352 74 H402 M395 68 L403 74 L395 80"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.1"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>

				<!-- Tagged Hindi prompt cards -->
				<g transform="translate(422 26)">
					<rect x="12" y="10" width="166" height="86" rx="6" fill="url(#ink-hatch)" />
					<rect
						x="6"
						y="5"
						width="166"
						height="86"
						rx="6"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.8"
					/>
					<rect
						width="166"
						height="86"
						rx="6"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2.2"
					/>
					<!-- Devanagari headline bar (shirorekha) sketch -->
					<path
						d="M16 22 H74 M24 22 V32 M38 22 V32 M54 22 V32 M66 22 V32"
						stroke="var(--ink-line)"
						stroke-width="2"
						stroke-linecap="round"
					/>
					<path
						d="M16 44 H146 M16 55 H124"
						stroke="var(--ink-line)"
						stroke-width="1.9"
						stroke-linecap="round"
					/>
					<rect
						x="16"
						y="66"
						width="44"
						height="11"
						rx="5.5"
						fill="var(--hot)"
						stroke="var(--ink-line)"
						stroke-width="1.3"
					/>
					<rect
						x="66"
						y="66"
						width="54"
						height="11"
						rx="5.5"
						fill="var(--accent)"
						stroke="var(--ink-line)"
						stroke-width="1.3"
					/>
				</g>

				<rect
					x="4"
					y="4"
					width="632"
					height="156"
					rx="10"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.4"
				/>
			</g>
			<g class="ui" font-size="11.5" font-weight="750" fill="var(--ink)">
				<text x="185" y="146" text-anchor="middle">
					24 Hindi-speaking practitioners across 6 workshops
				</text>
				<text x="508" y="146" text-anchor="middle">
					2,000 prompts tagged by hazard, target &amp; persona
				</text>
			</g>
		</svg>
	</figure>
{:else if scene === 'whatsapp-tipline'}
	<figure
		class="ink-scene"
		aria-label="A suspicious clip forwarded on WhatsApp, clustered by Feluda, and examined by fact-checkers"
	>
		<svg viewBox="0 0 640 164" role="img" aria-hidden="true">
			<rect x="4" y="4" width="632" height="156" rx="10" fill="var(--ink-paper)" />
			<rect x="4" y="4" width="632" height="156" rx="10" fill="url(#ink-stipple)" opacity="0.5" />
			<g filter="url(#ink-line)">
				<!-- Left: Phone receiving a forwarded video/voice note -->
				<g transform="translate(38 18)">
					<rect x="5" y="5" width="76" height="106" rx="9" fill="url(#ink-hatch)" />
					<rect
						width="76"
						height="106"
						rx="9"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2.2"
					/>
					<rect
						x="9"
						y="16"
						width="58"
						height="36"
						rx="4"
						fill="var(--hot)"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
					<path d="M33 27 L46 34 L33 41 Z" fill="var(--ink-paper)" />
					<!-- audio waveform bubble below -->
					<rect
						x="9"
						y="60"
						width="58"
						height="20"
						rx="4"
						fill="var(--accent-soft)"
						stroke="var(--ink-line)"
						stroke-width="1.5"
					/>
					<path
						d="M16 70 V66 M22 73 V64 M28 75 V63 M34 71 V67 M40 74 V64 M46 72 V66 M52 70 V68 M58 73 V65"
						stroke="var(--ink-line)"
						stroke-width="1.8"
						stroke-linecap="round"
					/>
				</g>

				<path
					d="M134 72 H186 M179 66 L187 72 L179 78"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.1"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>

				<!-- Middle: Feluda clustering duplicate clips -->
				<g transform="translate(204 26)">
					{#each [0, 1, 2] as k (k)}
						<rect
							x={k * 10}
							y={k * 8}
							width="110"
							height="72"
							rx="5"
							fill={k === 2 ? 'var(--ink-paper)' : 'var(--accent-soft)'}
							stroke="var(--ink-line)"
							stroke-width="1.9"
						/>
					{/each}
					<rect
						x="30"
						y="26"
						width="36"
						height="26"
						rx="2"
						fill="var(--hot)"
						stroke="var(--ink-line)"
						stroke-width="1.5"
					/>
					<path d="M44 34 L54 39 L44 44 Z" fill="var(--ink-paper)" />
					<path
						d="M74 32 H118 M74 41 H112 M74 50 H102 M30 64 H116"
						stroke="var(--ink-line)"
						stroke-width="1.8"
						stroke-linecap="round"
					/>
				</g>

				<path
					d="M352 72 H404 M397 66 L405 72 L397 78"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.1"
					stroke-linecap="round"
					stroke-linejoin="round"
				/>

				<!-- Right: Fact-checker with headphones & forensic report -->
				<g transform="translate(466 46)">
					<!-- headphone band -->
					<path
						d="M-9 -9 C-9 -19 8 -19 9 -9"
						fill="none"
						stroke="var(--ink-line)"
						stroke-width="2.4"
					/>
					{@render smallHead(false, true, false)}
					<rect
						x="-11"
						y="-4"
						width="5"
						height="9"
						rx="2"
						fill="var(--cool)"
						stroke="var(--ink-line)"
						stroke-width="1.3"
					/>
					<path
						d="M-20 56 L-18 22 Q-16 16 -7 15 L7 15 Q16 16 18 22 L20 56 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.9"
					/>
					<path
						d="M-20 56 L-18 22 Q-16 16 -7 15 L7 15 Q16 16 18 22 L20 56 Z"
						fill="url(#ink-hatch-wide)"
						opacity="0.6"
					/>
				</g>
				<g transform="translate(514 34)">
					<rect
						width="84"
						height="64"
						rx="5"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="2"
					/>
					<rect x="8" y="9" width="68" height="14" rx="3" fill="var(--cool)" />
					<path d="M14 16 H56" stroke="var(--ink-paper)" stroke-width="2" stroke-linecap="round" />
					<path
						d="M10 34 H72 M10 44 H62 M10 53 H46"
						stroke="var(--ink-line)"
						stroke-width="1.8"
						stroke-linecap="round"
					/>
				</g>

				<rect
					x="4"
					y="4"
					width="632"
					height="156"
					rx="10"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="2.4"
				/>
			</g>
			<g class="ui" font-size="11.5" font-weight="750" fill="var(--ink)">
				<text x="80" y="146" text-anchor="middle">Forwarded clip on WhatsApp</text>
				<text x="272" y="146" text-anchor="middle">Feluda embeds &amp; clusters copies</text>
				<text x="518" y="146" text-anchor="middle">Forensic review &amp; reply in 7 languages</text>
			</g>
		</svg>
	</figure>
{/if}

<style>
	.ink-scene {
		margin: 1.4rem 0 1.6rem;
	}
	svg {
		display: block;
		width: 100%;
		height: auto;
	}
</style>
