<!--
  Home page drawing: a waiting room. Three people sit on a row of steel chairs, each on a phone, and
  what they are looking at floats above them: a betting ad, a chatbot, a post with an abusive word
  blacked out. A TV runs the news with an odds ticker. Platforms and AI systems in an ordinary room,
  which is what the research is about.
  Pen and ink from InkDefs.svelte (#ink-line, hatching, stipple), with one spot colour, red oxide,
  the paint of the wall's lower half. Decorative; the text beside it says the same in words.
-->
<script lang="ts">
</script>

<svg class="home-art" viewBox="0 0 480 400" aria-hidden="true" focusable="false">
	{#snippet tube(d: string, w: number, fill: string)}
		<path
			{d}
			fill="none"
			stroke="var(--ink-line)"
			stroke-width={w + 4}
			stroke-linecap="round"
			stroke-linejoin="round"
		/>
		<path
			{d}
			fill="none"
			stroke={fill}
			stroke-width={w}
			stroke-linecap="round"
			stroke-linejoin="round"
		/>
	{/snippet}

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

	<!-- Heads in the manner of Votes in a Name: turned three-quarters to the right (mirror the group
	     to face left), the ear on the far side, brows that hook into a dot for the eye, one long nose
	     line. Head-local units, centred on the eyes; hair is drawn per person around them. -->
	{#snippet neck()}
		<path d="M-7 9 L6 11 L6.5 24 L-7.5 24 Z" fill="var(--ink-paper)" />
		<path
			d="M-7 9 L-7.5 24 M6 11 L6.5 24"
			fill="none"
			stroke="var(--ink-line)"
			stroke-width="1.8"
		/>
	{/snippet}

	{#snippet head(mouth: 'line' | 'smile' | 'moustache', ear: boolean, glasses: boolean)}
		{#if ear}
			<path
				d="M-10.5 -1.5 C-16 -3.5 -16.5 6 -10 6.5 Z"
				fill="var(--ink-paper)"
				stroke="var(--ink-line)"
				stroke-width="1.8"
				stroke-linejoin="round"
			/>
			<path
				d="M-12.6 1.2 q-1.8 1.6 0 3.4"
				fill="none"
				stroke="var(--ink-line)"
				stroke-width="1.1"
				stroke-linecap="round"
			/>
		{/if}
		<path
			d="M-10 -11 C-9 -18 6 -20 11 -12 C13.5 -7 13 1 12 5 C11 11 7 16.5 2 17 C-4 17.5 -9 13 -11 7 C-12.5 1 -12.5 -6 -10 -11 Z"
			fill="var(--ink-paper)"
			stroke="var(--ink-line)"
			stroke-width="2"
			stroke-linejoin="round"
		/>
		<g fill="none" stroke="var(--ink-line)" stroke-width="1.5" stroke-linecap="round">
			{#if glasses}
				<path d="M-5.5 -6.8 Q-3 -8.8 -0.5 -7.3 M5 -7.5 Q7.5 -9.3 10 -7.7" />
			{:else}
				<path d="M-5.5 -1.2 Q-3 -4.8 -0.2 -2.4 M4.5 -2.4 Q7 -5.8 9.8 -2.9" />
			{/if}
			<path d="M4.6 -2.2 C3.6 2 8.6 5 7.6 7.6 C6.9 9.3 4.6 9.6 3.6 8.1" />
			{#if mouth === 'smile'}
				<path d="M1.5 12 Q4.6 14 7.6 11.6" />
			{:else if mouth === 'line'}
				<path d="M2 12.6 Q4.6 13.4 7.2 12.4" />
			{/if}
		</g>
		<g fill="var(--ink-line)">
			{#if glasses}
				<circle cx="-0.4" cy="-1" r="1.15" />
				<circle cx="7.8" cy="-1" r="1.15" />
			{:else}
				<circle cx="-0.5" cy="-1.5" r="1.35" />
				<circle cx="9.4" cy="-2" r="1.35" />
			{/if}
			{#if mouth === 'moustache'}
				<path d="M-1.2 12.9 Q4.4 9.4 10.8 12.6 L10.2 14 Q7.6 12.9 4.6 13.5 Q1.6 13.3 -0.8 14.3 Z" />
			{/if}
		</g>
		{#if glasses}
			<g fill="none" stroke="var(--ink-line)" stroke-linecap="round">
				<path d="M-11 -3.5 H11.5" stroke-width="1.8" />
				<path
					d="M-3.2 -3.5 C-3.4 2.2 2.6 2.4 2.4 -3.5 M5.4 -3.5 C5.3 1.8 10.6 2 11 -3.5"
					stroke-width="1.5"
				/>
			</g>
		{/if}
	{/snippet}

	<defs>
		<clipPath id="home-art-panel"><rect x="6" y="6" width="468" height="388" /></clipPath>
	</defs>

	<g filter="url(#ink-line)">
		<rect x="6" y="6" width="468" height="388" fill="var(--ink-paper)" />
		<g clip-path="url(#home-art-panel)">
			<!-- wall: stippled top, red oxide below -->
			<rect x="6" y="6" width="468" height="56" fill="url(#ink-stipple)" opacity="0.7" />
			<rect x="6" y="206" width="468" height="96" fill="var(--red-oxide)" />
			<rect x="6" y="206" width="468" height="96" fill="url(#ink-hatch-wide)" opacity="0.35" />
			<line x1="6" y1="206" x2="474" y2="206" stroke="var(--ink-line)" stroke-width="2" />
			<line x1="6" y1="301" x2="474" y2="301" stroke="var(--ink-line)" stroke-width="2.2" />

			<!-- floor: the chairs' shadow, and dust -->
			<rect x="6" y="302" width="468" height="92" fill="url(#ink-stipple)" />
			<path d="M60 368 H440 L474 384 V394 H96 Z" fill="var(--ink-line)" />

			<!-- ceiling fan, seen from below -->
			<line x1="76" y1="6" x2="76" y2="30" stroke="var(--ink-line)" stroke-width="3" />
			<rect x="70" y="6" width="12" height="5" fill="var(--ink-line)" />
			<g transform="translate(76 34) scale(1 0.42)">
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
				<circle r="10" fill="var(--ink-line)" />
			</g>

			<!-- TV on the wall: the news, with odds in the ticker -->
			<g transform="translate(354 14)">
				<rect width="108" height="62" rx="3" fill="var(--ink-line)" />
				<rect x="5" y="5" width="98" height="52" fill="var(--ink-paper)" />
				<rect x="5" y="5" width="98" height="52" fill="url(#ink-hatch-wide)" opacity="0.5" />
				<circle
					cx="28"
					cy="25"
					r="7.5"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.6"
				/>
				<path
					d="M20.5 24 Q21 15 28 15.5 Q35 15 35.5 24 Q31 19.5 28 20 Q24 19.5 20.5 24 Z"
					fill="var(--ink-line)"
				/>
				<path d="M14 57 Q15 37 28 36 Q41 37 42 57 Z" fill="var(--ink-line)" />
				<path d="M25 36 L28 44 L31 36" fill="var(--ink-paper)" />
				<g fill="var(--ink-paper)" stroke="var(--ink-line)" stroke-width="1.4">
					<rect x="58" y="31" width="8" height="11" />
					<rect x="70" y="23" width="8" height="19" />
					<rect x="82" y="15" width="8" height="27" fill="var(--red-oxide)" />
				</g>
				<rect x="5" y="45" width="98" height="12" fill="var(--red-oxide)" />
				<g stroke="var(--ink-paper)" stroke-width="2" stroke-linecap="round">
					<line x1="11" y1="51" x2="27" y2="51" />
					<line x1="33" y1="51" x2="43" y2="51" />
					<line x1="49" y1="51" x2="70" y2="51" />
					<line x1="76" y1="51" x2="96" y2="51" />
				</g>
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
				<circle cx="9" cy="25" r="3.6" fill="none" stroke="var(--ink-line)" stroke-width="1.4" />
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
					y="214"
					width="80"
					height="76"
					rx="6"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2.2"
				/>
				<rect
					x={cx - 34}
					y="220"
					width="68"
					height="64"
					rx="4"
					fill="url(#ink-perf)"
					opacity="0.8"
				/>
				<rect
					x={cx - 43}
					y="290"
					width="86"
					height="11"
					rx="3"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2.2"
				/>
			{/each}
			<rect x="62" y="302" width="384" height="7" fill="var(--ink-line)" />
			{#each [82, 254, 426] as x (x)}
				<rect x={x - 3} y="308" width="6" height="58" fill="var(--ink-line)" />
				<rect x={x - 16} y="364" width="32" height="5" rx="2" fill="var(--ink-line)" />
			{/each}

			<!-- a helmet left on the third seat -->
			<g transform="translate(302 0)">
				<path
					d="M-26 291 Q-26 256 0 254 Q26 256 26 291 Z"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2.4"
				/>
				<path d="M-8 255 Q-6 272 -7 290" fill="none" stroke="var(--red-oxide)" stroke-width="5" />
				<path d="M-20 278 Q2 266 22 276 L22 289 L-20 289 Z" fill="var(--ink-line)" />
				<path
					d="M-14 279 Q0 273 14 277"
					fill="none"
					stroke="var(--ink-paper)"
					stroke-width="1.4"
					opacity="0.8"
				/>
			</g>

			<!-- 1: a woman in a kurta and dupatta, chatting with an AI -->
			<g transform="translate(110 0)">
				<path
					transform="translate(0 191)"
					d="M-13 -6 C-15.5 -21 13 -24 14.5 -7 C15.5 4 14.5 16 18 34 Q0 40 -17 34 C-14.5 18 -15 4 -13 -6 Z"
					fill="var(--ink-line)"
				/>
				<g transform="translate(0 191)">{@render neck()}</g>
				<path
					d="M-25 222 Q-26 214 -12 212 L12 212 Q26 214 25 222 L27 292 L-27 292 Z"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2.2"
				/>
				<path d="M-7 212 Q0 223 7 212" fill="none" stroke="var(--ink-line)" stroke-width="1.6" />
				<path
					d="M-25 217 Q0 247 25 217 L24 228 Q0 258 -24 228 Z"
					fill="var(--red-oxide)"
					stroke="var(--ink-line)"
					stroke-width="1.8"
				/>
				<path
					d="M-25 217 Q0 247 25 217 L24 228 Q0 258 -24 228 Z"
					fill="url(#ink-hatch-wide)"
					opacity="0.5"
				/>
				<g transform="translate(0 191)">
					{@render head('line', false, false)}
					<path
						d="M12.5 -5 C11 -11 6 -13.5 3 -13 C-2 -12 -7 -9 -9 -4 C-10 -1 -10.5 3 -11.5 7 L-13.2 7 C-14.6 -6 -11 -19.5 1 -19.8 C9 -19.8 14 -13 12.5 -5 Z"
						fill="var(--ink-line)"
					/>
				</g>
				{@render tube('M-10 292 L-11 351', 11, 'var(--ink-paper)')}
				{@render tube('M10 292 L11 351', 11, 'var(--ink-paper)')}
				<path
					d="M-22 359 Q-22 352 -12 352 Q-4 352 -4 359 Z M4 359 Q4 352 12 352 Q22 352 22 359 Z"
					fill="var(--ink-line)"
				/>
				{@render tube('M-23 224 L-29 254 L-9 262', 7, 'var(--ink-paper)')}
				{@render tube('M23 224 L29 254 L9 262', 7, 'var(--ink-paper)')}
				<rect
					x="-7"
					y="249"
					width="14"
					height="22"
					rx="2"
					fill="var(--ink-line)"
					transform="rotate(-6 0 260)"
				/>
			</g>

			<!-- 2: a young man in a black T-shirt and earphones, on a betting ad -->
			<g transform="translate(206 0)">
				<g transform="translate(0 190)">{@render neck()}</g>
				<path
					d="M-26 222 Q-26 214 -12 212 L12 212 Q26 214 26 222 L24 272 L-24 272 Z"
					fill="var(--ink-line)"
				/>
				<path d="M-7 212 Q0 219 7 212" fill="none" stroke="var(--ink-paper)" stroke-width="1.6" />
				<rect
					x="-24"
					y="271"
					width="48"
					height="21"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2"
				/>
				<rect x="-24" y="271" width="48" height="21" fill="url(#ink-hatch)" />
				{@render tube('M-10 292 L-11 349', 12, 'var(--ink-paper)')}
				{@render tube('M10 292 L11 349', 12, 'var(--ink-paper)')}
				<path
					d="M-10 292 L-11 349 M10 292 L11 349"
					fill="none"
					stroke="url(#ink-hatch)"
					stroke-width="12"
				/>
				<path
					d="M-23 359 Q-23 347 -13 347 Q-3 347 -2 359 Z M2 359 Q3 347 13 347 Q23 347 23 359 Z"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2"
				/>
				<path d="M-23 359 H-2 M2 359 H23" stroke="var(--ink-line)" stroke-width="3.5" />
				<g transform="translate(0 190)">
					{@render head('line', true, false)}
					<g fill="var(--ink-line)">
						<path
							d="M-12 -1 C-13.5 -14 -6 -19.5 2 -19.5 C9 -19.5 13.5 -14 12.5 -6 C9 -9.5 3 -11 -3 -9 C-6 -8 -8.5 -5.5 -9.5 -1 Z"
						/>
						{#each [[-11.6, -5, 3.6], [-10.6, -11, 4.2], [-6, -16, 4.4], [0, -18, 4.4], [6, -17.4, 4.2], [10.6, -13.6, 3.8], [12.6, -8.6, 3], [8.4, -9.6, 2.4], [3.6, -10.6, 2.4], [-1.2, -10.2, 2.4], [-5.6, -8.2, 2.4]] as [cx, cy, r], k (k)}
							<circle {cx} {cy} {r} />
						{/each}
						<circle cx="-12.4" cy="3.6" r="2.1" />
					</g>
				</g>
				<path
					d="M-12.4 194.5 Q-18 232 -5 256"
					fill="none"
					stroke="var(--ink-line)"
					stroke-width="1"
				/>
				{@render tube('M-24 222 L-29 244', 9, 'var(--ink-line)')}
				{@render tube('M24 222 L29 244', 9, 'var(--ink-line)')}
				{@render tube('M-29 245 L-27 256 L-9 262', 7, 'var(--ink-paper)')}
				{@render tube('M29 245 L27 256 L9 262', 7, 'var(--ink-paper)')}
				<rect
					x="-7"
					y="249"
					width="14"
					height="22"
					rx="2"
					fill="var(--ink-line)"
					stroke="var(--ink-paper)"
					stroke-width="1.6"
					transform="rotate(5 0 260)"
				/>
			</g>

			<!-- 4: an older man, glasses, a pen in his shirt pocket, on a post that hides a slur -->
			<g transform="translate(398 0)">
				<g transform="translate(0 191) scale(-1 1)">{@render neck()}</g>
				<path
					d="M-27 222 Q-27 214 -12 212 L12 212 Q27 214 27 222 L25 274 L-25 274 Z"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2.2"
				/>
				<path
					d="M-27 222 Q-27 214 -12 212 L12 212 Q27 214 27 222 L25 274 L-25 274 Z"
					fill="url(#ink-check)"
				/>
				<path
					d="M-9 212 L0 222 L9 212 L5 209 L0 215 L-5 209 Z"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.6"
				/>
				<line x1="0" y1="222" x2="0" y2="274" stroke="var(--ink-line)" stroke-width="1.4" />
				<rect
					x="-20"
					y="228"
					width="12"
					height="12"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="1.4"
				/>
				<rect x="-17" y="222" width="3" height="12" rx="1" fill="var(--ink-line)" />
				<rect
					x="-25"
					y="273"
					width="50"
					height="19"
					fill="var(--ink-paper)"
					stroke="var(--ink-line)"
					stroke-width="2"
				/>
				<rect x="-25" y="273" width="50" height="19" fill="url(#ink-hatch-fine)" />
				{@render tube('M-10 292 L-11 351', 12, 'var(--ink-paper)')}
				{@render tube('M10 292 L11 351', 12, 'var(--ink-paper)')}
				<path
					d="M-10 292 L-11 351 M10 292 L11 351"
					fill="none"
					stroke="url(#ink-hatch-fine)"
					stroke-width="12"
				/>
				<path
					d="M-23 359 Q-22 353 -12 353 Q-4 353 -4 359 Z M4 359 Q4 353 12 353 Q22 353 23 359 Z"
					fill="var(--ink-line)"
				/>
				<g transform="translate(0 191) scale(-1 1)">
					{@render head('moustache', true, true)}
					<path
						d="M-12.6 -4 C-12.8 -10 -9.5 -14.5 -5.5 -15.5 C-7.5 -11.5 -8.6 -7.5 -9 -3.5 C-9.6 -1.6 -11.4 -1.2 -12.6 -4 Z"
						fill="var(--ink-paper)"
						stroke="var(--ink-line)"
						stroke-width="1.4"
					/>
					<path
						d="M-12.6 -4 C-12.8 -10 -9.5 -14.5 -5.5 -15.5 C-7.5 -11.5 -8.6 -7.5 -9 -3.5 C-9.6 -1.6 -11.4 -1.2 -12.6 -4 Z"
						fill="url(#ink-hatch-fine)"
					/>
					<path
						d="M10.8 -11.5 C12.6 -9.5 13.3 -6.5 13 -4 L11.8 -5 C11.6 -7.5 11.2 -9.4 10 -11 Z"
						fill="var(--ink-line)"
					/>
					<path
						d="M-4 -12.5 q4 -1.6 8 -0.4 M-2.5 -10 q3 -1 6 -0.2"
						fill="none"
						stroke="var(--ink-line)"
						stroke-width="0.9"
						stroke-linecap="round"
					/>
				</g>
				{@render tube('M-25 222 L-29 240', 10, 'var(--ink-paper)')}
				{@render tube('M25 222 L29 240', 10, 'var(--ink-paper)')}
				{@render tube('M-29 241 L-27 256 L-9 261', 7, 'var(--ink-paper)')}
				{@render tube('M29 241 L27 256 L9 261', 7, 'var(--ink-paper)')}
				<rect
					x="-7"
					y="248"
					width="14"
					height="22"
					rx="2"
					fill="var(--ink-line)"
					transform="rotate(-4 0 259)"
				/>
			</g>

			<!-- what each of them is looking at -->
			<!-- a: a chatbot -->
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
				<rect x="42" y="11" width="48" height="18" rx="9" fill="var(--ink-line)" />
				<path
					d="M49 18 H80 M49 23.5 H68"
					stroke="var(--ink-paper)"
					stroke-width="2.2"
					stroke-linecap="round"
				/>
				<path
					d="M15 37 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2 z"
					fill="var(--red-oxide)"
					stroke="var(--ink-line)"
					stroke-width="1"
				/>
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
				<path
					d="M33 43 H82 M33 50 H78 M33 57 H62"
					stroke="var(--ink-line)"
					stroke-width="2"
					stroke-linecap="round"
				/>
				<rect x="58" y="69" width="32" height="7" rx="3.5" fill="var(--ink-line)" />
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
				<path d="M38 76 H62" stroke="var(--ink-paper)" stroke-width="2.4" stroke-linecap="round" />
			</g>
			{@render bubbles(208, 158)}

			<!-- c: a post with the slur blacked out, and a shield -->
			<g transform="translate(340 92) rotate(-4 50 38)">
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
			{@render bubbles(394, 168)}
		</g>
		<rect
			x="6"
			y="6"
			width="468"
			height="388"
			fill="none"
			stroke="var(--ink-line)"
			stroke-width="3"
		/>
	</g>
</svg>

<style>
	.home-art {
		display: block;
		width: 100%;
		height: auto;
	}
</style>
