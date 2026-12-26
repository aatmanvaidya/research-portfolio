<!--
  The three people in the home drawing's waiting room, each on a phone in their own way: she types
  with both thumbs, he slouches with it in one hand, and the older man holds his at arm's length and
  pokes at it. Heads come from InkPeople.svelte. Coordinates are the drawing's own: eyes near y = 200,
  the seats' front edge at 316, feet on the floor at 400.
-->
<svelte:options namespace="svg" />

<script lang="ts">
	import { backHair, fingers, head, plait, type Person } from '#lib/components/InkPeople.svelte';
	import { pen } from '#lib/pen.ts';

	const ink = 'var(--ink-line)';
	const paper = 'var(--ink-paper)';
	const spot = 'var(--red-oxide)';

	const woman: Person = {
		hair: 'braid',
		face: 'soft',
		nose: 'round',
		gaze: 'down',
		earring: true,
		cloth: 'var(--red-oxide)'
	};
	const youth: Person = { hair: 'curly', gaze: 'down' };
	const elder: Person = {
		hair: 'receding',
		grey: true,
		face: 'square',
		nose: 'round',
		glasses: 'square',
		beard: 'brush'
	};

	// Outlines used twice, for a colour and for the pattern or line over it.
	const shirt =
		'M-9 217 C-18 219 -25 222 -28 231 C-30 250 -31 276 -29 313 L28 313 C31 288 30 250 28 233 C26 223 18 219 10 216 Z';
	const sleeve = 'M-19 220 C-28 223 -33 233 -38 257 L-19 262 L-16 243';
	const farSleeve = 'M20 220 C28 223 32 231 36 246 L24 254 L20 246';
</script>

<g stroke={ink} stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round">
	<!-- 1: a woman in a kurta and dupatta, typing to a chatbot -->
	<g transform="translate(110 0)">
		<g stroke="none" transform="translate(1 200) rotate(7) scale(1.12)">
			{@render backHair(woman)}
		</g>
		<!-- churidar and sandals -->
		<path d="M-20 366 H-8 L-9 392 H-18 Z M10 366 H22 L20 392 H11 Z" fill={ink} />
		<path d="M-18 390 h9 c1 3 5 5 10 6.4 c2 0.6 2.4 3.6 0 3.6 h-19 z" fill={paper} />
		<path d="M11 390 h9 c1 3 5 5 10 6.4 c2 0.6 2.4 3.6 0 3.6 h-19 z" fill={paper} />
		<path d="M-7 393 l-3.4 6.4 M22 393 l-3.4 6.4" stroke-width="2.6" />
		<!-- the kurta, over the knees -->
		<path
			d="M-26 296 C-33 306 -37 318 -36 330 L-32 370 C-16 375 18 375 34 369 L37 330 C38 318 33 306 26 296 Z"
			fill={paper}
		/>
		<path
			d="M-9 217 C-18 219 -25 222 -27 231 C-28 246 -25 268 -26 300 L26 300 C26 280 28 252 27 233 C26 223 18 219 10 216 Z"
			fill={paper}
			stroke="none"
		/>
		<path d="M-27 231 C-28 246 -25 268 -26 298 M27 233 C28 252 26 280 26 298" fill="none" />
		<path d="M-32 363 C-16 368 18 368 34 362" fill="none" stroke-width="1.2" />
		<g fill={ink} stroke="none">
			<path
				d={pen('M-29 325 C-25 315 -10 314 -5 323 C-3 330 -3 344 -4 358', 1.5, [0.3, 1, 1, 0.3])}
			/>
			<path d={pen('M7 324 C11 315 25 315 30 325', 1.5, [0.3, 1, 0.3])} />
			<path d={pen('M-20 330 C-21 340 -20 350 -19 356', 1.2)} />
			<path d={pen('M22 332 C23 342 22 350 21 354', 1.2)} />
		</g>
		<!-- neckline, with a line of trim -->
		<path
			d="M-12.6 217 C-10.6 231 -3 237 3 237 C9 236 14 229 14.4 216"
			fill="none"
			stroke-width="1.1"
		/>
		<path
			d="M-9 214 C-7 227 -1 232 3 232 C7 231 10 224 10.5 213 Z"
			fill={paper}
			stroke-width="1.6"
		/>
		<path
			d="M19 219 C28 222 31 234 33 246 L39 272 C41 281 37 287 30 287 L22 286 L22 252"
			fill={paper}
		/>
		<!-- dupatta, over the far shoulder and down into the lap -->
		<path
			d="M10 217 C15 215 23 218 27 226 C29 244 25 262 27 284 C28 300 34 316 33 334 C32.6 341 32 346 31 351 L22 349 L16 352 L9 348 C9 330 6 314 6 296 C6 270 14 244 10 217 Z"
			fill={spot}
		/>
		<g fill={ink} stroke="none">
			<path
				d={pen('M14 219 C18 242 11 266 12 292 C12.6 312 16 328 15.6 346', 1.5, [0.3, 1, 0.9, 0.3])}
			/>
			<path
				d={pen('M19 219 C23 240 18 262 19 286 C20 306 24 322 22.6 343', 1.3, [0.3, 1, 0.9, 0.3])}
			/>
			<path d={pen('M24 288 C25 306 29 318 28 336', 1.1)} />
		</g>
		<path
			d="M11 349 v5 M14 351 v5 M17.6 351.4 v5 M21.4 349.6 v5 M25 350.4 v5 M29 351 v5"
			stroke-width="1.3"
		/>
		<!-- arms, and both hands round the phone -->
		<path
			d="M37.4 265 L39 272 C41 281 37 287 30 287 L9 284 L11 273 L28 274 L28 266 Z"
			fill={paper}
			stroke="none"
		/>
		<path d="M37.4 265 L39 272 C41 281 37 287 30 287 L9 284 M11 273 L27 274" fill="none" />
		<rect x="-8" y="255" width="16" height="28" rx="3" fill={ink} transform="rotate(-3 0 270)" />
		<circle cx="-3.6" cy="260" r="1.5" fill={paper} stroke="none" />
		<path
			d="M-20 222 C-27 225 -31 234 -33 246 L-40 274 C-42 283 -38 289 -31 289 L-9 285 L-11 273 L-27 275 L-22 252"
			fill={paper}
		/>
		<path d="M-30 277 L-28 288.6 M29 275 L31 286.6" stroke-width="1.4" />
		<g transform="translate(-1 273.4) rotate(-6 -10 5)">{@render fingers()}</g>
		<g transform="translate(1 273) scale(-1 1) rotate(-6 -10 5)">{@render fingers()}</g>
		<g stroke="none" transform="translate(1 200) scale(1.12)">{@render plait(woman)}</g>
		<g stroke="none" transform="translate(1 200) rotate(7) scale(1.12)">
			{@render head(woman)}
		</g>
	</g>

	<!-- 2: a young man in a black T-shirt and earphones, slouching, one hand on his knee -->
	<g transform="translate(206 0)">
		<!-- jeans, knees apart -->
		<path
			d="M-26 304 C-34 312 -39 322 -38 334 L-34 386 L-14 386 L-11 344 C-9 336 -4 331 1 331 C6 331 10 336 12 344 L15 386 L35 386 L39 334 C40 322 35 312 27 304 Z"
			fill={paper}
		/>
		<g fill={ink} stroke="none">
			<path d={pen('M-35 326 C-31 316 -17 315 -11 324', 1.5, [0.3, 1, 0.3])} />
			<path d={pen('M12 324 C17 315 31 316 36 326', 1.5, [0.3, 1, 0.3])} />
			<path d={pen('M-1 313 C1 320 1 326 1 331', 1.5, [0.4, 1, 1])} />
			<path d={pen('M-25 338 C-25 352 -24 366 -23 378', 1.2)} />
			<path d={pen('M26 338 C26 352 26 366 25 378', 1.2)} />
		</g>
		<path d="M-34.4 380 H-14 M14.6 380 H35.4" stroke-width="1.3" fill="none" />
		<!-- canvas shoes -->
		<path d="M-31 386 h14 c2 4 6 6 11 8 c3 1 4 6 1 6 h-26 z" fill={spot} />
		<path d="M17 386 h14 c2 4 6 6 11 8 c3 1 4 6 1 6 h-26 z" fill={spot} />
		<path d="M-31 396.6 h27 M17 396.6 h27" stroke-width="1.6" />
		<path
			d="M-17 388 l-3.4 3.4 M-13.6 390.6 l-3 3.4 M31 388 l-3.4 3.4 M34.4 390.6 l-3 3.4"
			stroke={paper}
			stroke-width="1.3"
		/>
		<!-- T-shirt -->
		<path
			d="M-9 217 C-18 219 -25 222 -28 231 C-29 250 -26 274 -26 300 L-27 314 L27 314 L26 290 C27 268 29 250 28 234 C26 223 18 219 10 216 Z"
			fill={ink}
		/>
		<path
			d="M-9 213 C-8 225 -2 230 3 230 C8 229.4 10.6 223 10.6 212 Z"
			fill={paper}
			stroke-width="1.6"
		/>
		<!-- the far arm, its hand on his thigh -->
		<path
			d="M34 254 L38 280 C39 288 36 296 32.4 306 L20.4 304 L24 284 L20 258"
			fill={paper}
			stroke="none"
		/>
		<path d="M34 254 L38 280 C39 288 36 296 32.4 306 M20.4 304 L24 284 L20 258" fill="none" />
		<path
			d="M20.4 304 C18.6 309 14.6 312 13 316.4 C12.2 319 15.4 320.2 17 317.8 L18.6 315.8 C17.8 318.6 16.8 321.4 16.8 324 C17 326.8 20.6 326.8 21.2 324 C21.2 327.6 25.6 327.8 26 324.2 C26.6 327.2 30.6 326.8 30.6 323.4 C31.6 325.6 34.8 324.8 34.8 322 C35 316 34.4 311 32.4 305 Z"
			fill={paper}
			stroke="none"
		/>
		<path
			d="M20.4 304 C18.6 309 14.6 312 13 316.4 C12.2 319 15.4 320.2 17 317.8 L18.6 315.8 C17.8 318.6 16.8 321.4 16.8 324 C17 326.8 20.6 326.8 21.2 324 C21.2 327.6 25.6 327.8 26 324.2 C26.6 327.2 30.6 326.8 30.6 323.4 C31.6 325.6 34.8 324.8 34.8 322 C35 316 34.4 311 32.4 305"
			fill="none"
			stroke-width="1.7"
		/>
		<path
			d={pen('M21.2 324 L22.2 316.6', 1.3, [1, 0.4]) +
				pen('M26 324.2 L26.2 316.4', 1.3, [1, 0.4]) +
				pen('M30.6 323.4 L30 316.6', 1.3, [1, 0.4])}
			fill={ink}
			stroke="none"
		/>
		<path d="M20 220 C29 223 33 234 36 256 L18 261 L17 242 Z" fill={ink} />
		<!-- earphone wire -->
		<path
			d={pen('M-14 212 C-18 226 -12 238 -10 250 C-9 258 -6 266 -3 278', 1.1, [0.8, 1, 1, 0.8])}
			fill={paper}
			stroke="none"
		/>
		<path
			d={pen('M-16.6 205 C-17.4 209 -16.6 213 -15 217', 1.1, [1, 1])}
			fill={ink}
			stroke="none"
		/>
		<!-- phone in the near hand -->
		<rect
			x="-7"
			y="252"
			width="16"
			height="28"
			rx="3"
			fill={paper}
			stroke-width="1.8"
			transform="rotate(6 1 266)"
		/>
		<rect
			x="0.6"
			y="255.6"
			width="5.4"
			height="6"
			rx="1.4"
			fill={ink}
			stroke="none"
			transform="rotate(6 1 266)"
		/>
		<path
			d="M-35 256 L-41 278 C-43 287 -38 292 -31 291 L-7 285 L-9 273 L-27 277 L-20 260"
			fill={paper}
		/>
		<g transform="translate(1.6 273) rotate(-9 -10 5)">{@render fingers()}</g>
		<path d="M-20 220 C-29 223 -33 234 -37 257 L-18 262 L-17 242 Z" fill={ink} />
		<path
			d={pen('M-17.6 238 C-17.4 246 -17.8 254 -18.4 262', 1.4, [0.3, 1, 1])}
			fill={paper}
			stroke="none"
		/>
		<path
			d={pen('M17.4 238 C17 246 17.4 254 18 260', 1.4, [0.3, 1, 1])}
			fill={paper}
			stroke="none"
		/>
		<g stroke="none" transform="translate(1 199) rotate(9) scale(1.12)">
			{@render head(youth)}
			<path d="M-15.4 1 a2 2 0 1 1 1.6 3 l0.6 5 h-1.8 z" fill={ink} />
		</g>
	</g>

	<!-- 4: an older man in a checked half-sleeve shirt, turned the other way -->
	<g transform="translate(398 0) scale(-1 1)">
		<!-- trousers, socks, shoes -->
		<path
			d="M-28 304 C-35 312 -38 322 -37 334 L-33 384 L-13 384 L-9 338 L-1 338 L2 384 L22 384 L32 334 C35 322 34 312 28 304 Z"
			fill={ink}
		/>
		<path d="M-28 384 h9 v6 h-9 z M7 384 h9 v6 h-9 z" fill={paper} stroke-width="1.6" />
		<path
			d="M-29 389 h11 c2 3 6 5 12 6.4 c3 0.8 3 4.6 0 4.6 h-23 z M6 389 h11 c2 3 6 5 12 6.4 c3 0.8 3 4.6 0 4.6 h-23 z"
			fill={ink}
		/>
		<g fill={paper} stroke="none">
			<path d={pen('M-33 326 C-29 318 -16 318 -11 325', 1.3, [0.3, 1, 0.3])} />
			<path d={pen('M3 325 C8 318 22 318 28 326', 1.3, [0.3, 1, 0.3])} />
			<path d={pen('M-24 340 C-24 352 -23 364 -23 374', 0.9)} />
		</g>
		<!-- shirt, with a bit of a stomach -->
		<path d={shirt} fill={paper} stroke="none" />
		<path d={shirt} fill="url(#ink-check)" />
		<!-- the far arm, holding the phone out -->
		<path d="M26 252 L30 272 C32 280 37 281 41 275 L47 262 L40 256 L35 262 L35 246" fill={paper} />
		<path d={farSleeve} fill={paper} stroke="none" />
		<path d={farSleeve} fill="url(#ink-check)" />
		<path d="M38 233 L44 232 L49 260 L43 261 Z" fill={ink} />
		<path
			d="M36 252 C39 249 45 249 49 251 L49.6 254.6 L45 255 L50 256 L49.6 259.6 L45 260 L48.6 261 L47 265 L38 262 Z"
			fill={paper}
			stroke-width="1.4"
		/>
		<!-- neck, collar, placket, pocket and pen -->
		<path d="M-10 213 L-6 224 L4 236 L10 224 L11 212 Z" fill={paper} stroke-width="1.6" />
		<path d="M-10 214 L-13 228 L-7 233 L-3 229 L4 237 Z" fill={paper} stroke-width="1.6" />
		<path d="M10 213 L4 237 L9 230 L15 233 L14 217 Z" fill={paper} stroke-width="1.6" />
		<path d={pen('M4 237 C5 260 4 286 5 312', 1.5, [0.9, 1, 1])} fill={ink} stroke="none" />
		<path d="M11 243 H23 L23 256 L17 258 L11 256 Z" fill={paper} stroke-width="1.5" />
		<path d="M14 236 V249" stroke-width="2.4" />
		<!-- the near arm, one finger at the screen -->
		<path
			d="M-37 257 L-41 274 C-42 283 -37 288 -30 287 L6 272 L2 261 L-26 271 L-21 260"
			fill={paper}
		/>
		<path
			d="M2 261 C6 257 12 255 16 254 L35 243.4 C38 242.2 39.4 245.8 37 247.4 L21 257 C24 258 24 261 21.6 262 C23 264.4 21.4 266.6 19 266.6 C19 269.4 16 271 13 270.6 L6 272"
			fill={paper}
			stroke-width="1.6"
		/>
		<path d={sleeve} fill={paper} stroke="none" />
		<path d={sleeve} fill="url(#ink-check)" />
		<g stroke="none" transform="translate(1 199) rotate(-5) scale(1.12)">
			{@render head(elder)}
		</g>
	</g>
</g>
