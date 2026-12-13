# Swetali Mandavkar | Portfolio website

Plain HTML, CSS and JavaScript. No build step. GSAP, ScrollTrigger and Lenis are included in `js/vendor`.

## Put it online with GitHub Pages
1. Create a new public repository on GitHub, for example `swetali-portfolio`.
2. Upload everything inside this folder (not the folder itself) so `index.html` sits at the top level.
3. Open **Settings > Pages**, choose **Deploy from a branch**, select **main** and **/ (root)**, then **Save**.
4. Your site appears at `https://YOUR-USERNAME.github.io/swetali-portfolio/` after a minute or two.

## Set your real address (important for SEO)
Run once, inside this folder: `python3 set-site-url.py https://YOUR-USERNAME.github.io/swetali-portfolio`
(For a user site named `YOUR-USERNAME.github.io` use `https://YOUR-USERNAME.github.io`.)
Or search all files for `https://YOUR-USERNAME.github.io/YOUR-REPO` and replace it by hand.

## After going live
1. Open Google Search Console, add your site, and submit `sitemap.xml`.
2. Test sharing with the link preview tools of WhatsApp, LinkedIn and X.
3. Update the social links in `index.html` (search for `data-soc`).

## Editing
- Colour: change `--ac` at the top of `css/style.css`.
- Text, name, email: `index.html`.
- Projects: images live in `images/work/<project>/`, cover images in `images/covers/`.

Fonts: Anton and Inter (SIL Open Font License). Libraries: GSAP (GreenSock standard license), Lenis (MIT).
