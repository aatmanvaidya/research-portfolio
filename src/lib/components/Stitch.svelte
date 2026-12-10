<!-- A kantha running stitch: two rows of dashes in thread colours, the way old saris are quilted. -->
<script lang="ts">
	let {
		colors = ['var(--accent)', 'var(--ink-3)'],
		label = ''
	}: { colors?: string[]; label?: string } = $props();
</script>

<div class="stitch" role="separator" aria-label={label || undefined}>
	<svg viewBox="0 0 600 14" preserveAspectRatio="none" aria-hidden="true">
		<path d="M0 5 Q 150 3 300 5 T 600 5" stroke={colors[0]} />
		<path d="M0 10 Q 150 12 300 10 T 600 10" stroke={colors[1]} class="b" />
	</svg>
	{#if label}<span class="ui">{label}</span>{/if}
</div>

<style>
	.stitch {
		display: flex;
		align-items: center;
		gap: 1rem;
		margin: 3.5rem 0;
	}
	svg {
		flex: 1 1 0;
		min-width: 0;
		height: 14px;
		overflow: visible;
	}
	path {
		fill: none;
		stroke-width: 2.2;
		stroke-linecap: round;
		stroke-dasharray: 9 7;
	}
	path.b {
		stroke-dashoffset: 8;
		stroke-width: 1.6;
	}
	span {
		font-weight: 600;
		font-size: 0.8rem;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-3);
		white-space: nowrap;
	}
</style>
