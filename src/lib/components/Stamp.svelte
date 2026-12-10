<!-- A rubber stamp: double border, slight tilt, uneven ink. -->
<script lang="ts">
	import type { Snippet } from 'svelte';

	let {
		children,
		tilt = -4,
		tone = 'accent',
		size = 'md'
	}: {
		children: Snippet;
		tilt?: number;
		tone?: 'accent' | 'ink' | 'neel' | 'mehendi';
		size?: 'sm' | 'md' | 'lg';
	} = $props();
</script>

<span class="stamp {tone} {size}" style:--tilt="{tilt}deg"><span>{@render children()}</span></span>

<style>
	.stamp {
		--c: var(--accent);
		display: inline-block;
		transform: rotate(var(--tilt));
		color: var(--c);
		border: 2.5px solid currentColor;
		border-radius: 4px;
		padding: 2px;
		filter: url(#stamp-ink);
		font-family: var(--f-ui);
		font-weight: 700;
		text-transform: uppercase;
		letter-spacing: 0.12em;
		line-height: 1;
		white-space: nowrap;
		mix-blend-mode: multiply;
	}
	.stamp > span {
		display: block;
		border: 1px solid currentColor;
		border-radius: 2px;
		padding: 0.42em 0.6em 0.3em;
	}
	.sm {
		font-size: 0.7rem;
		border-width: 2px;
	}
	.md {
		font-size: 0.85rem;
	}
	.lg {
		font-size: 1.15rem;
		border-width: 3px;
	}
	.ink {
		--c: var(--ink);
	}
	.neel {
		--c: var(--neel);
	}
	.mehendi {
		--c: var(--mehendi);
	}
</style>
