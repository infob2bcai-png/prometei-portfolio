# Prometei · Interactive web portfolio

[Explore in English](https://infob2bcai-png.github.io/prometei-portfolio/en/) · [Открыть на русском](https://infob2bcai-png.github.io/prometei-portfolio/ru/)

Five small web applications built with JavaScript, HTML and CSS. Each starts with a task a customer needs to complete. The examples use fictional data and run in the browser. No appointments, payments or inquiries are sent to a business.

| Preview | Try it |
| --- | --- |
| [<img src="docs/b2b.jpg" width="300" alt="Project brief builder interface">](https://infob2bcai-png.github.io/prometei-portfolio/en/b2b/) | **[Project brief builder](https://infob2bcai-png.github.io/prometei-portfolio/en/b2b/)**<br><br>Choose a project scope and export a structured brief as JSON.<br><br>[Русский](https://infob2bcai-png.github.io/prometei-portfolio/ru/b2b/) |
| [<img src="docs/design.jpg" width="300" alt="Design studio interface">](https://infob2bcai-png.github.io/prometei-portfolio/en/design/) | **[Design studio](https://infob2bcai-png.github.io/prometei-portfolio/en/design/)**<br><br>Compare three visual approaches to one brief and save your choice.<br><br>[Русский](https://infob2bcai-png.github.io/prometei-portfolio/ru/design/) |
| [<img src="docs/healthcare.jpg" width="300" alt="Clinic appointments interface">](https://infob2bcai-png.github.io/prometei-portfolio/en/healthcare/) | **[Clinic appointments](https://infob2bcai-png.github.io/prometei-portfolio/en/healthcare/)**<br><br>Choose a specialty and specialist, then preview an available time.<br><br>[Русский](https://infob2bcai-png.github.io/prometei-portfolio/ru/healthcare/) |
| [<img src="docs/beauty.jpg" width="300" alt="Salon bookings interface">](https://infob2bcai-png.github.io/prometei-portfolio/en/beauty/) | **[Salon bookings](https://infob2bcai-png.github.io/prometei-portfolio/en/beauty/)**<br><br>Select a service, compare times and change the display currency.<br><br>[Русский](https://infob2bcai-png.github.io/prometei-portfolio/ru/beauty/) |
| [<img src="docs/real-estate.jpg" width="300" alt="Property search interface">](https://infob2bcai-png.github.io/prometei-portfolio/en/real-estate/) | **[Property search](https://infob2bcai-png.github.io/prometei-portfolio/en/real-estate/)**<br><br>Filter listings by property type and budget, then prepare a viewing request.<br><br>[Русский](https://infob2bcai-png.github.io/prometei-portfolio/ru/real-estate/) |

## How it works

The clinic and salon share scheduling logic. The clinic starts with a specialty, while the salon starts with a service and price. The same availability rules keep unavailable times out of both flows.

- [Business rules](src/assets/js/logic.js) cover scheduling, listing filters, language preferences and consent.
- [Browser interactions](src/assets/js/demos.js) handle form state, previews and local downloads.
- [Bilingual content](src/content.py) and [the Python build script](scripts/build.py) produce static pages with a separate stylesheet for each demo.
- [Playwright checks](tests/smoke.py) exercise both languages at 320, 390 and 1440 pixels.

## Run locally

Use Python 3.10 or later. The build uses the standard library.

```sh
python scripts/build.py
python scripts/serve.py
```

Open [localhost on port 8000](http://127.0.0.1:8000/). The local preview simulates the locale endpoint. The GitHub Pages build uses browser language and saved preferences. Analytics are disabled.

## Verify the default build

```sh
python scripts/build.py
python tests/static_audit.py
node tests/logic.cjs
python -m pip install playwright
python -m playwright install chromium
python tests/smoke.py
```

## Publish a project site

Set `SITE_URL` to the full project URL, including its path, and `PUBLIC_REPO_URL` to the source repository. Build again and publish the contents of `dist/` with an empty `.nojekyll` file to the root of the `gh-pages` branch.

[Image provenance](docs/ASSET_PROVENANCE.md) · [Report a problem](https://github.com/infob2bcai-png/prometei-portfolio/issues)

