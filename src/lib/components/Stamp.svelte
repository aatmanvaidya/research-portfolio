<!-- A small status badge: venue status, award, licence. (Named Stamp from the first design.) -->
<script lang="ts">
	import type { Snippet } from 'svelte';
	import Award from '@lucide/svelte/icons/award';

	let {
		children,
		tone = 'accent',
		size = 'md',
		icon
	}: {
		children: Snippet;
		tilt?: number;
		tone?: 'accent' | 'ink' | 'neel' | 'mehendi' | 'award';
		size?: 'sm' | 'md' | 'lg';
		icon?: 'award';
	} = $props();
</script>

<span class="badge {tone} {size}">
	{#if icon === 'award' || tone === 'award'}<Award class="icon" aria-hidden="true" />{/if}
	{@render children()}
</span>

<style>
	.badge {
		--c: var(--accent-text);
		display: inline-flex;
		align-items: center;
		gap: 0.35em;
		font-family: var(--f-ui);
		font-weight: 650;
		font-size: 0.78rem;
		line-height: 1;
		letter-spacing: 0.01em;
		color: var(--c);
		background: color-mix(in oklab, var(--c) 9%, white);
		border-radius: 999px;
		padding: 0.38em 0.7em 0.36em;
		white-space: nowrap;
	}
	.sm {
		font-size: 0.72rem;
	}
	.lg {
		font-size: 0.9rem;
	}
	.ink {
		--c: var(--ink-2);
	}
	.neel {
		--c: var(--cool);
	}
	.mehendi {
		--c: var(--good);
	}
	.award {
		--c: #8a5a00;
		background: #fff3d1;
	}
</style>
