<!-- Frames from CNN broadcasts, filterable by whether the odds sit in an ad or in the news itself. -->
<script lang="ts">
	import Img from '#lib/components/Img.svelte';
	import frames from '#lib/data/tv_frames.json';

	type Ctx = 'all' | 'editorial' | 'commercial' | 'network_promo';
	let filter = $state<Ctx>('all');
	const label: Record<string, string> = {
		editorial: 'News graphic',
		commercial: 'Ad',
		network_promo: 'Sponsored segment'
	};
	const shown = $derived(frames.filter((f) => filter === 'all' || f.context === filter));
	const date = (d: string) =>
		new Date(d + 'T12:00:00').toLocaleDateString('en-GB', {
			day: 'numeric',
			month: 'short',
			year: 'numeric'
		});
	const clock = (s: number) => {
		const h = Math.floor(s / 3600);
		const mm = Math.floor((s % 3600) / 60);
		return `${h ? h + ':' : ''}${String(mm).padStart(h ? 2 : 1, '0')}:${String(s % 60).padStart(2, '0')}`;
	};
</script>

<div class="controls">
	<div class="toggle" role="group" aria-label="Filter frames">
		<button aria-pressed={filter === 'all'} onclick={() => (filter = 'all')}>
			All {frames.length}
		</button>
		<button aria-pressed={filter === 'editorial'} onclick={() => (filter = 'editorial')}>
			In the news
		</button>
		<button aria-pressed={filter === 'commercial'} onclick={() => (filter = 'commercial')}>
			Advertisements
		</button>
		<button aria-pressed={filter === 'network_promo'} onclick={() => (filter = 'network_promo')}>
			Sponsored segments
		</button>
	</div>
</div>

<ol class="wall">
	{#each shown as f (f.id)}
		<li class="frame {f.context}">
			<div class="screen">
				<Img
					src="media/tv/{f.id}.webp"
					alt="CNN, {f.show}, {date(f.date)}: {f.text.slice(0, 140)}"
					caption="{f.show}, {date(f.date)}, {clock(
						f.seconds
					)} into the broadcast. On screen: “{f.text.slice(0, 220)}{f.text.length > 220
						? '…'
						: ''}” CNN via the Internet Archive TV News Archive."
				/>
			</div>
			<div class="meta ui">
				<span class="ctx">{label[f.context] ?? f.context}</span>
				<span class="d">{date(f.date)}</span>
				<span class="show">{f.show}</span>
			</div>
		</li>
	{/each}
</ol>
<p class="fig-note">
	Frames: CNN, via the Internet Archive TV News Archive. Sampled every 30 seconds; click to enlarge
	and read the on-screen text.
</p>

<style>
	.controls {
		margin-bottom: 1rem;
	}
	.wall {
		list-style: none;
		margin: 0;
		padding: 0;
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(14.5rem, 1fr));
		gap: 1.2rem;
	}
	.frame {
		background: #14171c;
		border-radius: 14px;
		padding: 0.55rem 0.55rem 0.5rem;
		box-shadow:
			inset 0 0 0 2px #2c3138,
			var(--shadow);
	}
	.screen {
		border-radius: 9px;
		overflow: hidden;
		aspect-ratio: 16 / 9;
		background: #000;
	}
	.screen :global(img) {
		width: 100%;
		height: 100%;
		object-fit: cover;
	}
	.meta {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		gap: 0.1rem 0.6rem;
		padding: 0.45rem 0.2rem 0;
		color: #e6e8eb;
		font-size: 0.85rem;
		line-height: 1.2;
	}
	.ctx {
		font-weight: 700;
		font-size: 0.72rem;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		padding: 0.15rem 0.4rem 0.05rem;
		border-radius: 999px;
		background: var(--hot);
		color: #fff;
	}
	.commercial .ctx,
	.network_promo .ctx {
		background: var(--warm);
		color: var(--ink);
	}
	.show {
		flex-basis: 100%;
		color: #a5acb6;
	}
</style>
