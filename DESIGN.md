# Design system

<!-- impeccable:design-schema 1 -->

## Surface

- **Mode:** Experience
- **Routes:** GitHub Pages multi-page experience at `/bellon118-wq/`
- **Source of truth:** static HTML pages with the shared route registry in `assets/data/routes.json`; styling and behavior are a mix of shared assets and page-specific files.
- **Intent:** Present Mayflower Sanctuary as a polished indie-fantasy game showcase, with Daniel's creator profile and other portfolio material retained as secondary destinations.

## Visual tokens

| Token | Value | Use |
|---|---|---|
| `--emerald-teal` | `#2EA991` | Primary interactive accent |
| `--sanctuary-blue` | `#83AFC2` | Supporting atmosphere and navigation accent |
| `--rose-gold` | `#BA806D` | Warm ornamental accent |
| `--warm-ivory` | `#F3EBDD` | Primary text |
| `--deep-forest` | `#0A1B17` | Global page background |
| `--moonlit-silver` | `#BCCAC6` | Supporting text |
| `--bloom-pink` | `#D995B0` | Controlled floral accent |
| `--cathedral-gold` | `#C9A96E` | Premium emphasis and details |

## Typography

Bahnschrift leads, with Segoe UI Variable and Segoe UI fallbacks. Use the display face for the name and section titles; keep body copy compact and readable in mist/secondary tones. The page does not load a remote font.

## Composition and materials

The home hero uses the existing original moonlit castle and flower-lined river SVG as atmospheric concept art, not a literal map or gameplay screenshot. Restrained forest overlays protect title contrast. The first journey leads to the world atlas, character concepts, gameplay, art categories, and development status; creator/about and supporting portfolio routes remain available. A centered content column, generous spacing, restrained panels, thin borders, and selective teal/rose-gold highlights keep the page immersive without obscuring content.

Showcase cards use existing original repository artwork rather than external hotlinked screenshots. Any game mood art is unofficial and is not a logo or official game artwork. Use clear titles, concise descriptions, and status labels where appropriate.

## Components

- **Header/navigation:** compact responsive global route set plus the accessible Explore menu from the shared registry; retain contextual links in legacy prototype pages while those shells are migrated.
- **Hero:** project name, clear in-development context, short introduction, and direct paths to world, characters, and gameplay.
- **Project card:** original art, title, short description, and factual status/link treatment.
- **World card:** atmospheric art with documented place names and explicit schematic/pending labels where geography is unconfirmed.
- **Gallery:** original repository SVGs plus labeled portrait, landscape, and NPC placeholders; search, category filtering, and native dialog lightbox.
- **Character dossier:** requested Mayflower characters are prioritized; missing portraits and source-backed details remain pending. Daniel's existing RPG-styled dossier is clearly identified as an illustrative creator profile and not game canon.
- **Character roster entry:** an original YM emblem rather than fabricated portrait art; concept/status and missing biography/skills are explicit, with no fake profile link; roster search and faction filtering are functional.
- **Connect/footer:** only verified destinations; unavailable profile destinations remain clearly unlinked.

## Interaction and accessibility

Use restrained ambient motion and subtle hover treatments. Disable or sharply reduce motion under `prefers-reduced-motion`. Preserve readable contrast, visible focus, semantic headings, descriptive links, and narrow-screen layouts without horizontal overflow. Browser-local prototype state must be labeled as local and must not imply a connected account or service.

## Content guardrails

Describe AI Workbench as a concept and repository forks as forks. Do not present games as Daniel's own work. Do not describe original mood art as official artwork or screenshots. Keep the distinction between the personal portfolio and the MyBlin9 entertainment-company site clear.
