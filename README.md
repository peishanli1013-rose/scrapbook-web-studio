# Scrapbook Web Studio

An English-language skill and static website generator for illustrated notebook portfolios. Version 0.1.0 includes three fictional configurations, four section layouts and a paper-and-ring binding. Python 3.10+ is the only build dependency.

![Petal & Post, the notebook generated from the fictional Rose example](examples/rose-preview.png)

```sh
python scripts/build.py examples/rose.json dist
python -m unittest discover -s tests -v
```

Open `dist/index.html` locally or publish the generated directory to a static host. Use a new output directory for each build. The other examples are `examples/cafe.json` and `examples/forest.json`.

Start an AI-assisted project with SKILL.md and PROMPT.md. Edit the site title, theme and ordered sections in a copy of an example. Each entry takes a heading and body. Optional image and alt fields accept a local PNG, JPEG or WebP path relative to the configuration and a short description. Only approved images belong in published builds. Templates control the page structure and components contain the shared styling and navigation.
