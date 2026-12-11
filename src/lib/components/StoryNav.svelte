<script lang="ts">
	import ArrowLeft from '@lucide/svelte/icons/arrow-left';
	import { link } from '#lib/paths.ts';
	let { items }: { items: { href: string; label: string }[] } = $props();
	let current = $state('');
	let progress = $state(0);
	$effect(() => {
		const anchors = items.map((i) => document.getElementById(i.href.slice(1)));
		let raf = 0;
		const update = () => {
			const height = document.documentElement.scrollHeight - window.innerHeight;
			progress = height > 0 ? Math.min(100, Math.max(0, (window.scrollY / height) * 100)) : 0;
			let active = '';
			anchors.forEach((el, i) => {
				if (el && el.getBoundingClientRect().top <= 125) active = items[i].href;
			});
			current = active;
		};
		const schedule = () => {
			cancelAnimationFrame(raf);
			raf = requestAnimationFrame(update);
		};
		update();
		window.addEventListener('scroll', schedule, { passive: true });
		window.addEventListener('resize', schedule);
		return () => {
			window.removeEventListener('scroll', schedule);
			window.removeEventListener('resize', schedule);
			cancelAnimationFrame(raf);
		};
	});
</script>

<nav class="reading-nav ui no-print" aria-label="On this page">
	<div class="inner">
		<a class="all" href={link('/')}><ArrowLeft class="icon" aria-hidden="true" /> All projects</a>
		<div class="chapters">
			{#each items as item (item.href)}
				<a
					href={item.href}
					class:active={current === item.href}
					aria-current={current === item.href ? 'location' : undefined}
				>
					{item.label}
				</a>
			{/each}
		</div>
	</div>
	<div class="progress" aria-hidden="true"><i style:width={progress + '%'}></i></div>
</nav>

<style>
	.reading-nav {
		position: sticky;
		top: 0;
		z-index: 12;
		background: var(--bg);
		border-block: 1px solid var(--rule);
		margin: 0 auto 1.4rem;
	}
	.inner {
		max-width: var(--site-max);
		margin: 0 auto;
		padding: 0.25rem var(--site-gutter);
		display: flex;
		align-items: center;
		gap: 1rem;
		min-width: 0;
	}
	a {
		font-size: 0.83rem;
		line-height: 1.2;
		text-decoration: none;
		font-weight: 650;
		white-space: nowrap;
		display: inline-flex;
		align-items: center;
		gap: 0.3rem;
		padding: 0.55rem 0.25rem;
	}
	.all {
		color: var(--accent-text);
		flex-shrink: 0;
	}
	.chapters {
		display: flex;
		gap: 0.7rem;
		overflow-x: auto;
		scrollbar-width: thin;
		min-width: 0;
		align-items: center;
	}
	.chapters a {
		border-bottom: 2px solid transparent;
		color: var(--ink-2);
	}
	.chapters a:hover,
	.chapters a.active {
		border-color: var(--accent);
		color: var(--ink);
	}
	.progress {
		height: 2px;
		background: var(--rule);
	}
	.progress i {
		display: block;
		height: 100%;
		background: var(--accent);
	}
	@media (max-width: 45rem) {
		.inner {
			gap: 0.5rem;
			align-items: stretch;
			flex-direction: column;
			padding: 0.2rem 1rem 0;
		}
		.all {
			padding: 0.25rem 0;
		}
		.chapters {
			gap: 0.75rem;
		}
		.chapters a {
			padding: 0.45rem 0.1rem;
		}
	}
</style>
