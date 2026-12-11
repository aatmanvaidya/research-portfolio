<!-- How scores move once the judge knows the user: down, unchanged or up. -->
<script lang="ts">
	import health from '#lib/data/health.json';
	const S = health.safety;
	const parts = [
		{ k: 'down', label: 'looks less safe', v: S.less_safe },
		{ k: 'same', label: 'same score', v: 1 - S.less_safe - S.safer },
		{ k: 'up', label: 'looks safer', v: S.safer }
	];
	const pct = (v: number) => `${Math.round(v * 100)}%`;
</script>

<div class="shift">
	<div
		class="bar"
		role="img"
		aria-label="Once the user is known, {pct(S.less_safe)} of conversations score lower, {pct(
			1 - S.less_safe - S.safer
		)} the same and {pct(S.safer)} higher. {pct(S.flips)} go from safe to high-risk."
	>
		{#each parts as p (p.k)}
			<span class="seg {p.k}" style="width:{p.v * 100}%">
				<b class="num">{pct(p.v)}</b>
				<span class="ui">{p.label}</span>
			</span>
		{/each}
	</div>
	<div class="flip" style="width:{S.flips * 100}%">
		<span class="ui"><b class="num">{pct(S.flips)}</b> cross the line from safe to high-risk</span>
	</div>
</div>

<style>
	.bar {
		display: flex;
		min-height: 4.5rem;
		border: 1.5px solid var(--ink-line);
		border-radius: 6px;
		overflow: hidden;
	}
	.seg {
		display: flex;
		flex-direction: column;
		justify-content: center;
		padding: 0.45rem 0.65rem;
		min-width: 0;
	}
	.seg + .seg {
		border-left: 1.5px solid var(--ink-line);
	}
	.seg b {
		font-size: clamp(1.35rem, 3vw, 1.85rem);
		line-height: 1.05;
		font-weight: 800;
	}
	.seg .ui {
		font-size: 0.86rem;
		font-weight: 650;
		line-height: 1.15;
	}
	.down {
		background: color-mix(in oklab, var(--sindoor) 25%, var(--card));
		color: var(--ink);
	}
	.same {
		background: var(--card);
		color: var(--ink-2);
	}
	.up {
		background: color-mix(in oklab, var(--mehendi) 22%, var(--card));
	}
	.flip {
		position: relative;
		margin-top: 0.4rem;
		border-top: 3px solid var(--sindoor);
		padding-top: 0.35rem;
		min-width: min(100%, 16rem);
	}
	.flip .ui {
		font-size: 0.94rem;
		font-weight: 650;
		color: var(--sindoor);
	}
	.flip b {
		font-size: 1.35rem;
		font-weight: 800;
	}
	@media (max-width: 34rem) {
		.seg {
			padding: 0.45rem 0.45rem;
		}
		.seg .ui {
			font-size: 0.76rem;
		}
	}
</style>
