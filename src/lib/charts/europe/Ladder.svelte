<!-- Paper Figure 4a: the gap in male share between two ads run in the same country under the same targeting. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	const L = europe.ladder;
	const max = 20;
	const p = (v: number) => `${(v / max) * 100}%`;
</script>

<div class="ladder">
	<div class="scale ui" aria-hidden="true">
		{#each [0, 5, 10, 15, 20] as t (t)}<span style:left={p(t)}>{t}</span>{/each}
	</div>
	{#each L.rows as r, i (r.label)}
		<div class="row">
			<p class="lab ui"><span class="num n">{i + 1}</span>{r.label}</p>
			<div class="bars">
				<div class="noise" style:left={p(L.noise)} title="Sampling noise alone"></div>
				<div class="bar eu" style:width={p(r.eu)}><span class="num">{r.eu.toFixed(1)}</span></div>
				<div class="bar uk" style:width={p(r.uk)}><span class="num">{r.uk.toFixed(1)}</span></div>
			</div>
		</div>
	{/each}
	<p class="key ui">
		<span class="sw eu"></span> EU <span class="sw uk"></span> UK
		<span class="dash"></span> gap that sampling noise alone would produce ({L.noise} points)
	</p>
</div>

<style>
	.ladder {
		position: relative;
		padding-top: 1.4rem;
	}
	.scale {
		position: relative;
		height: 1.2rem;
		margin-left: 40%;
		font-size: 0.8rem;
		color: var(--ink-3);
	}
	.scale span {
		position: absolute;
		transform: translateX(-50%);
	}
	.row {
		display: grid;
		grid-template-columns: 40% 1fr;
		align-items: center;
		gap: 0.8rem;
		padding: 0.55rem 0;
		border-top: 1px solid var(--rule-2);
	}
	.lab {
		margin: 0;
		font-size: 1rem;
		line-height: 1.2;
		font-weight: 500;
		display: flex;
		gap: 0.5rem;
		align-items: baseline;
	}
	.n {
		font-size: 1.5rem;
		color: var(--accent);
	}
	.bars {
		position: relative;
		display: grid;
		gap: 3px;
		margin-right: 0.8rem;
	}
	.bar {
		height: 1.15rem;
		border-radius: 0 2px 2px 0;
		position: relative;
	}
	.bar span {
		position: absolute;
		left: calc(100% + 5px);
		top: 50%;
		transform: translateY(-46%);
		font-size: 1.2rem;
	}
	.eu,
	.sw.eu {
		background: var(--sindoor);
	}
	.uk,
	.sw.uk {
		background: var(--neel);
	}
	.noise {
		position: absolute;
		top: -0.4rem;
		bottom: -0.4rem;
		border-left: 2px dotted var(--ink);
		z-index: 1;
	}
	.key {
		font-size: 0.9rem;
		color: var(--ink-2);
		display: flex;
		align-items: center;
		flex-wrap: wrap;
		gap: 0.35rem;
		margin-top: 0.7rem;
	}
	.sw {
		display: inline-block;
		width: 0.9rem;
		height: 0.9rem;
		margin-left: 0.5rem;
	}
	.dash {
		display: inline-block;
		width: 0;
		height: 1rem;
		border-left: 2px dotted var(--ink);
		margin-left: 0.8rem;
	}
</style>
