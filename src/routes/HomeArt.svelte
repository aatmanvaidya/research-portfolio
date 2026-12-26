<!--
  Home page drawing: a waiting room. Three people sit on a row of steel chairs, each on a phone, and
  what they are looking at floats above them: a betting ad, a chatbot, a post with an abusive word
  blacked out. A TV runs the news with an odds ticker. Platforms and AI systems in an ordinary room,
  which is what the research is about.
  Pen and ink from InkDefs.svelte (#ink-line, hatching, stipple), with one spot colour, red oxide,
  the paint of the wall's lower half. Decorative; the text beside it says the same in words.
  A ginger cat sleeps in the bottom-left corner. Four things move: the fan turns, the TV's odds and
  ticker run, the cat's tail tip lifts now and then, and the chatbot card plays a short
  exchange on a loop. All of it stops for prefers-reduced-motion.
-->
<script lang="ts">
	import { head } from '#lib/components/InkPeople.svelte';
	import HomePeople from './HomePeople.svelte';

	/**
	 * The chat in the chatbot card plays in steps: she types, the message is sent, the chatbot is
	 * busy, its reply appears. The still picture (no JavaScript, or reduced motion) is the reply.
	 */
	type Step = 'typing' | 'sent' | 'thinking' | 'reply';
	const steps: [Step, number][] = [
		['typing', 1600],
		['sent', 800],
		['thinking', 1600],
		['reply', 4200]
	];
	let step: Step = $state('reply');

	$effect(() => {
		const calm = matchMedia('(prefers-reduced-motion: reduce)');
		let timer = 0;
		let i = 0;
		const next = () => {
			const [s, ms] = steps[i];
			step = s;
			i = (i + 1) % steps.length;
			timer = window.setTimeout(next, ms);
		};
		const start = () => {
			clearTimeout(timer);
			step = 'reply';
			i = 0;
			if (!calm.matches) timer = window.setTimeout(next, 2500);
		};
		start();
		calm.addEventListener('change', start);
		return () => {
			clearTimeout(timer);
			calm.removeEventListener('change', start);
		};
	});
</script>

<div class="art-wrap">
	<div class="home-art" aria-hidden="true">
		<svg class="scene" viewBox="0 0 480 436" focusable="false">
			{#snippet bubbles(x: number, y: number)}
				<circle
					cx={x}
					cy={y}
					r="3.4"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.6"
				/>
				<circle
					cx={x + 2}
					cy={y + 8}
					r="2.2"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.4"
				/>
			{/snippet}

			<defs>
				<clipPath id="home-art-panel"><rect x="6" y="6" width="468" height="424" /></clipPath>
			</defs>

			<g filter="url(#ink-line)">
				<rect x="6" y="6" width="468" height="424" fill="var(--ink-paper)" />
				<g clip-path="url(#home-art-panel)">
					<!-- wall: stippled top, red oxide below -->
					<rect x="6" y="6" width="468" height="56" fill="url(#ink-stipple)" opacity="0.7" />
					<rect x="6" y="228" width="468" height="102" fill="var(--red-oxide)" />
					<rect x="6" y="228" width="468" height="102" fill="url(#ink-hatch-wide)" opacity="0.35" />
					<line x1="6" y1="228" x2="474" y2="228" stroke="var(--ink-line)" stroke-width="2" />
					<line x1="6" y1="329" x2="474" y2="329" stroke="var(--ink-line)" stroke-width="2.2" />

					<!-- floor: the chairs' shadow, and dust -->
					<rect x="6" y="330" width="468" height="100" fill="url(#ink-stipple)" />
					<path d="M60 400 H440 L474 418 V430 H96 Z" fill="var(--ink-line)" />

					<!-- a ginger cat asleep in the corner, curled up; its tail is in the moving layer -->
					<g transform="translate(37 406) scale(-1.1 1.1)">
						<ellipse cy="14" rx="24" ry="3.2" fill="var(--ink-line)" />
						<path
							d="M-22 6 C-25 -6 -12 -16 2 -15 C13 -14 20 -8 21 0 L21 8 C10 13 -10 13 -22 6 Z"
							fill="var(--red-oxide)"
							stroke="var(--ink-line)"
							stroke-width="2"
							stroke-linejoin="round"
						/>
						<path
							d="M-14 -10 q2 4 0 8 M-7 -13 q2 4.5 0 9 M0 -14 q2 4 0 8"
							fill="none"
							stroke="var(--ink-line)"
							stroke-width="1.6"
							stroke-linecap="round"
						/>
						<path
							d="M8.5 -4.5 L9 -12 L14 -7.5 Z M17.5 -7.8 L22.5 -12 L23.5 -3.8 Z"
							fill="var(--red-oxide)"
							stroke="var(--ink-line)"
							stroke-width="1.6"
							stroke-linejoin="round"
						/>
						<path
							d="M6 5 C4 -3 9 -8 15 -8 C21 -8 26 -4 25 3 C24.5 8 19 10.5 14 10 C9.5 9.5 6.5 8 6 5 Z"
							fill="var(--red-oxide)"
							stroke="var(--ink-line)"
							stroke-width="1.8"
							stroke-linejoin="round"
						/>
						<g fill="none" stroke="var(--ink-line)" stroke-linecap="round">
							<path d="M13 -6.4 v2.4 M15.5 -7 v2.8 M18 -6.4 v2.4" stroke-width="1.1" />
							<path d="M10.5 1.2 q2 1.5 4 0 M17.5 1.2 q2 1.5 4 0" stroke-width="1.3" />
							<path
								d="M9 5 l-6 -0.8 M9 6.6 l-6 1.2 M23 5 l4.5 -0.6 M23 6.6 l4.5 0.9"
								stroke-width="0.8"
							/>
						</g>
						<path d="M15 4.2 h3 l-1.5 1.8 z" fill="var(--ink-line)" />
						<path
							d="M8.5 12.6 C8.5 9.2 14.5 9.2 15.5 12.6 Z"
							fill="var(--red-oxide)"
							stroke="var(--ink-line)"
							stroke-width="1.4"
							stroke-linejoin="round"
						/>
					</g>

					<!-- ceiling fan, seen from below; its blades turn in the moving layer -->
					<line x1="76" y1="6" x2="76" y2="30" stroke="var(--ink-line)" stroke-width="3" />
					<rect x="70" y="6" width="12" height="5" fill="var(--ink-line)" />

					<!-- TV on the wall: the news; the odds and the ticker run in the moving layer -->
					<g transform="translate(354 14)">
						<rect width="108" height="62" rx="3" fill="var(--ink-line)" />
						<rect x="5" y="5" width="98" height="52" fill="var(--ink-paper)" />
						<rect x="5" y="5" width="98" height="52" fill="url(#ink-hatch-wide)" opacity="0.5" />
						<!-- the anchor -->
						<path
							d="M22 34 C15 35.6 11.4 39 10.6 46 V57 H46 V46 C45 39 41 35.6 34 34 Z"
							fill="var(--ink-line)"
						/>
						<path d="M24 31 L23.6 36 L29 45 L33.4 36 L33 31 Z" fill="var(--ink-paper)" />
						<path d="M27.6 38 h2.8 l1 7 h-4.8 z" fill="var(--red-oxide)" />
						<g transform="translate(28 23.4) scale(0.52)">
							{@render head({ hair: 'swept', face: 'square' })}
						</g>
						<rect x="5" y="45" width="98" height="12" fill="var(--red-oxide)" />
					</g>
					<!-- its cable, down the wall to a switchboard -->
					<path
						d="M450 76 Q452 110 449 140 Q447 158 452 166"
						fill="none"
						stroke="var(--ink-line)"
						stroke-width="1.6"
					/>
					<g transform="translate(438 166)">
						<rect
							width="28"
							height="34"
							rx="2"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2"
						/>
						<g fill="var(--ink-line)">
							<rect x="5" y="6" width="5" height="9" rx="1" />
							<rect x="12" y="6" width="5" height="9" rx="1" />
							<rect x="19" y="6" width="5" height="9" rx="1" />
						</g>
						<circle
							cx="21"
							cy="25"
							r="2.4"
							fill="var(--red-oxide)"
							stroke="var(--ink-line)"
							stroke-width="1"
						/>
						<circle
							cx="9"
							cy="25"
							r="3.6"
							fill="none"
							stroke="var(--ink-line)"
							stroke-width="1.4"
						/>
					</g>

					<!-- a wall clock -->
					<g transform="translate(300 112)">
						<circle r="17" fill="var(--ink-paper)" stroke="var(--ink-line)" stroke-width="2.4" />
						<circle
							r="13"
							fill="none"
							stroke="var(--ink-line)"
							stroke-width="0.8"
							stroke-dasharray="1 5.8"
						/>
						<path
							d="M0 0 V-10 M0 0 L7 4"
							stroke="var(--ink-line)"
							stroke-width="2"
							stroke-linecap="round"
						/>
					</g>

					<!-- chairs: perforated steel backs on one beam -->
					{#each [110, 206, 302, 398] as cx (cx)}
						<rect
							x={cx - 40}
							y="236"
							width="80"
							height="80"
							rx="6"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2.2"
						/>
						<rect
							x={cx - 34}
							y="242"
							width="68"
							height="68"
							rx="4"
							fill="url(#ink-perf)"
							opacity="0.8"
						/>
						<rect
							x={cx - 43}
							y="316"
							width="86"
							height="11"
							rx="3"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2.2"
						/>
					{/each}
					<rect x="62" y="329" width="384" height="7" fill="var(--ink-line)" />
					{#each [82, 254, 426] as x (x)}
						<rect x={x - 3} y="335" width="6" height="62" fill="var(--ink-line)" />
						<rect x={x - 16} y="395" width="32" height="5" rx="2" fill="var(--ink-line)" />
					{/each}

					<!-- a helmet left on the third seat -->
					<g transform="translate(302 26)">
						<path
							d="M-26 291 Q-26 256 0 254 Q26 256 26 291 Z"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2.4"
						/>
						<path
							d="M-8 255 Q-6 272 -7 290"
							fill="none"
							stroke="var(--red-oxide)"
							stroke-width="5"
						/>
						<path d="M-20 278 Q2 266 22 276 L22 289 L-20 289 Z" fill="var(--ink-line)" />
						<path
							d="M-14 279 Q0 273 14 277"
							fill="none"
							stroke="var(--ink-paper)"
							stroke-width="1.4"
							opacity="0.8"
						/>
					</g>

					<HomePeople />

					<!-- what each of them is looking at -->
					<!-- a: a chatbot; the conversation plays in the moving layer -->
					<g transform="translate(58 70) rotate(-5 50 40)">
						<rect x="6" y="6" width="100" height="80" rx="6" fill="url(#ink-hatch)" />
						<rect
							width="100"
							height="80"
							rx="6"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2.4"
						/>
						<rect
							x="10"
							y="68"
							width="80"
							height="8"
							rx="4"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="1.4"
						/>
						<circle cx="84.5" cy="72" r="2.4" fill="var(--ink-line)" />
					</g>
					{@render bubbles(112, 158)}

					<!-- b: a betting ad, a crash game -->
					<g transform="translate(160 60) rotate(4 50 44)">
						<rect x="6" y="6" width="100" height="88" rx="6" fill="url(#ink-hatch)" />
						<rect
							width="100"
							height="88"
							rx="6"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2.4"
						/>
						<circle cx="13" cy="12" r="5" fill="var(--ink-line)" />
						<path
							d="M22 10 H60 M22 15 H40"
							stroke="var(--ink-line)"
							stroke-width="2"
							stroke-linecap="round"
						/>
						<rect
							x="8"
							y="22"
							width="84"
							height="42"
							rx="3"
							fill="var(--red-oxide)"
							stroke="var(--ink-line)"
							stroke-width="1.8"
						/>
						<path
							d="M14 58 Q42 57 58 44 T84 30"
							fill="none"
							stroke="var(--ink-paper)"
							stroke-width="2.6"
							stroke-linecap="round"
						/>
						<path
							transform="translate(84 29) rotate(-32)"
							d="M7 0 L-6 -2 L-8 -6 L-10 -5 L-8 -1 L-10 2 L-4 2 L-1 7 L2 7 L0 2 Z"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="0.9"
						/>
						<g transform="rotate(-14 26 38)">
							<rect
								x="18"
								y="30"
								width="15"
								height="15"
								rx="3"
								fill="var(--ink-paper)"
								stroke="var(--ink-line)"
								stroke-width="1.4"
							/>
							<circle cx="22" cy="34" r="1.5" fill="var(--ink-line)" />
							<circle cx="25.5" cy="37.5" r="1.5" fill="var(--ink-line)" />
							<circle cx="29" cy="41" r="1.5" fill="var(--ink-line)" />
						</g>
						<rect x="8" y="70" width="84" height="12" rx="6" fill="var(--ink-line)" />
						<path
							d="M38 76 H62"
							stroke="var(--ink-paper)"
							stroke-width="2.4"
							stroke-linecap="round"
						/>
					</g>
					{@render bubbles(208, 158)}

					<!-- c: a post with the slur blacked out, and a shield -->
					<g transform="translate(340 82) rotate(-4 50 38)">
						<rect x="6" y="6" width="100" height="72" rx="6" fill="url(#ink-hatch)" />
						<rect
							width="100"
							height="72"
							rx="6"
							fill="var(--ink-paper)"
							stroke="var(--ink-line)"
							stroke-width="2.4"
						/>
						<circle
							cx="13"
							cy="13"
							r="5"
							fill="url(#ink-cross)"
							stroke="var(--ink-line)"
							stroke-width="1.4"
						/>
						<path
							d="M22 11 H54 M22 16 H36"
							stroke="var(--ink-line)"
							stroke-width="2"
							stroke-linecap="round"
						/>
						<path
							d="M10 29 H88 M10 38 H26 M64 38 H76 M10 47 H70 M10 56 H48"
							stroke="var(--ink-line)"
							stroke-width="2.2"
							stroke-linecap="round"
						/>
						<rect x="30" y="33" width="30" height="10" rx="1.5" fill="var(--ink-line)" />
						<path
							d="M80 46 L91 50 V58 Q91 65 80 69 Q69 65 69 58 V50 Z"
							fill="var(--red-oxide)"
							stroke="var(--ink-line)"
							stroke-width="1.6"
						/>
						<path
							d="M75 57 L79 61 L86 53"
							fill="none"
							stroke="var(--ink-paper)"
							stroke-width="2.2"
							stroke-linecap="round"
							stroke-linejoin="round"
						/>
					</g>
					{@render bubbles(394, 158)}
				</g>
				<rect
					x="6"
					y="6"
					width="468"
					height="424"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="3"
				/>
			</g>
		</svg>

		<!-- Moving parts, in a second SVG on its own compositing layer, so the ink filter over the still
     scene is not redrawn on every frame. Same viewBox, stacked exactly over the scene. -->
		<svg class="live" viewBox="0 0 480 436" focusable="false">
			<defs>
				<clipPath id="home-art-ticker"><rect x="5" y="45" width="98" height="12" /></clipPath>
			</defs>

			<!-- the cat's tail, lying on the floor behind it; the tip lifts now and then. Outlines first,
		     then fills, so the hinge at the joint does not show. -->
			<g filter="url(#ink-line)">
				<g transform="translate(37 406) scale(-1.1 1.1)" fill="none" stroke-linecap="round">
					<!-- an empty box that widens the filter's area: it is sized from the shapes' geometry,
				     without their thick strokes, and would clip the tail's tip -->
					<rect x="-45" y="-5" width="32" height="26" fill="none" />
					<path d="M-19 6 C-21 11 -25 13.5 -29 13.5" stroke="var(--ink-line)" stroke-width="7.4" />
					<g transform="translate(-29 13.5)">
						<path
							class="flick"
							d="M0 0 C-4 0 -8 -1.5 -10 -6"
							stroke="var(--ink-line)"
							stroke-width="7.4"
						/>
					</g>
					<path d="M-19 6 C-21 11 -25 13.5 -29 13.5" stroke="var(--red-oxide)" stroke-width="4.2" />
					<path d="M-24.7 9.8 l2.4 4" stroke="var(--ink-line)" stroke-width="1.3" />
					<g transform="translate(-29 13.5)">
						<g class="flick">
							<path d="M0 0 C-4 0 -8 -1.5 -10 -6" stroke="var(--red-oxide)" stroke-width="4.2" />
							<path
								d="M-4.9 1.4 l1.2 -4 M-10 -2 l3.2 -1.9"
								stroke="var(--ink-line)"
								stroke-width="1.3"
							/>
						</g>
					</g>
				</g>
			</g>

			<!-- the fan's blades, turning -->
			<g filter="url(#ink-line)">
				<g transform="translate(76 34) scale(1 0.42)">
					<g class="fan">
						{#each [200, 320, 80] as a (a)}
							<path
								transform="rotate({a})"
								d="M8 -4 L46 -9 Q53 0 46 9 L8 4 Z"
								fill="var(--ink-paper)"
								stroke="var(--ink-line)"
								stroke-width="2.2"
								vector-effect="non-scaling-stroke"
							/>
						{/each}
					</g>
					<circle r="10" fill="var(--ink-line)" />
				</g>
			</g>

			<!-- the TV: odds rising and falling, and the ticker running -->
			<g transform="translate(354 14)" filter="url(#ink-line)">
				<g fill="var(--ink-paper)" stroke="var(--ink-line)" stroke-width="1.4">
					<rect
						class="bar"
						x="58"
						y="31"
						width="8"
						height="11"
						vector-effect="non-scaling-stroke"
					/>
					<rect
						class="bar b2"
						x="70"
						y="23"
						width="8"
						height="19"
						vector-effect="non-scaling-stroke"
					/>
					<rect
						class="bar b3"
						x="82"
						y="15"
						width="8"
						height="27"
						fill="var(--red-oxide)"
						vector-effect="non-scaling-stroke"
					/>
				</g>
				<g clip-path="url(#home-art-ticker)">
					<g class="ticker" stroke="var(--ink-paper)" stroke-width="2" stroke-linecap="round">
						{#each [0, 98] as dx (dx)}
							<path transform="translate({dx} 0)" d="M3 51 H19 M25 51 H35 M41 51 H62 M68 51 H95" />
						{/each}
					</g>
				</g>
			</g>

			<!-- the chatbot card: she types, sends, the chatbot is busy, its reply writes itself out -->
			<g transform="translate(58 70) rotate(-5 50 40)" filter="url(#ink-line)">
				<g class="msg" class:off={step === 'typing'}>
					<rect x="42" y="11" width="48" height="18" rx="9" fill="var(--ink-line)" />
					<path
						d="M49 18 H80 M49 23.5 H68"
						stroke="var(--ink-paper)"
						stroke-width="2.2"
						stroke-linecap="round"
					/>
				</g>
				<path
					class="spark"
					class:busy={step === 'thinking'}
					d="M15 37 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2 z"
					fill="var(--red-oxide)"
					stroke="var(--ink-line)"
					stroke-width="1"
				/>
				<g class="dots" class:off={step !== 'thinking'}>
					<rect
						x="25"
						y="36"
						width="27"
						height="13"
						rx="6.5"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.8"
					/>
					{#each [32, 38.5, 45] as cx (cx)}
						<circle {cx} cy="42.5" r="1.8" fill="var(--ink-line)" />
					{/each}
				</g>
				<g class="reply" class:off={step !== 'reply'}>
					<rect
						x="25"
						y="35"
						width="66"
						height="30"
						rx="10"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.8"
					/>
					{#each [['M33 43 H82', 0.1], ['M33 50 H78', 0.45], ['M33 57 H62', 0.8]] as [d, delay] (d)}
						<path
							class="ln"
							d={String(d)}
							pathLength="1"
							style:--d="{delay}s"
							stroke="var(--ink-line)"
							stroke-width="2"
							stroke-linecap="round"
						/>
					{/each}
				</g>
				<path
					class="draft"
					class:on={step === 'typing'}
					d="M15 72 H64"
					pathLength="1"
					stroke="var(--ink-line)"
					stroke-width="1.8"
					stroke-linecap="round"
				/>
			</g>
		</svg>
	</div>
</div>

<style>
	.art-wrap {
		position: relative;
	}

	.home-art {
		position: relative;
	}
	svg {
		display: block;
		width: 100%;
		height: auto;
	}
	.live {
		position: absolute;
		inset: 0;
		pointer-events: none;
		will-change: transform;
	}

	/* the fan: a slow regulator setting */
	.fan {
		animation: spin 2.2s linear infinite;
	}
	@keyframes spin {
		to {
			transform: rotate(360deg);
		}
	}

	/* the TV */
	.bar {
		transform-box: fill-box;
		transform-origin: 50% 100%;
		animation: odds 7s ease-in-out infinite;
	}
	.b2 {
		animation-name: odds-2;
	}
	.b3 {
		animation-name: odds-3;
	}
	@keyframes odds {
		0%,
		100% {
			transform: scaleY(1);
		}
		35% {
			transform: scaleY(1.45);
		}
		70% {
			transform: scaleY(0.75);
		}
	}
	@keyframes odds-2 {
		0%,
		100% {
			transform: scaleY(1);
		}
		30% {
			transform: scaleY(0.7);
		}
		65% {
			transform: scaleY(1.2);
		}
	}
	@keyframes odds-3 {
		0%,
		100% {
			transform: scaleY(1);
		}
		40% {
			transform: scaleY(0.82);
		}
		75% {
			transform: scaleY(1.08);
		}
	}
	.ticker {
		animation: ticker 6s linear infinite;
	}
	@keyframes ticker {
		to {
			transform: translateX(-98px);
		}
	}

	/* the chat */
	.msg,
	.dots,
	.reply {
		transform-box: fill-box;
		transition:
			opacity 0.3s,
			transform 0.35s cubic-bezier(0.34, 1.5, 0.6, 1);
	}
	.msg {
		transform-origin: 100% 100%;
	}
	.dots {
		transform-origin: 0 50%;
	}
	.msg.off,
	.dots.off {
		opacity: 0;
		transform: scale(0.6);
	}
	.reply.off {
		opacity: 0;
		transform: translateY(3px);
	}
	.dots circle {
		transform-box: fill-box;
		animation: bob 0.9s ease-in-out infinite;
	}
	.dots circle:nth-of-type(2) {
		animation-delay: 0.15s;
	}
	.dots circle:nth-of-type(3) {
		animation-delay: 0.3s;
	}
	@keyframes bob {
		0%,
		60%,
		100% {
			transform: translateY(0);
		}
		30% {
			transform: translateY(-2.4px);
		}
	}
	.spark {
		transform-box: fill-box;
		transform-origin: center;
	}
	/* the cat's tail: long still spells, then the tip lifts and settles */
	.flick {
		animation: flick 6s ease-in-out infinite;
	}
	@keyframes flick {
		0%,
		55%,
		100% {
			transform: rotate(0deg);
		}
		62% {
			transform: rotate(34deg);
		}
		69% {
			transform: rotate(10deg);
		}
		76% {
			transform: rotate(24deg);
		}
		86% {
			transform: rotate(0deg);
		}
	}
	.spark.busy {
		animation: twinkle 0.9s ease-in-out infinite;
	}
	@keyframes twinkle {
		50% {
			transform: scale(1.3) rotate(45deg);
		}
	}
	/* Lines drawn by moving a dash along a path of length 1; 1.1 hides the dash and its round cap. */
	.ln {
		stroke-dasharray: 1 2;
		stroke-dashoffset: 0;
		transition: stroke-dashoffset 0.45s ease-out var(--d);
	}
	.reply.off .ln {
		stroke-dashoffset: 1.1;
		transition: stroke-dashoffset 0s 0.3s;
	}
	.draft {
		stroke-dasharray: 1 2;
		stroke-dashoffset: 1.1;
		transition: stroke-dashoffset 0.15s;
	}
	.draft.on {
		stroke-dashoffset: 0;
		transition: stroke-dashoffset 1.3s steps(10, end);
	}

	@media (prefers-reduced-motion: reduce) {
		.fan,
		.bar,
		.ticker,
		.dots circle,
		.spark.busy,
		.flick {
			animation: none;
		}
	}
</style>
