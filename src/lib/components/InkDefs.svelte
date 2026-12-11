<!--
  Shared pen-and-ink effects for the site's drawings, defined once in the layout and used by id.
    #ink-line      displaces strokes with low-frequency noise, so ruled shapes read as drawn by hand;
                   #ink-line-sm is the same, gentler, for small tiles
    #ink-hatch     diagonal hatching for mid tones; -fine for darker cloth, -wide for light shade
    #ink-cross     cross-hatching
    #ink-stipple   scattered dots for walls and floors
    #ink-perf      the punched holes of a steel waiting-room chair
    #ink-check     a shirt check
  Patterns draw in --ink-line; colour a shape with the page's spot colour first and hatch over it.
  Not display:none, which would stop some browsers from rendering patterns and filters.
-->
<svg class="ink-defs" width="0" height="0" aria-hidden="true" focusable="false">
	<defs>
		<filter id="ink-line" x="-4%" y="-4%" width="108%" height="108%">
			<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="11" result="n" />
			<feDisplacementMap
				in="SourceGraphic"
				in2="n"
				scale="1.7"
				xChannelSelector="R"
				yChannelSelector="G"
			/>
		</filter>
		<filter id="ink-line-sm" x="-4%" y="-4%" width="108%" height="108%">
			<feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4" result="n" />
			<feDisplacementMap
				in="SourceGraphic"
				in2="n"
				scale="1.1"
				xChannelSelector="R"
				yChannelSelector="G"
			/>
		</filter>
		<pattern
			id="ink-hatch"
			width="4.5"
			height="4.5"
			patternUnits="userSpaceOnUse"
			patternTransform="rotate(-40)"
		>
			<line x1="0.5" y1="0" x2="0.5" y2="4.5" stroke="var(--ink-line)" stroke-width="1.1" />
		</pattern>
		<pattern
			id="ink-hatch-fine"
			width="3"
			height="3"
			patternUnits="userSpaceOnUse"
			patternTransform="rotate(-40)"
		>
			<line x1="0.5" y1="0" x2="0.5" y2="3" stroke="var(--ink-line)" stroke-width="1" />
		</pattern>
		<pattern
			id="ink-hatch-wide"
			width="7"
			height="7"
			patternUnits="userSpaceOnUse"
			patternTransform="rotate(-40)"
		>
			<line x1="0.5" y1="0" x2="0.5" y2="7" stroke="var(--ink-line)" stroke-width="0.9" />
		</pattern>
		<pattern
			id="ink-cross"
			width="5"
			height="5"
			patternUnits="userSpaceOnUse"
			patternTransform="rotate(45)"
		>
			<line x1="0.5" y1="0" x2="0.5" y2="5" stroke="var(--ink-line)" stroke-width="0.9" />
			<line x1="0" y1="0.5" x2="5" y2="0.5" stroke="var(--ink-line)" stroke-width="0.9" />
		</pattern>
		<pattern id="ink-stipple" width="26" height="26" patternUnits="userSpaceOnUse">
			<g fill="var(--ink-line)">
				<circle cx="3" cy="4" r="0.8" />
				<circle cx="14" cy="2" r="0.6" />
				<circle cx="22" cy="9" r="0.8" />
				<circle cx="8" cy="12" r="0.6" />
				<circle cx="18" cy="16" r="0.7" />
				<circle cx="2" cy="20" r="0.6" />
				<circle cx="11" cy="23" r="0.8" />
				<circle cx="24" cy="22" r="0.6" />
			</g>
		</pattern>
		<pattern id="ink-perf" width="6" height="6" patternUnits="userSpaceOnUse">
			<circle cx="3" cy="3" r="1.15" fill="var(--ink-line)" />
		</pattern>
		<pattern id="ink-check" width="7" height="7" patternUnits="userSpaceOnUse">
			<path d="M0 0.5 H7 M0.5 0 V7" stroke="var(--ink-line)" stroke-width="0.7" opacity="0.7" />
		</pattern>
	</defs>
</svg>

<style>
	.ink-defs {
		position: absolute;
		width: 0;
		height: 0;
		overflow: hidden;
	}
</style>
