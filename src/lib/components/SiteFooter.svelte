<script lang="ts">
	import { link } from '#lib/paths.ts';
	import { person } from '#lib/site.ts';
	import Stitch from './Stitch.svelte';
</script>

<footer class="site no-print">
	<Stitch colors={['var(--sindoor)', 'var(--neel)']} />
	<div class="cols">
		<div>
			<p class="display name"><a href={link('/')}>{person.name}</a></p>
			<p class="ui muted">
				MA Computational Linguistics, University of Tübingen. Research assistant at MPI-SWS.
				Applying to PhD programmes for 2027.
			</p>
		</div>
		<div class="ui links">
			<a href="mailto:{person.email}">{person.email}</a>
			<a href={person.links.cv}>CV</a>
			<a href={person.links.scholar}>Google Scholar</a>
			<a href={person.links.github}>GitHub</a>
			<a href={person.links.home}>Homepage</a>
		</div>
	</div>
	<p class="ui fine">
		Built with SvelteKit. Typefaces from the Indian Type Foundry and friends: Rozha One, Martel,
		Khand, Teko and Kalam. Ads, posts and broadcast frames are shown for research commentary;
		private individuals’ names and numbers are withheld.
	</p>
</footer>

<style>
	footer {
		padding: 0 clamp(1.25rem, 4vw, 2.5rem) 2.5rem;
		margin-top: 5rem;
	}
	.cols {
		display: flex;
		flex-wrap: wrap;
		justify-content: space-between;
		gap: 1.5rem 3rem;
	}
	.name {
		font-size: 1.6rem;
		margin: 0 0 0.3rem;
	}
	.name a {
		text-decoration: none;
	}
	.cols p.ui {
		max-width: 34rem;
		font-size: 1rem;
		line-height: 1.4;
	}
	.links {
		display: flex;
		flex-direction: column;
		gap: 0.25rem;
		font-size: 1.02rem;
		font-weight: 500;
	}
	.fine {
		margin-top: 2rem;
		font-size: 0.85rem;
		line-height: 1.45;
		color: var(--ink-3);
		max-width: 52rem;
	}
</style>
