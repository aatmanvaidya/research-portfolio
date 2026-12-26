<!--
  The site's people: a face builder in pen and ink, after the drawings in Votes in a Name (see
  AGENTS.md for what was learned from them). Heads, hair, clothes and hands are module snippets, so
  the home drawing, the project-page scenes and the Uli portraits all draw the same kind of person:

    <g transform="translate(x y) scale(s)">
      {@render backHair(p)}  {@render bust(wear)}  {@render plait(p)}  {@render head(p)}
    </g>

  Units: the eyes sit on y = 0, the crown at -22, the chin at 18, the waist at 62. Everyone faces
  right; mirror the group (scale(-s s)) to turn them left. Lines that carry expression (eyes, nose,
  folds) go through pen(), which gives them pressure; contours are plain strokes.
-->
<script lang="ts" module>
	import { pen } from '#lib/pen.ts';

	export type Hair =
		| 'crop'
		| 'swept'
		| 'curly'
		| 'receding'
		| 'long'
		| 'wavy'
		| 'bob'
		| 'fringe'
		| 'bun'
		| 'braid'
		| 'scarf';

	export type Person = {
		hair: Hair;
		/** the outline of the face: a long oval, a square jaw, or full cheeks */
		face?: 'long' | 'square' | 'soft';
		/** where they are looking: past us, or down at something in their hands */
		gaze?: 'away' | 'down';
		nose?: 'hook' | 'round' | 'sharp';
		glasses?: 'round' | 'square' | 'half';
		beard?: 'moustache' | 'brush' | 'full';
		/** white hair, drawn in line */
		grey?: boolean;
		bindi?: boolean;
		earring?: boolean;
		/** colour of a scarf or a hair tie */
		cloth?: string;
	};

	/** What a bust wears. `colour` fills the main cloth, or the drape of a saree or dupatta. */
	export type Wear = {
		cut: 'kurta' | 'dupatta' | 'saree' | 'shirt' | 'tee' | 'shawl' | 'hoodie' | 'suit';
		colour?: string;
		print?: 'check' | 'stripe' | 'dots';
	};
	/** What the arms are doing at a table; 'listen' has one hand up at the ear, for headphones. */
	export type Pose = 'phone' | 'write' | 'read' | 'fold' | 'listen';

	const INK = 'var(--ink-line)';
	const PAPER = 'var(--ink-paper)';

	const FACES = {
		long: 'M-12.4 -3 C-13.4 -14 -10 -22 0.5 -22 C10 -22 13 -15 13 -6 L13.5 6 C13.7 13 10 18.4 4 18.4 C0.5 18.4 -3.4 16.8 -5.8 14.2',
		square:
			'M-12.4 -3 C-13.4 -14 -10.6 -21.6 0.5 -21.6 C10.4 -21.6 13 -16 13 -7 L13.4 9.6 C13.4 15.4 11 17.6 5 18 C0.8 18.2 -3.2 17 -5.8 14.6',
		soft: 'M-12.6 -3 C-13.6 -14 -9.8 -21.4 0.4 -21.4 C9.8 -21.4 12.6 -15 12.6 -7 C12.8 -2 14.4 1.6 14 7 C13.4 13.6 9.6 17 4 17 C0.2 17 -4 15.6 -6.4 13'
	};

	const NOSES = {
		hook: 'M10.6 -0.8 C9.4 -4 5.4 -3.8 4.7 -0.2 C4.2 3 6.6 5.4 6.3 8 C6 10.4 3.2 10.8 1.8 9.2',
		round: 'M10.6 -0.8 C9.4 -4 5.4 -3.8 4.8 -0.2 C4.5 2.6 7.6 5 7.4 7.4 C7.2 9.8 4 10 2.4 9.2',
		sharp: 'M10.6 -0.8 C9.4 -4 5.6 -3.8 5 -0.4 L6.9 7.6 C6.9 9.4 4 9.4 2.2 9'
	};

	/** The colour of the main cloth, which the sleeves share: on a saree or dupatta it is plain. */
	function mainCloth(w: Wear): string {
		if (w.cut === 'suit') return INK;
		return w.cut === 'saree' || w.cut === 'dupatta' ? PAPER : (w.colour ?? PAPER);
	}

	/** Lumps along a line of points, for curls: each a small arc bulging outwards. */
	function lumps(points: [number, number][]): string {
		return points
			.map(([x, y], i) => {
				if (i === 0) return `M${x} ${y}`;
				const [px, py] = points[i - 1];
				const rad = (Math.hypot(x - px, y - py) * 0.56).toFixed(2);
				return `A${rad} ${rad} 0 0 1 ${x} ${y}`;
			})
			.join('');
	}
	const CURLS = lumps([
		[-12.6, 0.4],
		[-16, -3.4],
		[-17.4, -8.4],
		[-16.4, -13.6],
		[-13.6, -18],
		[-9.4, -21.8],
		[-4, -24.6],
		[1.8, -25.6],
		[7.4, -24.4],
		[12.2, -21.4],
		[15.2, -17],
		[15.8, -12],
		[13.2, -9],
		[9.6, -12],
		[5.8, -11.2],
		[2.2, -13],
		[-1.8, -11.6],
		[-5.4, -11],
		[-7, -7.4],
		[-7.6, -3.4],
		[-9.4, 0],
		[-12.6, 0.4]
	]);

	/** The strands of a plait, from the nape down: x, y and half-width. */
	const PLAIT: [number, number, number][] = [
		[-14.4, 10, 4.2],
		[-15.4, 15.2, 4.6],
		[-16, 20.4, 4.6],
		[-16.2, 25.6, 4.4],
		[-16, 30.6, 4],
		[-15.6, 35.4, 3.6],
		[-15.4, 39.8, 3.2]
	];

	const TORSO =
		'M-9 14.6 C-16 16.6 -20.4 19 -22 27 C-23.4 36 -24 48 -24.4 62 H24.4 C24.4 48 23.6 36 22 27 C20.6 19 16 16.6 10 13.6 Z';
	const PALLU = 'M9 14 C15 15 19 17.4 21.4 23 C19 37 4 50 -23.6 58 L-23 44 C-4 38 8 28 9 14 Z';
	const DRAPE =
		'M-10 14.4 C-14 15.6 -17 17 -18.8 19.4 C-14 36 -6 44 2 44 C11 43.6 17 34 19 18.6 C17 16.4 14 15 10.6 14 C10.4 24 7 32.6 2 32.6 C-4 32.6 -9 25 -10 14.4 Z';
	/** Rows of a print, or the stripes of a T-shirt, clipped to the shoulders by hand. */
	const DOTS = [
		[-16, 26],
		[-9, 33],
		[9, 29],
		[16, 25],
		[-16, 40],
		[0, 41],
		[14, 38],
		[-8, 48],
		[8, 49],
		[18, 49]
	];
	const STRIPES = [23, 28, 33, 38, 43, 48, 53];

	const SHORT_SLEEVES = ['tee', 'shirt', 'saree'];
	/** A forearm on the table, elbow out, ending at the wrist: how far in it reaches, near and far. */
	const nearArm = (x: number, y = 0) =>
		`M-24 44 C-24.8 51 -26.4 58 -25.8 64 C-25 70.6 -20 72.6 -14 71.6 L${x} ${68.8 - y} L${x - 2} ${59.4 - y} L-13.4 61.4 C-14.8 56 -15.2 50 -15 46`;
	const farArm = (x: number) =>
		`M23.8 44 C24.8 51 26.2 58 25.4 64 C24.4 70.2 20 71.8 14 70.8 L${x} 68.8 L${x + 2} 59.4 L13.6 61.2 C15 56 15.4 50 15.2 46`;

	export { arms, backHair, bust, fingers, head, plait };
</script>

{#snippet flecks(d: string)}
	<path {d} fill="none" stroke={PAPER} stroke-width="0.7" stroke-linecap="round" opacity="0.9" />
{/snippet}

<!-- Hair that falls behind the neck and shoulders: draw it before the body. -->
{#snippet backHair(p: Person)}
	{@const fill = p.grey ? PAPER : INK}
	<g {fill} stroke={INK} stroke-width="1.5" stroke-linejoin="round">
		{#if p.hair === 'braid'}
			<path
				d="M-13 -8 C-16.6 0 -16.4 9 -15.4 17 L-4 18 L-6 -6 Z M12.6 -10 C15.4 -4 15.6 4 14.6 11 L11 14 L10 -8 Z"
			/>
		{:else if p.hair === 'long'}
			<path
				d="M-13 -8 C-17 0 -15.6 14 -18 25 C-18.4 29 -16 31 -10 30 L12 30 C18 31 20 28 19 24 C16.6 14 17.6 4 14.6 -8 Z"
			/>
		{:else if p.hair === 'wavy'}
			<path
				d="M-13 -10 C-18 -6 -14.6 -1 -17.4 4 C-20 9 -15.4 12 -17.6 17 C-19 22 -14 25 -9 23.6 L12 23.6 C18 25 20.6 20.6 18.4 16.4 C16 12 20 8.6 17.6 4 C15.4 0 18 -6 13.6 -11 Z"
			/>
		{:else if p.hair === 'bob' || p.hair === 'fringe'}
			<path
				d="M-13 -10 C-17.4 -4 -16 6 -17.6 13 C-18.4 17.6 -15 19.6 -9 18.4 L12 18 C17.4 19.4 19.8 17 18.6 12.6 C16.8 6 17.8 -2 13.8 -11 Z"
			/>
		{:else if p.hair === 'bun'}
			<path d="M-13 -8 C-16 -2 -15.4 8 -11 14.6 L-4 14 L-6 -4 Z" />
			<path
				d="M-13.6 3 C-15 -1.8 -22.6 -2.6 -24.8 2.4 C-27 7.6 -24.4 13.6 -19.4 14.4 C-14.4 15 -11 11 -13.6 3 Z"
			/>
			{#if p.grey}
				<path
					d="M-22 4.4 C-19.6 1.6 -16 3 -16 6.4 C-16 9.8 -20 10.6 -21 8"
					fill="none"
					stroke-width="1"
				/>
			{:else}
				{@render flecks('M-22.6 5.6 q0.6 -3 3.4 -3.6 M-20.6 11.6 q2 0.8 3.6 -0.6')}
			{/if}
		{/if}
	</g>
{/snippet}

<!-- A plait brought forward over the shoulder: draw it after the body, before the head. -->
{#snippet plait(p: Person)}
	<g fill={INK} stroke={INK} stroke-width="1" stroke-linejoin="round">
		{#each PLAIT as [x, y, w], i (i)}
			<path
				d="M{x} {y + 5.4} C{x - w * 1.5} {y + 3.6} {x - w * 1.3} {y - 2.4} {x} {y - 1.4} C{x +
					w * 1.3} {y - 2.4} {x + w * 1.5} {y + 3.6} {x} {y + 5.4} Z"
			/>
		{/each}
		<path d="M-16.6 45.6 C-19.8 50 -19 54.6 -17.6 58 C-15.6 56 -13.4 52 -13.8 45.8 Z" />
	</g>
	<path
		d={PLAIT.map(([x, y, w]) =>
			pen(`M${x - w} ${y - 0.4} Q${x - 0.6} ${y + 1} ${x} ${y + 4}`, 0.9)
		).join('')}
		fill={PAPER}
	/>
	<path d="M-18 44.4 H-12.4" stroke={p.cloth ?? PAPER} stroke-width="3.4" stroke-linecap="round" />
{/snippet}

{#snippet frontHair(p: Person)}
	{@const fill = p.grey ? PAPER : INK}
	<g {fill} stroke={INK} stroke-width="1.3" stroke-linejoin="round">
		{#if p.hair === 'crop'}
			<path
				d="M-12.8 -1.6 C-15 -7 -16 -15.4 -12 -20.4 C-7.6 -25.8 4 -26.8 10 -24.2 C14 -22.4 15.4 -18.6 14 -13 C12.8 -14.6 11.6 -15.4 9.8 -15.6 C5 -14.6 -0.4 -15 -5 -17 C-6.4 -12.4 -7 -7.8 -7.4 -3.4 C-8.2 -0.6 -11.4 0.6 -12.8 -1.6 Z"
			/>
		{:else if p.hair === 'swept'}
			<path
				d="M-12.8 -1.6 C-15.4 -8 -16.4 -16.6 -11.6 -21.4 C-10 -23 -8.4 -23.6 -7 -23.8 C-3 -28.4 7.6 -28.6 12.4 -23.6 C15.6 -20 15.4 -12.6 13.8 -7 C13 -10 12.6 -12.6 11.2 -14.4 C5.6 -13.6 -0.6 -15.4 -3.8 -19 C-4.4 -13 -6.4 -7.6 -7.8 -2.8 C-8.8 -0.4 -11.6 0.4 -12.8 -1.6 Z"
			/>
		{:else if p.hair === 'curly'}
			<path d={CURLS} />
		{:else if p.hair === 'receding'}
			<path
				d="M-12.8 -1.8 C-14.8 -7 -14.6 -13.6 -11 -17.8 C-9.6 -19.4 -7.6 -20.6 -5 -21.2 C-7.4 -16.6 -8.4 -10 -8 -4.4 C-8.6 -1.2 -11.4 0 -12.8 -1.8 Z"
			/>
			<path d="M9.4 -18.6 C12.4 -15.6 14 -11.4 13.6 -5.4 L12.9 -6 C12.8 -11 11.8 -15 9.4 -18.6 Z" />
		{:else if p.hair === 'scarf'}
			<path
				d="M-14.6 -3 C-16.4 -15 -11 -25.4 1 -25.4 C13.4 -25.4 17.4 -14 15.8 -3 C15.4 5 17.4 12 17 20 C10 27.6 -9 28.6 -16.4 21 C-17.6 13 -14.4 6 -14.6 -3 Z M-9.4 -3 C-9 6 -4 17 3.6 17.4 C9.8 17.4 12.6 12.6 12.6 6 L12.2 -5 C11.8 -13 8 -18 1.4 -18 C-5.4 -18 -9.6 -12.6 -9.4 -3 Z"
				fill={p.cloth ?? PAPER}
				fill-rule="evenodd"
				stroke-width="1.7"
			/>
			<path
				d={pen('M-11.8 -7 C-11.4 -15 -7 -21.4 0.6 -21.8', 1.1) +
					pen('M-12 2 C-11 11 -6 19.6 2 21.4', 1.1) +
					pen('M-13.4 12 C-10 19 -4 24 4 24.4', 1.1) +
					pen('M13.6 13 C12.4 18 8 21.6 4 21.8', 1.1)}
				stroke="none"
				fill={INK}
			/>
		{:else if p.hair === 'fringe'}
			<path
				d="M-9 1 C-11 2 -13.4 1 -13.8 -2 C-15.6 -13 -11.6 -24.6 0.6 -24.8 C12.4 -24.8 16 -15 14.4 -3 L12.8 -3 C12.8 -5.4 12.4 -7.4 11.8 -9 C5 -7.4 -2 -7.6 -7.8 -9.4 C-8.4 -6 -8.6 -2 -9 1 Z"
			/>
		{:else}
			<!-- a centre parting -->
			<path
				d="M4.4 -19.4 C-1.6 -15.8 -6.6 -10 -8.4 -2.8 C-9.4 -0.6 -12.4 -0.8 -13.4 -3 C-15.8 -13 -12 -22.4 -4.4 -24.4 C-1 -25.2 3 -25 5 -23.8 Z"
			/>
			<path
				d="M3.4 -19.6 C7.6 -17.4 11 -12.8 12.7 -6.6 L14.6 -4 C15.8 -12 13.8 -19.6 9 -23 C6.8 -24.6 4 -24.8 2.2 -24 Z"
			/>
		{/if}
	</g>
	{#if p.grey}
		{#if p.hair === 'receding'}
			<path
				d={pen('M-11.4 -4 C-12.4 -9 -11.6 -14 -8.4 -17.8', 1) +
					pen('M-9.6 -3.6 C-10.4 -8 -10 -12.6 -8 -16', 0.9) +
					pen('M-1.6 -11.4 C1.4 -12.8 5.6 -12.8 8.6 -11.6', 0.9) +
					pen('M0.6 -8.6 C2.8 -9.4 5.4 -9.4 7.4 -8.6', 0.9)}
				fill={INK}
			/>
		{:else}
			<path
				d={pen('M-11.6 -5 C-12.6 -13 -8 -20.4 0.6 -21.8', 1.1) +
					pen('M-9.6 -5.6 C-9.4 -12 -5.4 -18 1.6 -20.6', 1) +
					pen('M12.6 -9.6 C12 -15 9.6 -19.6 5.8 -21.6', 1)}
				fill={INK}
			/>
		{/if}
	{:else if p.hair !== 'scarf' && p.hair !== 'receding'}
		{@render flecks('M-11.4 -14 q1 -3 3 -4.8 M-9.8 -9.6 l0.3 -1.6 M7.4 -21.6 l1.8 1.2')}
	{/if}
{/snippet}

<!-- The head, turned three-quarters to the right; mirror the group to turn it left. Units: the eyes
     sit on y = 0, the crown at -22, the chin at 18. -->
{#snippet head(p: Person)}
	{@const face = FACES[p.face ?? 'long']}
	{@const nose = NOSES[p.nose ?? 'hook']}
	<path d="{face} L-12 4 Z" fill={PAPER} />
	{#if p.hair !== 'scarf'}
		<path
			d="M-11.8 -3.4 C-14 -7 -18.6 -5.6 -18.2 0 C-17.8 5.2 -14.4 7.6 -11.4 4.4"
			fill={PAPER}
			stroke={INK}
			stroke-width="1.7"
			stroke-linecap="round"
		/>
		<path d={pen('M-15.8 -1.8 C-14.6 -0.8 -14.8 1 -13.9 2.2', 1.3, [0.4, 0.9, 1.7])} fill={INK} />
	{/if}
	<path
		d={face}
		fill="none"
		stroke={INK}
		stroke-width="1.9"
		stroke-linecap="round"
		stroke-linejoin="round"
	/>
	<path d={pen('M-11.4 4.4 C-10.4 8.4 -9 11 -7.4 12.8', 1.8, [1, 0.8, 0.3])} fill={INK} />
	<g fill={INK}>
		{#if p.gaze === 'down'}
			<path d={pen('M-6.2 -3.6 C-4.6 -5.6 -1.4 -5.6 0.4 -3.8', 1.3, [0.4, 1, 0.5])} />
			<path d={pen('M-5.8 0.2 C-4.2 2.4 -1 2.6 0.8 0.8', 1.5, [0.5, 1.1, 0.9])} />
			<path d="M-3.4 1.6 a1.5 1.6 0 0 0 3 0.2 Z" />
			<path d={pen(nose, 1.35, [0.5, 1, 1, 1, 1.1, 1, 0.5])} />
			<path d={pen('M6.8 0.6 C8 2.4 10.4 2.4 11.8 0.6', 1.4, [0.5, 1.1, 0.8])} />
			<path d="M8.2 1.8 a1.4 1.5 0 0 0 2.8 0 Z" />
		{:else}
			<path d={pen('M-6.4 0 C-4.8 -3.6 -1 -4 0.4 -0.8', 1.35, [0.4, 1, 1.1])} />
			<ellipse cx="0.3" cy="0.3" rx="1.35" ry="1.7" transform="rotate(-12 0.3 0.3)" />
			<path d={pen(nose, 1.35, [1, 1, 1, 1, 1.1, 1, 0.5])} />
			<ellipse cx="10.5" cy="0.3" rx="1.25" ry="1.7" transform="rotate(-12 10.5 0.3)" />
		{/if}
		{#if p.beard === 'brush'}
			<path
				d="M-1.8 14 C-1.2 11.2 1.4 9.4 4.2 9.2 C7.2 9 9.8 10.8 10.8 13.4 C11.1 14.4 10.4 14.8 9.4 14.6 C6.2 14 3 14.2 -0.2 15 C-1.4 15.3 -2 14.9 -1.8 14 Z"
			/>
		{:else if p.beard === 'moustache'}
			<path
				d={pen(
					'M-1.6 13 C1 13.2 2.6 11.4 4.8 11.8 C7 11.2 9 13 11.8 12.4',
					2,
					[0.5, 1.2, 0.8, 1.2, 0.5]
				)}
			/>
		{/if}
	</g>
	{#if p.beard === 'full'}
		<path
			d="M-12 -2 C-12.6 6 -10.4 13.4 -5.4 17.6 C-1.4 21 7 21.4 11 17.6 C13.8 14.6 14.2 10 13.9 5 C13 8 12.4 9.6 11 11 C9.4 9.4 7.4 8.8 5.2 9.4 C2.4 8.8 -0.4 10 -2 12.6 C-6 9.6 -8.4 4 -9 -2 Z M0.8 13.4 C3 12.2 7 12 9.4 13 C8.4 15.4 2.6 15.8 0.8 13.4 Z"
			fill={INK}
			fill-rule="evenodd"
		/>
	{/if}
	{#if p.bindi}<circle cx="4.6" cy="-6.6" r="1.3" fill={p.cloth ?? INK} />{/if}
	{#if p.earring}<circle
			cx="-14.4"
			cy="7.4"
			r="1.5"
			fill={PAPER}
			stroke={INK}
			stroke-width="1"
		/>{/if}
	{@render frontHair(p)}
	{#if p.glasses}
		<g fill="none" stroke={INK} stroke-linecap="round" stroke-linejoin="round">
			{#if p.glasses === 'round'}
				<circle cx="-2.6" cy="0.4" r="4.6" stroke-width="1.3" />
				<circle cx="8.6" cy="0.4" r="4.4" stroke-width="1.3" />
				<path d="M-12 -2 L-7.2 -0.8 M2 -0.6 Q3.2 -1.6 4.2 -0.6" stroke-width="1.3" />
			{:else if p.glasses === 'square'}
				<path d="M-7.2 -2.6 H1.8 M4.8 -2.6 H12.6" stroke-width="1.8" />
				<path
					d="M-7.2 -2.6 C-7.8 5.6 2.4 5.8 1.8 -2.6 M4.8 -2.6 C4.4 5.2 13 5.2 12.6 -2.6 M1.8 -1.4 Q3.3 -2.6 4.8 -1.4 M-7.2 -1.6 L-12 -1.2"
					stroke-width="1.2"
				/>
			{:else}
				<path
					d="M-6.6 3 H1.6 C1.8 8 -6.2 8 -6.6 3 Z M5.4 3 H12.6 C12.8 7.6 5.8 7.6 5.4 3 Z M1.6 3.6 Q3.4 2.4 5.4 3.6 M-6.6 3 L-12 -1.4"
					stroke-width="1.3"
				/>
			{/if}
		</g>
	{/if}
{/snippet}

<!-- Shoulders to waist, in the head's units, so one transform places both. Order: backHair, bust,
     plait, head. `arm` leaves out the line of the near arm when the caller draws the arms. -->
{#snippet bust(w: Wear, arm: boolean = true)}
	{@const dark = w.colour === INK || w.cut === 'suit'}
	{@const main = mainCloth(w)}
	{@const line = dark ? PAPER : INK}
	<g stroke={INK} stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
		{#if w.cut === 'hoodie'}
			<path
				d="M-15 18 C-20 12 -17 5 -9 6 L10 6 C18 6 20 12 16 18 C8 24 -6 24 -15 18 Z"
				fill={main}
			/>
		{/if}
		<path d={TORSO} fill={main} />
		{#if w.print === 'check'}
			<path d={TORSO} fill="url(#ink-check)" stroke="none" />
		{:else if w.print === 'stripe'}
			<path
				d={STRIPES.map((y) => {
					const x = Math.min(21.6, 14.6 + (y - 18) * 0.9);
					return pen(`M${-x} ${y + 0.6} Q0 ${y + 2.4} ${x} ${y}`, 1.7, [0.8, 1, 0.8]);
				}).join('')}
				fill={line}
				stroke="none"
			/>
		{:else if w.print === 'dots'}
			{#each DOTS as [x, y] (`${x} ${y}`)}
				<path d="M{x} {y} l1.4 1.2" stroke={line} stroke-width="1.5" />
			{/each}
		{/if}

		<!-- the neck, then what closes round it -->
		{#if w.cut === 'shirt'}
			<path d="M-9 10 L-5 24 L3 35 L8.6 24 L10 10 Z" fill={PAPER} stroke-width="1.5" />
			<path d="M-9 13 L-12.4 27 L-6.6 32 L-3 28 L3 36 Z" fill={PAPER} stroke-width="1.5" />
			<path d="M9.4 12 L3 36 L7.8 29 L13 32 L13 16 Z" fill={PAPER} stroke-width="1.5" />
			<path d={pen('M3 36 C4 44 3.6 54 4 62', 1.4, [1, 1])} fill={line} stroke="none" />
		{:else if w.cut === 'suit'}
			<path d="M-9 10 L-8 18 L4 47 L12 18 L10 10 Z" fill={PAPER} stroke="none" />
			<path
				d="M-9 13 L-10.6 23 L-3 29 L3 24 L8 28.4 L13 22 L10 12"
				fill={PAPER}
				stroke-width="1.4"
			/>
			<path d="M1.4 24.6 H5 L7.4 40 L4 46 L0.4 40 Z" fill={w.colour ?? INK} stroke-width="1.2" />
			<path
				d={pen('M-11 22 C-9 32 -3 42 4 50', 1.3, [0.6, 1, 1]) +
					pen('M13.6 21 C13 32 9 42 4 50', 1.3, [0.6, 1, 1])}
				fill={PAPER}
				stroke="none"
			/>
		{:else if w.cut === 'shawl'}
			<path d="M-9 10 L-6 22 L2 32 L8 22 L10 10 Z" fill={PAPER} stroke-width="1.5" />
			<path
				d="M-11 14 C-9 26 -2 38 7 48 M12 14 C10 26 4 34 -6 42 M-14 16 C-14 28 -8 42 2 54"
				fill="none"
				stroke={line}
				stroke-width="1.4"
			/>
			<path
				d="M-20 26 l5 4 M-21 33 l5 4 M-22 40 l5 4 M17 24 l-4 5 M19 31 l-4 5 M20 38 l-4 5 M21 45 l-4 5"
				stroke={line}
				stroke-width="1.2"
			/>
		{:else if w.cut === 'saree'}
			<path d="M-9.6 10 C-9 25 -3 31 3 31 C7 30 9.6 22 10 10 Z" fill={PAPER} stroke-width="1.5" />
			<path d="M-12 15.6 C-11 29 -4 35.4 2 35.2" fill="none" stroke-width="1.1" />
			<path d={PALLU} fill={w.colour ?? PAPER} />
			<path
				d={pen('M12 15 C12 29 0 41 -23 48.6', 1.1, [0.4, 1, 0.6]) +
					pen('M15.4 16.6 C15 32 2 45 -23 52.4', 1.1, [0.4, 1, 0.6]) +
					pen('M18.6 19.4 C16 34 4 47.4 -20 55', 1.1, [0.4, 1, 0.6])}
				fill={w.colour === INK ? PAPER : INK}
				stroke="none"
			/>
		{:else}
			<path d="M-9 10 C-8 23 -2 28 3 28 C7.4 27.4 10 21 10 9 Z" fill={PAPER} stroke-width="1.5" />
			{#if w.cut === 'kurta'}
				<path
					d="M-11.8 15.4 C-10 27.6 -3 32 3 32 C9 31.4 12.6 25 13 14.6"
					fill="none"
					stroke={line}
					stroke-width="1.1"
				/>
				<path d="M1 32 V45 H5.4 V32" fill="none" stroke={line} stroke-width="1.1" />
				<path d="M3.2 35.6 v0.4 M3.2 40.4 v0.4" stroke={line} stroke-width="1.7" />
			{:else if w.cut === 'hoodie'}
				<path d="M-2 28 L-3 40 M8 26 L9 38" fill="none" stroke={line} stroke-width="1.4" />
				<path
					d="M-13 17 C-10 27 -4 31.6 3 31.6 C9.6 31 13.4 25 14.4 16"
					fill="none"
					stroke={line}
					stroke-width="1.2"
				/>
			{:else if w.cut === 'dupatta'}
				<path d={DRAPE} fill={w.colour ?? PAPER} />
				<path
					d={pen('M-13 16.4 C-10.6 32 -3 38.4 3 38 C9.6 37.4 14 29 15 17', 1.2, [0.4, 1, 0.4]) +
						pen('M-15.6 18 C-13 33 -6 40.6 1 41', 1.1, [0.4, 1, 0.3])}
					fill={w.colour === INK ? PAPER : INK}
					stroke="none"
				/>
			{/if}
		{/if}
		{#if arm}
			<path
				d={pen('M-14.6 32 C-15 42 -15 52 -15.4 62', 1.6, [0.3, 1, 1])}
				fill={line}
				stroke="none"
			/>
		{/if}
	</g>
{/snippet}

<!-- Four fingers folded round something held up, coming in from the left; mirror for the right. -->
{#snippet fingers(cuff = false)}
	<g stroke={INK} stroke-linejoin="round" stroke-linecap="round">
		<path d="M-12.4 -0.4 L-5 -1 V12.6 L-11.4 12.4 Z" fill={PAPER} stroke="none" />
		{#if cuff}<path d="M-12.4 -0.8 L-11.4 12.8" stroke-width="1.6" />{/if}
		{#each [[-1, 0.2], [2.4, 1.2], [5.8, 0.8], [9.2, -0.8]] as [y, long] (y)}
			<path
				d="M-8.4 {y} H{long - 4} C{long - 1.4} {y} {long - 1.4} {y + 3.4} {long - 4} {y +
					3.4} H-8.4"
				fill={PAPER}
				stroke-width="1.25"
			/>
		{/each}
	</g>
{/snippet}

<!-- Forearms resting on a table whose far edge is at y = 59: draw them over the table, and the table
     over the bust. -->
{#snippet arms(w: Wear, pose: Pose)}
	{@const short = SHORT_SLEEVES.includes(w.cut)}
	{@const cloth = mainCloth(w)}
	{@const line = cloth === INK ? PAPER : INK}
	{#snippet limb(d: string, open: string)}
		<path {d} fill={short ? PAPER : cloth} stroke={short ? INK : line} stroke-width="1.7" />
		{#if !short && cloth === INK}<path {d} fill="none" stroke-width="1.7" />{/if}
		{#if short}<path d={open} fill="none" stroke-width="1.7" />{/if}
	{/snippet}
	<g stroke={INK} stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
		{#if pose === 'fold'}
			{@render limb(farArm(0), 'M23.8 44 L15.2 46')}
			{@render limb(nearArm(10, 1.6), 'M-24 44 L-15 46')}
			<g transform="translate(20 57.4) rotate(-7)">{@render fingers(!short)}</g>
		{:else if pose === 'write'}
			{@render limb(farArm(11), 'M23.8 44 L15.2 46')}
			{@render limb(nearArm(-9), 'M-24 44 L-15 46')}
			<!-- one hand flat on the page, the other closed round a pen -->
			<path
				d="M13 60 C9.6 59 7.4 61 5.4 63 C4.2 64.6 5.8 66 7.2 65 C5 66.6 5.8 68.8 8 68 C7.4 70.2 10 70.8 11 69.2 L12 69"
				fill={PAPER}
				stroke-width="1.5"
			/>
			<g transform="translate(-6 63.6)">{@render penHand()}</g>
		{:else if pose === 'listen'}
			<!-- one elbow on the table and that hand up at the ear, the other taking notes -->
			{@render limb(farArm(4), 'M23.8 44 L15.2 46')}
			<g transform="translate(1 63) scale(-1 1)">{@render penHand()}</g>
			{@render limb(
				'M-24 44 C-28 50 -32 55 -32.6 60.6 C-32.4 66.4 -26.6 68 -23.4 64 L-14.6 42 L-14 22 L-23 21 L-24.4 40 Z',
				'M-26.6 47 L-17 50'
			)}
			<path
				d="M-23.6 22 C-26 17 -25.4 11.6 -22.4 9.4 C-22 5.4 -18.8 4.8 -18 7.4 C-16.6 5 -14 5.8 -14.2 8.4 C-12.2 8 -11.2 10.6 -12.6 12.2 C-11.8 15.6 -12.8 19 -13.6 22 Z"
				fill={PAPER}
				stroke-width="1.6"
			/>
			<path d="M-18 7.4 L-18.8 12.4 M-14.2 8.4 L-15.6 13" stroke-width="1.2" />
		{:else}
			{@render limb(farArm(3.4), 'M23.8 44 L15.2 46')}
			{@render limb(nearArm(-1), 'M-24 44 L-15 46')}
		{/if}

		{#if pose === 'read'}
			<!-- a sheet held up; we see its back -->
			<path d="M-15 38 L14 36.6 L15.4 71 L-13.8 72 Z" fill={PAPER} />
			<path d="M-10 45 L9 44 M-10 50.6 L5 49.8 M-9.6 56 L8 55.2" stroke-width="0.9" opacity="0.4" />
			<g transform="translate(-6 57.6) rotate(-4)">{@render fingers(!short)}</g>
			<g transform="translate(6.6 57) scale(-1 1) rotate(-4)">{@render fingers(!short)}</g>
		{:else if pose === 'phone'}
			{#if cloth === INK}
				<rect x="-9" y="40" width="18" height="31" rx="3.8" fill={PAPER} stroke="none" />
			{/if}
			<rect x="-7.4" y="41.6" width="14.8" height="27.6" rx="2.6" fill={INK} stroke-width="1" />
			<circle cx="-3.6" cy="46" r="1.5" fill={PAPER} stroke="none" />
			<g transform="translate(-0.6 58.6) rotate(-5)">{@render fingers(!short)}</g>
			<g transform="translate(0.6 58.6) scale(-1 1) rotate(-5)">{@render fingers(!short)}</g>
		{/if}
	</g>
{/snippet}

<!-- A hand closed round a pen, coming in from the left. -->
{#snippet penHand()}
	<path
		d="M-6 -4.4 C-2 -7.4 3 -7 6.4 -4.4 C9 -2.4 8.6 0 6.4 0.4 C8 2 7.4 4 5 4 C5 6 2.6 7 0.6 6 L-5 6.4 Z"
		fill={PAPER}
		stroke-width="1.5"
	/>
	<path d="M6.4 0.4 L2 0 M5 4 L1.4 3.4" stroke-width="1.2" />
	<path d="M7.6 -14 L4 5.4" stroke-width="2.8" />
	<path d="M3.9 6 L3.2 9.4" stroke-width="1.2" />
{/snippet}
