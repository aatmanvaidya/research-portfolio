<!--
	UK gambling-ad exposure against problem gambling, by sex and age. Each side is a population
	pyramid: the solid bar is the group's share of exposures, the outline its share of adults. The badge
	is the group's rate of problem gambling (PGSI 8+, Gambling Survey for Great Britain 2025).
-->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	const P = europe.pgsi;
	const ages = ['18-24', '25-34', '35-44', '45-54', '55-64', '65+'];
	const get = (sex: string, age: string) => P.groups.find((g) => g.sex === sex && g.age === age)!;
	const max = 0.25;
	const pct = (v: number, d = 0) => `${(v * 100).toFixed(d)}%`;
	const heat = (rate: number) =>
		`color-mix(in oklab, var(--hot) ${Math.round(10 + (rate / 6.3) * 80)}%, white)`;
	const dark = (rate: number) => rate > 3;

	const idx = P.index;
	const lo = 0.8;
	const hi = 2.2;
	const ix = (v: number) => `${((v - lo) / (hi - lo)) * 100}%`;
</script>

<div class="pyr">
	<div class="head ui">
		<span class="m">Men</span>
		<span class="mid">Age</span>
		<span class="w">Women</span>
	</div>
	{#each ages as age (age)}
		{@const m = get('Men', age)}
		{@const f = get('Women', age)}
		<div class="row">
			<div class="side left">
				<span class="val ui">{pct(m.exposures)}</span>
				<span class="track">
					<span class="adults" style:width="{(m.adults / max) * 100}%"></span>
					<span class="exp men" style:width="{(m.exposures / max) * 100}%"></span>
				</span>
				<span class="rate ui" class:dark={dark(m.pgsi8)} style:background={heat(m.pgsi8)}>
					{m.pgsi8.toFixed(1)}%
				</span>
			</div>
			<span class="age ui">{age.replace('-', '–')}</span>
			<div class="side right">
				<span class="rate ui" class:dark={dark(f.pgsi8)} style:background={heat(f.pgsi8)}>
					{f.pgsi8.toFixed(1)}%
				</span>
				<span class="track">
					<span class="adults" style:width="{(f.adults / max) * 100}%"></span>
					<span class="exp women" style:width="{(f.exposures / max) * 100}%"></span>
				</span>
				<span class="val ui">{pct(f.exposures)}</span>
			</div>
		</div>
	{/each}
	<p class="key ui">
		<span><i class="k-exp"></i>share of UK gambling-ad exposures</span>
		<span><i class="k-ad"></i>share of UK adults</span>
		<span>
			<i class="k-rate"></i>problem-gambling rate (PGSI 8+); {P.adult_rate}% across all adults
		</span>
	</p>
</div>

<div class="index">
	<p class="fig-title">How much exposure lands on higher-risk groups</p>
	<p class="fig-sub">
		Harm Alignment Index: exposure shares weighted by each group’s problem-gambling rate, divided by
		the same for the adult population. 1.0 is parity; bars are 95% intervals.
	</p>
	<div class="ix">
		<div class="ix-axis ui" aria-hidden="true">
			{#each [1, 1.5, 2] as t (t)}<span style:left={ix(t)}>{t.toFixed(1)}×</span>{/each}
		</div>
		{#each idx as r (r.label)}
			<div class="ix-row">
				<span class="ix-l ui">{r.label}</span>
				<span class="ix-track">
					<span class="par" style:left={ix(1)}></span>
					<span class="ci" style:left={ix(r.lo)} style:width="calc({ix(r.hi)} - {ix(r.lo)})"></span>
					<span class="pt" style:left={ix(r.value)}></span>
					<span class="pv ui" style:left={ix(r.hi)}>{r.value.toFixed(2)}</span>
				</span>
			</div>
		{/each}
	</div>
</div>

<style>
	.pyr {
		max-width: 46rem;
	}
	.head,
	.row {
		display: grid;
		grid-template-columns: minmax(0, 1fr) 3.4rem minmax(0, 1fr);
		align-items: center;
	}
	.head {
		font-size: 0.8rem;
		font-weight: 800;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		margin-bottom: 0.3rem;
	}
	.head .m {
		text-align: right;
		color: var(--men);
		padding-right: 2.9rem;
	}
	.head .w {
		color: var(--women);
		padding-left: 2.9rem;
	}
	.head .mid,
	.age {
		text-align: center;
		color: var(--ink-3);
	}
	.age {
		font-size: 0.85rem;
		font-weight: 700;
		color: var(--ink-2);
	}
	.row {
		padding: 0.22rem 0;
	}
	.side {
		display: flex;
		align-items: center;
		gap: 0.4rem;
	}
	.left {
		flex-direction: row;
	}
	.track {
		position: relative;
		flex: 1 1 auto;
		height: 1.5rem;
	}
	.left .track span {
		right: 0;
	}
	.right .track span {
		left: 0;
	}
	.adults,
	.exp {
		position: absolute;
		top: 0;
		height: 100%;
		border-radius: 2px;
	}
	.adults {
		border: 1.5px dashed var(--ink-3);
		box-sizing: border-box;
		z-index: 1;
	}
	.exp {
		top: 0.2rem;
		height: calc(100% - 0.4rem);
		opacity: 0.9;
	}
	.exp.men {
		background: var(--men);
	}
	.exp.women {
		background: var(--women);
	}
	.val {
		width: 2.6rem;
		font-size: 0.82rem;
		font-weight: 700;
		font-variant-numeric: tabular-nums;
	}
	.left .val {
		text-align: right;
	}
	.rate {
		flex: 0 0 auto;
		width: 2.6rem;
		text-align: center;
		font-size: 0.75rem;
		font-weight: 800;
		border-radius: 999px;
		padding: 0.2em 0;
		color: var(--ink);
	}
	.rate.dark {
		color: white;
	}
	.key {
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 1.1rem;
		font-size: 0.8rem;
		color: var(--ink-2);
		margin: 0.7rem 0 0;
	}
	.key i {
		display: inline-block;
		width: 0.9rem;
		height: 0.65rem;
		margin-right: 0.35em;
		vertical-align: -0.02em;
		border-radius: 2px;
	}
	.k-exp {
		background: linear-gradient(90deg, var(--men) 50%, var(--women) 50%);
	}
	.k-ad {
		border: 1.5px dashed var(--ink-3);
	}
	.k-rate {
		background: var(--hot);
		border-radius: 999px !important;
	}

	.index {
		margin-top: 2rem;
	}
	.ix {
		position: relative;
		padding-top: 1.2rem;
	}
	.ix-axis {
		position: relative;
		height: 1rem;
		margin-left: 42%;
		font-size: 0.75rem;
		color: var(--ink-3);
	}
	.ix-axis span {
		position: absolute;
		transform: translateX(-50%);
	}
	.ix-row {
		display: grid;
		grid-template-columns: 42% 1fr;
		align-items: center;
		padding: 0.3rem 0;
		border-top: 1px solid var(--rule-2);
	}
	.ix-l {
		font-size: 0.88rem;
		padding-right: 0.8rem;
	}
	.ix-track {
		position: relative;
		height: 1.5rem;
		margin-right: 2.5rem;
	}
	.par {
		position: absolute;
		top: -0.4rem;
		bottom: -0.4rem;
		border-left: 1.5px dashed var(--ink-3);
	}
	.ci {
		position: absolute;
		top: 50%;
		height: 4px;
		margin-top: -2px;
		background: color-mix(in oklab, var(--hot) 35%, white);
		border-radius: 2px;
	}
	.pt {
		position: absolute;
		top: 50%;
		width: 0.8rem;
		height: 0.8rem;
		margin: -0.4rem 0 0 -0.4rem;
		border-radius: 50%;
		background: var(--hot);
		border: 2px solid white;
	}
	.pv {
		position: absolute;
		top: 50%;
		transform: translate(0.4rem, -50%);
		font-size: 0.8rem;
		font-weight: 800;
	}
</style>
