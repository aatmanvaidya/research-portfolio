<!-- Real ads open to everyone, and who Meta delivered them to. Sorted from most to least male. -->
<script lang="ts">
	import Img from '#lib/components/Img.svelte';
	import ads from '#lib/data/europe_ads.json';
	import europe from '#lib/data/europe.json';

	const country: Record<string, string> = {
		ES: 'Spain',
		DE: 'Germany',
		FR: 'France',
		GB: 'UK',
		RO: 'Romania',
		IT: 'Italy',
		DK: 'Denmark'
	};
	const users = europe.hist.EU.users_men;
	const kind = (a: (typeof ads)[number]) =>
		a.sports ? 'sports betting' : a.lottery ? 'bingo / lottery' : a.casino ? 'casino' : 'gambling';
</script>

<div class="wall">
	{#each ads as a, i (a.id)}
		<figure class="ad" class:women={a.male < 0.5} style:--tilt="{((i * 37) % 7) - 3}deg">
			<span
				class="tape"
				style="top:-0.6rem; left:50%; transform:translateX(-50%) rotate({(i % 3) - 1}deg)"
			></span>
			<div class="pic">
				<Img
					src="media/europe/{a.id}.webp"
					alt="Gambling ad by {a.page}, shown in {country[a.country] ?? a.country}"
					caption="{a.page}, {country[a.country] ??
						a.country}, {a.start}. Open to all genders and adult ages; reached {a.reach.toLocaleString(
						'en-GB'
					)} accounts, {Math.round(a.male * 100)}% of them men."
				/>
			</div>
			<figcaption>
				<span class="who ui">{a.page} · {country[a.country] ?? a.country}</span>
				<span class="meter" aria-hidden="true">
					<span class="fill" style:width="{a.male * 100}%"></span>
					<span class="users" style:left="{users * 100}%"></span>
				</span>
				<span class="stat"><b class="num">{Math.round(a.male * 100)}%</b> men</span>
				<span class="sub ui">
					{kind(a)} · {Math.round(a.young * 100)}% aged 18–24 · {a.reach.toLocaleString('en-GB')} reached
				</span>
			</figcaption>
		</figure>
	{/each}
</div>

<style>
	.wall {
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(11.5rem, 1fr));
		gap: 2rem 1.3rem;
		padding-top: 0.8rem;
	}
	.ad {
		position: relative;
		background: var(--card);
		padding: 0.5rem 0.5rem 0.6rem;
		box-shadow: var(--shadow);
		transform: rotate(var(--tilt));
		transition: transform 0.2s;
	}
	.ad:hover {
		transform: rotate(0) scale(1.03);
		z-index: 3;
	}
	.pic {
		aspect-ratio: 4 / 5;
		overflow: hidden;
		background: #1d1a17;
	}
	.pic :global(img) {
		width: 100%;
		height: 100%;
		object-fit: contain;
	}
	.pic :global(button) {
		height: 100%;
	}
	figcaption {
		display: grid;
		gap: 0.25rem;
		padding-top: 0.5rem;
	}
	.who {
		font-size: 0.82rem;
		font-weight: 600;
		color: var(--ink-2);
		white-space: nowrap;
		overflow: hidden;
		text-overflow: ellipsis;
	}
	.meter {
		position: relative;
		height: 0.55rem;
		background: color-mix(in oklab, var(--women) 30%, var(--card));
		border-radius: 1px;
	}
	.fill {
		position: absolute;
		inset: 0 auto 0 0;
		background: var(--men);
	}
	.users {
		position: absolute;
		top: -3px;
		bottom: -3px;
		border-left: 1.5px dashed var(--ink);
	}
	.stat {
		font-family: var(--f-ui);
		font-size: 1rem;
		color: var(--men);
	}
	.women .stat {
		color: var(--women);
	}
	.stat .num {
		font-size: 1.7rem;
		font-weight: 500;
	}
	.sub {
		font-size: 0.8rem;
		line-height: 1.2;
		color: var(--ink-3);
	}
</style>
