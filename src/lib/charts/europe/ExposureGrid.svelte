<!-- Paper Figure 2: delivered share divided by user share, for each sex and age band. -->
<script lang="ts">
	import europe from '#lib/data/europe.json';

	let region = $state<'EU' | 'UK'>('EU');
	let set = $state<'all ads' | 'broadly targeted ads'>('all ads');
	const ages = ['18-24', '25-34', '35-44', '45-54', '55-64', '65+'];
	const sexes = [
		{ k: 'male', label: 'Men' },
		{ k: 'female', label: 'Women' }
	];
	const cell = (sex: string, age: string) =>
		europe.exposure.find(
			(e) => e.region === region && e.ads === set && e.sex === sex && e.age === age
		)!;
	const tint = (r: number) =>
		r >= 1
			? `color-mix(in oklab, var(--sindoor) ${Math.min(90, (r - 1) * 95 + 8)}%, var(--card))`
			: `color-mix(in oklab, var(--ink-3) ${Math.min(40, (1 - r) * 45)}%, var(--card))`;
</script>

<div class="controls">
	<div class="toggle" role="group" aria-label="Region">
		{#each ['EU', 'UK'] as const as r (r)}
			<button aria-pressed={region === r} onclick={() => (region = r)}>{r}</button>
		{/each}
	</div>
	<div class="toggle" role="group" aria-label="Which ads">
		<button aria-pressed={set === 'all ads'} onclick={() => (set = 'all ads')}>All ads</button>
		<button
			aria-pressed={set === 'broadly targeted ads'}
			onclick={() => (set = 'broadly targeted ads')}
		>
			Open-targeted only
		</button>
	</div>
</div>

<table class="grid">
	<caption class="sr-only">Reach relative to platform users, {region}, {set}</caption>
	<thead>
		<tr>
			<th></th>
			{#each ages as a (a)}<th scope="col">{a.replace('-', '–')}</th>{/each}
		</tr>
	</thead>
	<tbody>
		{#each sexes as s (s.k)}
			<tr>
				<th scope="row" class={s.k}>{s.label}</th>
				{#each ages as a (a)}
					{@const c = cell(s.k, a)}
					<td style:background={tint(c.ratio)} title="95% interval {c.lo}–{c.hi}">
						<span class="num">{c.ratio.toFixed(2)}</span><span class="x">×</span>
					</td>
				{/each}
			</tr>
		{/each}
	</tbody>
</table>
<p class="legend ui">
	<span class="sw" style:background="color-mix(in oklab, var(--ink-3) 30%, var(--card))"></span>
	fewer than their share of users
	<span class="sw" style:background="var(--card)"></span> in proportion (1.0×)
	<span class="sw" style:background="color-mix(in oklab, var(--sindoor) 70%, var(--card))"></span> more
	than their share
</p>

<style>
	.controls {
		display: flex;
		flex-wrap: wrap;
		gap: 0.6rem;
		margin-bottom: 0.8rem;
	}
	.grid {
		width: 100%;
		border-collapse: separate;
		border-spacing: 4px;
		font-family: var(--f-ui);
	}
	th {
		font-weight: 600;
		font-size: 0.9rem;
		color: var(--ink-2);
		text-align: center;
	}
	th[scope='row'] {
		text-align: right;
		padding-right: 0.5rem;
		font-size: 1rem;
	}
	th.male {
		color: var(--men);
	}
	th.female {
		color: var(--women);
	}
	td {
		text-align: center;
		padding: 0.7rem 0.2rem 0.45rem;
		border: 1px solid var(--rule);
		border-radius: 6px;
		transition: background 0.4s;
	}

	td .num {
		font-size: clamp(1.35rem, 2.6vw, 1.9rem);
	}
	.x {
		font-size: 0.9rem;
		margin-left: 1px;
	}
	.legend {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.35rem 0.6rem;
		font-size: 0.88rem;
		color: var(--ink-2);
		margin-top: 0.6rem;
	}
	.sw {
		display: inline-block;
		width: 1.1rem;
		height: 0.8rem;
		border: 1px solid var(--rule);
		margin-left: 0.4rem;
	}
	@media (max-width: 34rem) {
		.grid {
			border-spacing: 2px;
		}
		th {
			font-size: 0.68rem;
		}
		th[scope='row'] {
			font-size: 0.78rem;
			padding-right: 0.2rem;
		}
		td {
			padding: 0.5rem 0 0.35rem;
		}
		td .num {
			font-size: 0.92rem;
		}
		.x {
			display: none;
		}
	}
</style>
