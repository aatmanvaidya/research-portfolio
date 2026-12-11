<!-- A section divider: a thin rule with an optional label. (Named Stitch from the first design.) -->
<script lang="ts">
	let { label = '' }: { colors?: string[]; label?: string } = $props();
</script>

<div class="divider" role="separator" aria-label={label || undefined}>
	{#if label}<span class="ui">{label}</span>{/if}
</div>

<style>
	.divider {
		display: flex;
		align-items: center;
		gap: 0.9rem;
		margin: 2.75rem 0 1.5rem;
	}
	.divider::after {
		content: '';
		flex: 1 1 0;
		min-width: 0;
		border-top: 1px solid var(--rule);
	}
	span {
		font-weight: 750;
		font-size: 0.78rem;
		letter-spacing: 0.1em;
		text-transform: uppercase;
		color: var(--ink-3);
		white-space: nowrap;
	}
</style>
