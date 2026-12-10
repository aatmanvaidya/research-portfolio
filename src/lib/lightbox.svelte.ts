// One shared lightbox for the whole site. Any image can call lightbox.show(...).

type Item = { src: string; alt: string; caption?: string; video?: string };

class Lightbox {
	item = $state<Item | null>(null);

	show(item: Item) {
		this.item = item;
	}

	close() {
		this.item = null;
	}
}

export const lightbox = new Lightbox();
