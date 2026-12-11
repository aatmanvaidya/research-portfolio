<script lang="ts">
	import ShieldCheck from '@lucide/svelte/icons/shield-check';
	let redacted = $state(true);
	let metadata = $state<number | null>(null);
	const examples = [
		{
			user: 'Example account',
			text: 'You have no right to speak about this.',
			flag: 'Targeted dismissive language'
		},
		{ user: 'Another account', text: 'I disagree with your argument.', flag: '' },
		{
			user: 'Example account',
			text: '[Abusive term omitted] — leave this platform.',
			flag: 'Abusive language'
		}
	];
</script>

<div class="demo">
	<div class="control">
		<p class="ui"><ShieldCheck class="icon" aria-hidden="true" /> User-controlled redaction</p>
		<div class="toggle" role="group" aria-label="Show or redact example feed">
			<button
				aria-pressed={!redacted}
				onclick={() => {
					redacted = false;
					metadata = null;
				}}
			>
				Original
			</button><button aria-pressed={redacted} onclick={() => (redacted = true)}>Redacted</button>
		</div>
	</div>
	<div class="feed" aria-live="polite">
		{#each examples as post, i}
			<article>
				<small class="ui">{post.user}</small>
				{#if redacted && post.flag}
					<button
						class="hidden-post"
						onclick={() => (metadata = metadata === i ? null : i)}
						aria-expanded={metadata === i}
					>
						<ShieldCheck class="icon" aria-hidden="true" /> Post redacted · {metadata === i
							? 'Hide'
							: 'View'} reason
					</button>
					{#if metadata === i}<p class="reason">{post.flag}</p>{/if}
				{:else}<p>{post.text}</p>{/if}
			</article>
		{/each}
	</div>
	<p class="fig-note">
		Simplified demonstration using invented examples. No real user content or model predictions;
		Uli’s actual controls and redaction depend on the installed extension and settings.
	</p>
</div>

<style>
	.demo {
		border-block: 1px solid var(--rule);
		padding: 0.9rem;
		max-width: 43rem;
		margin: auto;
	}
	.control {
		display: flex;
		flex-wrap: wrap;
		justify-content: space-between;
		align-items: center;
		gap: 0.5rem;
		margin-bottom: 0.6rem;
	}
	.control p {
		font-size: 0.9rem;
		font-weight: 750;
		display: flex;
		align-items: center;
		gap: 0.4rem;
		margin: 0;
	}
	.feed {
		background: var(--card);
		border: 1px solid var(--rule);
	}
	article {
		padding: 0.65rem 0.85rem;
		border-bottom: 1px solid var(--rule-2);
	}
	article:last-child {
		border-bottom: 0;
	}
	small {
		color: var(--ink-3);
		font-size: 0.8rem;
	}
	article p {
		margin: 0.25rem 0 0;
		font-size: 1rem;
	}
	.hidden-post {
		display: flex;
		align-items: center;
		gap: 0.4rem;
		color: var(--accent-text);
		background: var(--accent-soft);
		border: 1px solid var(--rule);
		padding: 0.55rem 0.7rem;
		margin-top: 0.35rem;
		text-align: left;
		border-radius: 3px;
		cursor: pointer;
		width: 100%;
		font: inherit;
		font-size: 0.9rem;
	}
	.reason {
		font-size: 0.85rem;
	}
</style>
