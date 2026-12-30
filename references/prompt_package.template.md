# Prompt package template

Copy this file to a working path, replace every `<...>` slot with article-specific
content, delete the instruction lines, then validate it. It is the required input to
`scripts/validate_prompt.py --all`. An unfilled `<...>` slot fails validation, so do
not deliver a package that still contains any.

## Required slots

| Slot | Source |
| --- | --- |
| `<theme number>` and `<theme name>` | the theme you selected in `references/theme_registry.md` |
| `<generation path>` | `direct-image-generation` or `prompt-only`, as the user chose |
| `<article thesis>` | one sentence stating the article's actual claim |
| `<reader takeaway>` | what a reader should grasp in three seconds |
| `<content class>` | mechanism / evidence / transaction / industry_landscape / other registered class |
| `<theme rationale>` | why this theme fits this article |
| `<visual metaphor>` | the metaphor the scene carries |
| `<element provenance>` | which article section each visual element comes from, at least 25 characters |
| `<forbidden substitutions>` | article-irrelevant visual shortcuts to avoid, at least 10 characters |
| `<focal scientific scene>` | the right-side scene described concretely |
| `<exact title>` / `<exact subtitle>` | the title inventory, verbatim |
| `<supplied small labels>` | only labels the user supplied, or `None` |
| `<Chinese production note>` | title treatment, crop safety, text-rendering limits |

## Template

```text
Cover plan:
Theme: Theme <theme number> - <theme name>
Generation path: <generation path>

Alignment Record:
Article thesis: "<article thesis>"
Reader takeaway: "<reader takeaway>"
Content class: <content class>
Theme rationale: "<theme rationale>"
Visual metaphor: "<visual metaphor>"
Element provenance: "<element provenance>"
Forbidden substitutions: "<forbidden substitutions>"

English image prompt:
Create a text-free 1584x672 (2.35:1) WeChat cover in <theme name> style. Place <focal scientific scene> in the right 60% of the canvas. Reserve left x=4.8%-39.1%, y=13.1%-87.1% as a low-detail, theme-native title field. Do not render readable text, labels, logos, or watermarks anywhere in the image.
Text-rendering strategy: audit the background with scripts/make_cover.py, then overlay the exact supplied text with deterministic layout.
Negative prompt: watermark, logo, readable text, gibberish, crowded composition, focal objects, high-contrast edges, labels, or data marks in the title field.

Overlay specification:
Title: "<exact title>"
Subtitle: "<exact subtitle>"
Small labels: <supplied small labels>
Field: x=76..620, y=88..585, left aligned
Chinese font: Hanchan-Zhengkai-Big5.ttf
Latin font: PreTesto_it.ttf
Palette: <theme palette>

Chinese production note:
<Chinese production note>
```
