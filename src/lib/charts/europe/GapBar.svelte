<!-- Where the male excess comes from: disclosed gender targeting vs. delivery inside open settings. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	let region = $state<'eu' | 'uk'>('eu');
	const d = $derived(europe.decomposition[region]);
	const total = $derived(region === 'eu' ? 73.3 : 67.2);
	const users = $derived(total - d.excess);
	const lo = 0;
	const hi = 100;
	const p = (v: number) => `${((v - lo) / (hi - lo)) * 100}%`;
</script>

<div class="toggle" role="group" aria-label="Region">
	<button aria-pressed={region === 'eu'} onclick={() => (region = 'eu')}>EU</button>
	<button aria-pressed={region === 'uk'} onclick={() => (region = 'uk')}>UK</button>
</div>

<div class="gap">
	<div class="track">
		<div class="seg users" style:left="0" style:width={p(users)}>
			<span>users {users.toFixed(1)}% men</span>
		</div>
		<div class="seg tgt" style:left={p(users)} style:width="{d.targeting}%"></div>
		<div class="seg open" style:left={p(users + d.targeting)} style:width="{d.open}%"></div>
		<div class="mark" style:left={p(total)}><span class="num">{total.toFixed(1)}%</span></div>
	</div>
	<div class="keys ui">
		<p>
			<span class="sw tgt"></span><span>
				<b>{d.targeting} points</b> come from advertisers choosing to target men
			</span>
		</p>
		<p>
			<span class="sw open"></span><span>
				<b>{d.open.toFixed(1)} points</b> appear inside settings open to everyone: delivery, the creative,
				and audiences the library does not disclose
			</span>
		</p>
	</div>
</div>

<style>
	.gap {
		margin-top: 2.6rem;
	}
	.track {
		position: relative;
		height: 3.2rem;
		background: var(--card);
		border: 1.5px solid var(--ink);
		border-radius: 2px;
	}
	.seg {
		position: absolute;
		top: 0;
		bottom: 0;
		transition:
			left 0.5s,
			width 0.5s;
	}
	.users {
		background: repeating-linear-gradient(-45deg, var(--paper-2) 0 6px, var(--card) 6px 12px);
		border-right: 1.5px dashed var(--ink);
		display: flex;
		align-items: center;
		padding: 0 0.45rem 0 0.65rem;
		font-family: var(--f-ui);
		font-size: clamp(0.76rem, 2.3vw, 0.95rem);
		font-weight: 600;
		color: var(--ink-2);
		white-space: nowrap;
	}
	.tgt,
	.sw.tgt {
		background: var(--marigold);
	}
	.open,
	.sw.open {
		background: var(--neel);
	}
	.mark {
		position: absolute;
		top: -2.2rem;
		transform: translateX(-50%);
		transition: left 0.5s;
		color: var(--neel);
	}
	.mark .num {
		font-size: 1.9rem;
	}
	.keys {
		margin-top: 0.9rem;
		font-size: 1rem;
		line-height: 1.35;
	}
	.keys p {
		margin: 0 0 0.4rem;
		display: flex;
		gap: 0.6rem;
		align-items: baseline;
	}
	.sw {
		flex: none;
		display: inline-block;
		width: 0.95rem;
		height: 0.95rem;
		border-radius: 2px;
		transform: translateY(2px);
	}
</style>
