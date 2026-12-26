<!-- Original editorial vignettes. They use a common pen weight, sculpted ink shadows and one
     project-coloured wash, not a UI-card frame. People come from
     InkPeople.svelte; they are illustrative, never data marks. -->
<script lang="ts" module>
	export type SketchKind =
		| 'same-ad'
		| 'ad-review'
		| 'tv'
		| 'targeting'
		| 'delivery'
		| 'audience'
		| 'workshop'
		| 'prompt-stack'
		| 'tipline'
		| 'cluster'
		| 'reviewer'
		| 'research-desk'
		| 'chat'
		| 'context'
		| 'blind'
		| 'aware'
		| 'archive'
		| 'annotation'
		| 'labels';
</script>

<script lang="ts">
	import { arms, backHair, bust, head, plait, type Person, type Wear } from './InkPeople.svelte';

	let { kind, label = '' }: { kind: SketchKind; label?: string } = $props();
	const paper = 'var(--ink-paper)';
	const ink = 'var(--ink-line)';
	const spot = 'var(--accent)';
</script>

{#snippet shadow(d: string)}
	<path {d} fill={ink} stroke="none" opacity=".86" />
	<path {d} fill="url(#ink-hatch-wide)" stroke="none" opacity=".8" />
{/snippet}

{#snippet hatch(d: string)}
	<path {d} fill="url(#ink-hatch-fine)" stroke="none" opacity=".58" />
{/snippet}

<!-- One of the site's people (InkPeople.svelte), to the waist; a table and the arms go over them. -->
{#snippet sitter(p: Person, wear: Wear, tilt = 0)}
	<g stroke="none">
		<g transform="rotate({tilt} 0 14)">{@render backHair(p)}</g>
		{@render bust(wear, false)}
		{#if p.hair === 'braid'}{@render plait(p)}{/if}
		<g transform="rotate({tilt} 0 14)">{@render head(p)}</g>
	</g>
{/snippet}

<!-- A laptop from behind: the lid faces us, the person faces the screen. -->
{#snippet lid()}
	<path d="M2 0 H56 Q59 0 59 3 L60 34 H-2 L-1 3 Q-1 0 2 0Z" fill={ink} />
	<circle cx="29" cy="17" r="5" fill={spot} stroke={paper} stroke-width="1.2" />
	<path d="M4 4 L3.4 14 M8 4 l-0.2 3" stroke={paper} stroke-width=".9" fill="none" />
	<path d="M-7 34 H65 L63 38 H-5Z" fill={paper} />
{/snippet}

<!-- What someone is looking at, floating beside them as on the home page. -->
{#snippet card(type: 'ad' | 'chat' | 'search' | 'video')}
	<path d="M3 3 H51 V37 H3Z" fill="url(#ink-hatch)" stroke="none" />
	<rect width="47" height="33" rx="3" fill={paper} />
	{#if type === 'ad'}
		<path d="M5 5 H42 V22 H5Z" fill={spot} stroke-width="1.1" />
		<circle cx="23" cy="13.5" r="6" fill={paper} stroke-width="1.1" />
		<path
			d="M23 10.6 l2.8 2 -1 3.2 -3.6 0 -1 -3.2Z M23 7.6 V10.6 M20.2 12.6 l-2.8 -.8 M25.8 12.6 l2.8 -.8 M24.8 15.8 l1.8 2.4 M21.2 15.8 l-1.8 2.4"
			fill={ink}
			stroke-width=".8"
		/>
		<path d="M7 27.6 H40" stroke-width="3" />
	{:else if type === 'chat'}
		<path d="M20 5 H40 Q42 5 42 7 V13 H18 V7 Q18 5 20 5Z" fill={ink} stroke-width="1" />
		<path d="M8 17 H36 V28 H12 L7 31 V18Z" fill={spot} stroke-width="1.2" />
		<path d="M12 21 H31 M12 24.6 H25" stroke={paper} class="fine" />
	{:else if type === 'search'}
		<rect x="5" y="5" width="37" height="8.6" rx="4.3" fill={paper} stroke-width="1.3" />
		<circle cx="10.6" cy="9" r="1.9" fill="none" stroke-width="1.1" />
		<path d="M12 10.6 l1.6 1.6 M17 9.3 h14" stroke-width="1.1" />
		<path d="M6 18.6 H30 M6 25.6 H26" stroke={spot} stroke-width="2.2" />
		<path d="M6 21.8 H40 M6 28.8 H36" class="fine" />
	{:else}
		<path d="M5 5 H42 V25 H5Z" fill={spot} stroke-width="1.1" />
		<path d="M20 10 L30 15 L20 20Z" fill={paper} stroke-width="1.2" />
		<path d="M6 29 H41" stroke-width="1.1" />
		<circle cx="18" cy="29" r="1.7" fill={ink} stroke="none" />
	{/if}
{/snippet}

{#snippet phone(type: 'ad' | 'chat' | 'search' | 'video' | 'review', angle = 0)}
	<g transform="rotate({angle} 25 46)">
		<path d="M5 3 Q0 5 1 11 L1 84 Q1 91 8 92 L42 92 Q50 91 50 84 L50 9 Q50 2 43 2Z" fill={ink} />
		<path d="M8 1 Q3 1 3 8 L3 84 Q4 89 9 89 L44 89 Q49 88 49 82 L49 8 Q49 1 44 1Z" fill={paper} />
		<rect x="7" y="10" width="38" height="70" rx="2.4" fill={paper} />
		<path d="M19 6 H33 M21 85 H32 M50 17 v12 M50 33 v10" class="fine" />
		{#if type === 'ad' || type === 'video'}
			<circle cx="13" cy="16" r="3" fill={ink} stroke="none" />
			<path d="M19 15 h19 M19 18 h10" class="fine" />
			<path d="M7 24 H45 V57 H7Z" fill={spot} />
			<path d="M8 57 L18 36 L30 47 L38 31 L45 38 V57Z" fill="url(#ink-hatch)" stroke="none" />
			{#if type === 'ad'}
				<!-- Generic sports creative; no copied branding, odds or promotional claim. -->
				<circle cx="26" cy="39" r="10" fill={paper} />
				<path
					d="M26 34 l4 3 -1 5 -6 0 -2 -5Z M26 29 V34 M21 37 L16 36 M29 42 l4 4 M23 42 l-4 5 M30 37 l5 -2"
					fill={ink}
					stroke-width=".9"
				/>
			{:else}
				<path d="M22 33 L34 40 L22 47Z" fill={paper} />
			{/if}
			<path d="M11 62 H39 M11 67 H30 M11 72 H36" class="fine" />
		{:else if type === 'chat'}
			<path d="M16 16 h23 q3 0 3 3 v12 h-23 l-3 3Z" fill={spot} />
			<path d="M20 21 h17 M20 26 h12" stroke={paper} class="fine" />
			<path d="M10 40 H36 V56 H14 l-4 4Z" fill={paper} />
			<path d="M14 45 h18 M14 50 h14 M14 54 h9" class="fine" />
			<path d="M19 64 H41 V73 H22 l-3 3Z" fill={spot} />
		{:else if type === 'search'}
			<rect x="10" y="15" width="32" height="10" rx="4" fill={paper} />
			<circle cx="15" cy="20" r="2" fill="none" /><path d="M17 22 l2 2 M21 20 h16" class="fine" />
			{#each [33, 48, 63] as y}
				<path d="M11 {y} h28" stroke={spot} stroke-width="2.2" />
				<path d="M11 {y + 5} h27 M11 {y + 9} h19" class="fine" />
			{/each}
		{:else}
			<path
				d="M12 17 l1.7 3.5 4 .6 -3 2.7 .7 4 -3.4 -2 -3.4 2 .7 -4 -3 -2.7 4 -.6Z"
				fill={spot}
				stroke="none"
			/>
			<path d="M21 23 h18 M11 34 h28 M11 41 h21 M11 49 h27 M11 55 h18" class="fine" />
			<path d="M15 66 Q24 57 34 66 M19 70 l-1 3 M31 70 l1 3" class="fine" />
		{/if}
		<path d="M5 14 v64 M8 87 h10" stroke={paper} stroke-width=".7" fill="none" />
	</g>
{/snippet}

{#snippet page(type: 'targeting' | 'prompt' | 'context' | 'reply' | 'label')}
	<path d="M1 5 L54 2 L61 71 L5 75Z" fill={ink} />
	<path d="M0 1 L54 0 L58 69 L3 73Z" fill={paper} />
	<path d="M7 8 L46 6 M7 13 L36 11" stroke={spot} stroke-width="2.1" fill="none" />
	{#if type === 'targeting' || type === 'label'}
		{#each [25, 39, 53] as y, i}
			<path d="M8 {y} h8 v8 h-8Z" fill={i === 1 ? spot : paper} />
			{#if i !== 2}<path
					d="M9 {y + 4} l2 2 5 -5"
					stroke={i === 1 ? paper : ink}
					fill="none"
					stroke-width="1.3"
				/>{/if}
			<path d="M21 {y + 2} L48 {y} M21 {y + 6} L40 {y + 5}" class="fine" />
		{/each}
	{:else}
		{#if type === 'context'}
			<circle cx="17" cy="28" r="8" fill="url(#ink-hatch-wide)" /><path
				d="M8 41 Q17 32 26 41"
				fill={spot}
			/>
			<path d="M30 24 h19 M30 31 h14 M30 38 h17" class="fine" />
		{:else}
			<path d="M9 21 L49 19 M9 28 L47 26 M9 35 L40 33" class="fine" />
		{/if}
		<path d="M9 47 L49 45 M9 54 L47 52 M10 61 L34 59" class="fine" />
		{#if type === 'prompt'}<path d="M10 65 l15 -1" stroke={spot} stroke-width="3.5" />{/if}
	{/if}
	<path d="M5 68 L5 73 L58 69" fill="url(#ink-hatch-wide)" stroke="none" />
{/snippet}

{#snippet laptop(type: 'cluster' | 'search' | 'video')}
	<path d="M3 0 H79 Q83 0 83 5 L83 51 H0 V5 Q0 0 3 0Z" fill={ink} />
	<path d="M5 4 H78 V46 H5Z" fill={paper} />
	{#if type === 'cluster'}
		{#each [0, 1, 2, 3, 4, 5] as n}
			<rect
				x={10 + (n % 3) * 22}
				y={9 + Math.floor(n / 3) * 18}
				width="19"
				height="14"
				fill={n === 1 || n === 4 ? spot : 'url(#ink-hatch-wide)'}
				stroke-width="1"
			/>
			<path
				d="M{15 + (n % 3) * 22} {19 + Math.floor(n / 3) * 18} l10 -7"
				stroke={paper}
				class="fine"
			/>
		{/each}
	{:else if type === 'video'}
		<rect x="8" y="8" width="47" height="33" fill={spot} />
		<path d="M25 17 l14 7 -14 8Z" fill={paper} />
		<path d="M60 13 h14 M60 18 h11 M60 24 h14 M60 30 h9" class="fine" />
	{:else}
		<path d="M10 10 h62 v9 H10Z" fill="none" stroke-width=".9" />
		<path d="M13 25 h35 M13 31 h56 M13 39 h48" class="fine" />
	{/if}
	<path d="M0 51 H83 L99 62 H-14Z" fill={paper} />
	<path d="M7 54 h70 l5 4 H1Z" fill="url(#ink-hatch-fine)" stroke-width=".8" />
	<path d="M-14 62 H99 L94 65 H-9Z" fill={ink} />
{/snippet}

{#snippet cup()}
	<ellipse cx="9" cy="3" rx="8" ry="3" fill={ink} />
	<path d="M1 3 L3 20 Q9 23 15 20 L17 3" fill={paper} />
	<path d="M12 6 l-1 13 M14 7 l-1 12" class="fine" />
	<path d="M6 -2 q-3 -5 1 -9 M11 -2 q-3 -5 1 -10" class="fine" opacity=".65" />
{/snippet}

<svg
	class="editorial"
	viewBox="0 0 180 132"
	role={label ? 'img' : 'presentation'}
	aria-label={label || undefined}
	aria-hidden={!label}
	focusable="false"
>
	<g
		stroke={ink}
		stroke-width="1.55"
		stroke-linejoin="round"
		stroke-linecap="round"
		filter="url(#ink-line-sm)"
	>
		{#if kind === 'same-ad' || kind === 'ad-review' || kind === 'tipline'}
			{@render shadow('M15 114 Q83 101 169 118 L130 128 L13 124Z')}
			<!-- The objects' shadows connect two distinct records on a desk. -->
			<g transform="translate(22 15) scale(1.07)">
				{@render phone(kind === 'tipline' ? 'video' : 'ad', -11)}
			</g>
			<g transform="translate(98 15) scale(1.07)">
				{@render phone(kind === 'same-ad' ? 'ad' : kind === 'tipline' ? 'chat' : 'review', 10)}
			</g>
			<path d="M71 50 Q86 38 99 52 M92 45 l7 7 -9 2" fill="none" stroke={spot} stroke-width="2.4" />
			{#if kind === 'same-ad'}<path
					d="M79 68 h20 M79 75 h20"
					stroke={ink}
					stroke-width="2.5"
				/>{/if}
			<path d="M16 111 l16 5 M149 111 l14 4 M76 120 h17" class="fine" />
		{:else if kind === 'tv'}
			{@render shadow('M14 105 L158 105 L177 124 L52 128Z')}
			<path d="M13 18 Q60 13 151 17 L157 87 L13 88Z" fill={ink} />
			<path d="M18 22 L148 21 L151 81 L19 81Z" fill={paper} />
			<path d="M22 25 H82 V65 H22Z" fill="url(#ink-hatch-wide)" stroke="none" />
			<g transform="translate(51 42) scale(.66)">
				{@render sitter({ hair: 'swept', face: 'square' }, { cut: 'suit', colour: spot })}
			</g>
			<path d="M86 27 H144 V64 H86Z" fill={paper} />
			<path d="M94 56 L99 45 L108 49 L119 34 L137 43" fill="none" stroke={spot} stroke-width="3" />
			<path d="M20 66 H150 V80 H20Z" fill={spot} />
			<path d="M26 73 H57 M62 73 H90 M96 73 H138" stroke={paper} stroke-width="2" />
			<path d="M64 88 H103 L107 101 H56Z" fill={ink} />
			<path d="M5 101 H168 V107 H5Z" fill={paper} />
			<path d="M16 107 V124 H23 V107 M151 107 V124 H158 V107" fill={ink} />
			<path d="M122 111 l12 7 M129 111 l12 7 M136 111 l12 7" class="fine" />
		{:else if kind === 'targeting' || kind === 'prompt-stack' || kind === 'archive' || kind === 'annotation' || kind === 'labels' || kind === 'context' || kind === 'blind' || kind === 'aware'}
			{@render shadow('M17 99 Q83 89 156 109 L144 123 L22 115Z')}
			{#if kind === 'archive'}
				<g transform="translate(36 17) rotate(-17)">{@render page('reply')}</g>
				<g transform="translate(72 12) rotate(8)">{@render page('reply')}</g>
				<g transform="translate(54 33) rotate(-5)">{@render page('reply')}</g>
			{:else if kind === 'blind' || kind === 'aware'}
				<g transform="translate(26 20) rotate(-8)">{@render page('reply')}</g>
				{#if kind === 'aware'}<g transform="translate(91 30) rotate(9)">
						{@render page('context')}
					</g>{/if}
				<g transform="translate(95 65) rotate(-30)">
					<circle r="23" fill={paper} stroke-width="3" />
					<circle r="18" fill="url(#ink-hatch-wide)" stroke-width=".7" />
					<path d="M-12 -11 Q-18 0 -8 11" fill="none" stroke={paper} stroke-width="2.6" />
					<path d="M-4 23 H4 V52 Q0 56 -4 52Z" fill={ink} />
				</g>
			{:else if kind === 'context'}
				<g transform="translate(42 12) rotate(-7) scale(1.25)">{@render page('context')}</g>
				<g transform="translate(113 52) rotate(16)">
					<rect width="29" height="46" rx="2.5" fill={paper} />
					{#each [7, 18, 29] as y}<rect x="5" {y} width="19" height="8" rx="4" fill={spot} /><path
							d="M14 {y} v8"
							stroke={paper}
							class="fine"
						/>{/each}
					<path d="M2 43 h24" class="fine" />
				</g>
			{:else if kind === 'labels'}
				<g transform="translate(19 24) rotate(-10)">{@render page('label')}</g>
				<g transform="translate(103 20) rotate(8)">{@render page('label')}</g>
				<path
					d="M70 57 Q89 43 104 58 M99 51 l5 7 -8 2"
					stroke={spot}
					fill="none"
					stroke-width="2.4"
				/>
			{:else}
				<g transform="translate(57 14) rotate(-4) scale(1.28)">
					{#if kind === 'prompt-stack'}<g transform="translate(8 -4) rotate(7)">
							{@render page('prompt')}
						</g>{/if}
					{@render page(
						kind === 'targeting' ? 'targeting' : kind === 'annotation' ? 'label' : 'prompt'
					)}
				</g>
				<g transform="translate(141 30) rotate(29)">
					<path d="M-3 0 H3 L3 57 L0 68 L-3 57Z" fill={spot} />
					<path d="M-3 57 H3 L0 68Z" fill={paper} />
					<path d="M-3 4 H3 M0 63 v5" class="fine" />
				</g>
				<path
					d="M34 27 l-7 6 -5 22 M32 36 l-5 17"
					fill="none"
					stroke={ink}
					stroke-width=".85"
					opacity=".55"
				/>
			{/if}
		{:else if kind === 'delivery'}
			{@render shadow('M12 101 L153 101 L173 122 L32 123Z')}
			<!-- A desktop display with branching paths, not an assertion about internal algorithms. -->
			<path d="M24 12 H155 V91 H24Z" fill={ink} />
			<path d="M29 17 H150 V84 H29Z" fill={paper} />
			<rect x="38" y="40" width="24" height="22" fill={spot} />
			<path d="M43 46 h14 M43 52 h11" stroke={paper} class="fine" />
			<path
				d="M63 51 H84 M84 51 V29 H114 M84 51 H114 M84 51 V72 H114"
				fill="none"
				stroke-width="2.1"
			/>
			{#each [22, 44, 66] as y, i}
				<rect x="114" {y} width="24" height="13" fill={i === 2 ? paper : spot} />
				<path d="M119 {y + 5} h14" stroke={i === 2 ? ink : paper} class="fine" />
			{/each}
			<path d="M78 91 H104 L110 104 H67Z" fill={ink} />
			<path d="M47 106 H132 L144 116 H38Z" fill="url(#ink-hatch-wide)" />
		{:else if kind === 'audience'}
			<!-- the same ad, three phones; two of the three are men, near the share in the caption -->
			{@const crowd: [Person, Wear, number, number][] = [
				[{ hair: 'crop', gaze: 'down' }, { cut: 'hoodie', colour: spot }, 32, 6],
				[
					{ hair: 'bob', face: 'soft', nose: 'sharp', gaze: 'down' },
					{ cut: 'tee', print: 'stripe' },
					88,
					5
				],
				[
					{ hair: 'receding', face: 'square', nose: 'round', gaze: 'down', beard: 'full' },
					{ cut: 'tee', colour: ink },
					144,
					4
				]
			]}
			{#each crowd as [person, wear, x, tilt] (x)}
				<g transform="translate({x - 18} 3) scale(.86) rotate({tilt - 6} 24 16)">
					{@render card('ad')}
				</g>
				<circle cx={x + 1} cy="39" r="2" fill={paper} stroke-width="1.1" />
				<g transform="translate({x} 65) scale(.84)">
					{@render sitter(person, wear, tilt)}
					{@render arms(wear, 'phone')}
				</g>
			{/each}
			<path d="M4 124 H176 V130 H4Z" fill={ink} />
		{:else if kind === 'workshop'}
			<!-- a board of notes, and three people working through a prompt at one table -->
			<path d="M12 8 H168 V66 H12Z" fill={paper} stroke-width="1.3" />
			{#each [[56, 15, 1], [68, 14, 0], [57, 28, 0], [112, 14, 0], [124, 16, 1], [113, 29, 1], [18, 13, 0], [153, 13, 1]] as [x, y, on] (`${x} ${y}`)}
				<path d="M{x} {y} h9.6 l.6 9.4 h-9.8Z" fill={on ? spot : paper} stroke-width="1" />
				<path
					d="M{x + 2} {y + 3.4} h5.6 M{x + 2} {y + 6} h4"
					stroke={on ? paper : ink}
					stroke-width=".8"
				/>
			{/each}
			{@const team: [Person, Wear, 'write' | 'read' | 'fold', number, number, boolean][] = [
				[
					{ hair: 'bun', face: 'soft', glasses: 'round', earring: true },
					{ cut: 'saree', colour: spot },
					'fold',
					35,
					2,
					false
				],
				[
					{ hair: 'curly', gaze: 'down', nose: 'round' },
					{ cut: 'shirt', print: 'check' },
					'write',
					91,
					7,
					false
				],
				[
					{ hair: 'swept', beard: 'full', glasses: 'square' },
					{ cut: 'kurta', colour: ink },
					'read',
					146,
					0,
					true
				]
			]}
			{#each team as [person, wear, , x, tilt, flip] (x)}
				<g transform="translate({x} 41) scale({flip ? -0.84 : 0.84} .84)">
					{@render sitter(person, wear, tilt)}
				</g>
			{/each}
			<path d="M14 90 H166 L177 112 H3Z" fill={paper} />
			<path d="M78 98 L103 96.4 L106 109 L80 110.6Z" fill={paper} stroke-width="1.2" />
			<path d="M82 107 h14" class="fine" />
			{#each team as [, wear, pose, x, , flip] (x)}
				<g transform="translate({x} 41) scale({flip ? -0.84 : 0.84} .84)">
					{@render arms(wear, pose)}
				</g>
			{/each}
			<path
				d="M40 105 l11 -1.4 1.4 6 -11.4 1Z M56 103 l10 1.6 -1.6 6 -10 -1.8Z"
				fill={spot}
				stroke-width="1"
			/>
			<path d="M3 112 H177 V118 H3Z M12 118 H18 V130 H12Z M162 118 H168 V130 H162Z" fill={ink} />
		{:else if kind === 'research-desk'}
			<!-- one person between a chatbot and a search engine -->
			{@const wear: Wear = { cut: 'kurta', colour: spot }}
			<g transform="translate(3 14) rotate(-5 24 16)">{@render card('chat')}</g>
			<g transform="translate(130 13) rotate(5 24 16)">{@render card('search')}</g>
			<circle cx="55" cy="49" r="2.4" fill={paper} stroke-width="1.2" />
			<circle cx="124" cy="48" r="2.4" fill={paper} stroke-width="1.2" />
			<g transform="translate(89 41) scale(1.14)">
				{@render sitter({ hair: 'bob', face: 'soft', nose: 'round', gaze: 'down' }, wear, 5)}
			</g>
			<path d="M20 98 H160 L174 114 H6Z" fill={paper} />
			<g transform="translate(60 76)">{@render lid()}</g>
			<g transform="translate(140 88) scale(.8)">{@render cup()}</g>
			<path d="M6 114 H174 V120 H6Z M14 120 H20 V131 H14Z M160 120 H166 V131 H160Z" fill={ink} />
		{:else if kind === 'reviewer'}
			<!-- a fact-checker playing a clip again, headphones on, taking notes -->
			{@const wear: Wear = { cut: 'shirt', print: 'check' }}
			<g transform="translate(122 10) rotate(5 24 16)">{@render card('video')}</g>
			<circle cx="117" cy="42" r="2.4" fill={paper} stroke-width="1.2" />
			<g transform="translate(84 41)">
				{@render sitter({ hair: 'crop', nose: 'round', glasses: 'round' }, wear, 0)}
				<path d="M-16.4 -8 C-19 -35 19 -36.4 16.6 -10" fill="none" stroke-width="5.8" />
				<path
					d="M-16.4 -8 C-19 -35 19 -36.4 16.6 -10"
					fill="none"
					stroke={spot}
					stroke-width="2.6"
				/>
				<rect x="13" y="-10" width="5.4" height="14" rx="2.4" fill={spot} stroke-width="1.6" />
				<rect x="-21.4" y="-10" width="9.8" height="19" rx="4.4" fill={spot} stroke-width="1.8" />
				<path d="M-14.4 -6.6 V5.6" class="fine" />
			</g>
			<path d="M20 100 H160 L174 116 H6Z" fill={paper} />
			<path d="M72 106 L117 103.4 L120 113.4 L75 115.2Z" fill={paper} stroke-width="1.2" />
			<path d="M109 108 h7 M109 111 h8" class="fine" />
			<g transform="translate(84 41)">
				{@render arms(wear, 'listen')}
			</g>
			<g transform="translate(14 80) scale(.8)">{@render lid()}</g>
			<g transform="translate(142 90) scale(.8)">{@render cup()}</g>
			<path d="M6 116 H174 V121 H6Z M14 121 H20 V131 H14Z M160 121 H166 V131 H160Z" fill={ink} />
		{:else if kind === 'cluster'}
			{@render shadow('M12 100 L156 96 L173 119 L20 126Z')}
			<g transform="translate(35 22) scale(1.42)">{@render laptop('cluster')}</g>
			<g transform="translate(6 64) rotate(-12) scale(.48)">{@render page('reply')}</g>
			<g transform="translate(143 77) scale(.76)">{@render cup()}</g>
		{:else if kind === 'chat'}
			{@render shadow('M37 110 L138 107 L166 118 L61 126Z')}
			<g transform="translate(58 7) scale(1.22)">{@render phone('chat', -9)}</g>
			<path d="M120 24 Q142 9 162 24 L161 43 L145 43 L135 52 V43 L120 42Z" fill={paper} />
			<path d="M127 28 h27 M127 34 h18" class="fine" />
		{/if}
	</g>
</svg>

<style>
	.editorial {
		display: block;
		width: 100%;
		height: auto;
		overflow: visible;
	}
	.fine {
		fill: none;
		stroke-width: 0.95;
	}
</style>
