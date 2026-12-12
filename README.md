# Blue Flower Expeditions website

Static site served by GitHub Pages. Live now at https://mitchaplatt.github.io/blueflowerexpeditions/ (blueflowerexpeditions.com once the domain is bought and connected).

## Where things live

- `videos.js`: contact email, Instagram, YouTube and community links, and the list of films. Add a film by copying a block and pasting an unlisted YouTube link (embedding must be on). Keep places at region level.
- `tools/build.py`: all page text. Edit it, then run `python3 tools/build.py` to regenerate the HTML pages. Text in `ph("...")` shows as a highlighted placeholder that still needs real content.
- `assets/css/site.css`: the design (paper, ink, Nemophila blue; Fraunces and Manrope).
- `assets/js/site.js`: menu, video player, email links and the trip inquiry form.
- `assets/img/`: the seal, the flower, sea fans, waves and social image. Final logo files are also kept in the project's branding folder.

## Pages

index, expeditions, film, course, story, partners, about, faq, 404.

## When the domain goes live

1. Set `BASE_URL` in `tools/build.py` to `https://blueflowerexpeditions.com/` and run the build.
2. Add a `CNAME` file containing `blueflowerexpeditions.com`.
3. Set up email forwarding for hello@blueflowerexpeditions.com, or every email button on the site goes nowhere.
