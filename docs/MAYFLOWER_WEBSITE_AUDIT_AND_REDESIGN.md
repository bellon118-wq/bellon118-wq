# Mayflower Sanctuary — Website Audit & Showcase Redesign

**Audit date:** 2026-12-15  
**Scope:** local repository checkout; no live-site edits, commits, or publication  
**Recommendation scale:** P0 = release blocker; P1 = high; P2 = medium; P3 = low. Impact is estimated.

## 1. Complete site audit

The site now presents Mayflower Sanctuary as an indie-fantasy worldbuilding project and web prototype, with dedicated routes for the atlas, gameplay, cards and arts, and development updates. Existing interactive systems and creator-owned portfolio material remain in place. The owner-supplied environment illustration is used as atmosphere, not as a screenshot or geographic map. The Daniel profile is explicitly identified as an illustrative creator profile rather than game canon.

| Page | Audit result |
|---|---|
| `index.html` | Showcase hub; original environment art, project intro, feature gateways, existing interactions, and local-progress context. |
| `about.html` | Creator profile and verified-link content retained; main showcase navigation added. |
| `characters.html` | Requested Lyra, Seraphina, and Elaria entries are surfaced; unknown details remain pending; creator profile is secondary. |
| `world-map.html` | Official World Portal entry with searchable regions/landmarks, schematic relationship and proposed-route view, profile links, and browser-local viewed progress; not geographic or to scale. |
| `gameplay.html` | New overview distinguishes implemented local prototypes from unbuilt game mechanics. |
| `cards-arts.html` | New six-category index; no unsupported powers, card rules, or art invented. |
| `updates.html` | New repository snapshot and proposed, undated roadmap; no shipping claims. |
| `gallery.html` | Existing artwork, filters, and lightbox retained; provenance/status remain visible. |
| `connect.html` | Existing verified links retained; no private contact details added. |
| `game-dashboard.html` | Existing dashboard and local checklist retained; bespoke prototype shell. |
| `quests.html` | Existing local journal now consumes 115 proposed, cross-linked quest records; local progression is not game state. |
| `inventory.html` | Existing local inventory retained; item/collection catalogue remains unpopulated. |
| `discoveries.html` | Existing browser-local journal now lists 63 world records and region-by-region progress with explicit untracked categories. |
| `companions.html` | Existing companion bond prototype retained; local state is not a shared relationship. |
| `muse-core.html` | Existing memory architecture prototype retained; not a connected service. |
| `youthspark-dialogue.html` | Existing local dialogue prototype retained; live model/voice services are not represented as connected. |
| `muse-harbor.html` | Existing immersive landing retained; distinct full-screen presentation. |
| `games.html` | Existing game-interest directory retained; separate supporting page family. |
| `projects.html` | Existing project index retained; supporting portfolio content. |
| `dragonai7.html` | Existing creative-lab page retained; separate supporting page family. |
| `characters/youthspark-muse.html` | Existing owner-source profile retained; publication and faction discrepancies remain disclosed. |
| `characters/daniel-bellon-community-architect.html` | Existing dossier retained as illustrative creator-profile material; roster status and unsupported details are explicitly unconfirmed. |
| `characters/golden-rose.html` | Existing placeholder; no lore or art added. |
| `characters/three-queens.html` | Existing placeholder; no lore or art added. |
| `characters/myblin9-characters.html` | Existing placeholder; association remains unconfirmed. |
| `characters/future-characters.html` | Existing placeholder; no profiles invented. |
| `projects/myblin9.html` | Existing project page retained; supporting project shell. |
| `projects/sweeteez.html` | Existing content placeholder retained. |
| `projects/three-queens.html` | Existing content placeholder retained. |
| `projects/cinematic-fantasy-universe.html` | Existing content placeholder retained. |
| `projects/future-ai-storytelling.html` | Existing content placeholder retained. |
| `character.html` | Legacy compatibility page; old navigation and styling remain. |
| `roster.html` | Legacy compatibility page; old navigation and styling remain. |
| `contact.html` | Legacy compatibility page; old navigation and styling remain. |

### World Portal V3 content update

The official project identity is now **Mayflower Sanctuary World Portal**; `world-map.html` is retained as a compatibility filename. Current draft catalogues contain 10 regions, 50 landmarks, 20 proposed travel routes, and 115 proposed quests (25 main, 50 side, 20 character, 10 exploration, 10 hidden). They link to the current 15-character catalogue and to one reusable region/character profile page. All newly written lore, associations, NPCs, estimates, route metrics, quests, and rewards are marked proposed pending owner approval. Landmark/regional artwork fields remain empty, and no music, creature, resource, or canonical game-state data is claimed.

The existing World Portal, Quest Journal, and Discovery Journal prototypes now read these catalogues. Discovery percentage is a manual browser-local checklist; region-level NPC/secret/card completion is not tracked, and quest completion remains a separate local prototype. This is a data-population pass, not an implemented game client or new backend.

| Priority | Affected file(s) | Estimated impact | Finding / reasoning |
|---|---|---|---|
| P1 | `assets/data/routes.json`, `assets/js/site-navigation.js`, legacy and feature-page HTML | High — better wayfinding across all routes | Core showcase pages now expose the requested destinations, but specialized and legacy pages still mix local navigation patterns with the shared Explore menu. Complete a staged shell migration rather than deleting compatibility routes. |
| P1 | `assets/data/regions.json`, `assets/data/landmarks.json`, `assets/data/travel-routes.json`, `world-map.html` | High — populates the official portal while preventing false geography | Ten regions, 50 landmarks, and 20 route records now exist as proposed content. The view is schematic; all estimates and routes await approval and do not claim geographic scale. |
| P1 | `assets/data/quests.json`, `assets/js/quest-journal.js`, `quests.html` | High — gives the quest journal linked draft records | The journal contains the requested 115 category counts. Quest content and rewards remain proposed; only browser-local checklist state is implemented. |
| P2 | `index.html`, `game.css`, page-specific stylesheets | Medium — more consistent presentation | The main showcase palette is reconciled, but older pages retain inline and page-specific styling generations. |
| P2 | `scripts/validate-content.mjs`, `.github/workflows/mayflower-content-validation.yml` | Medium — repeatable release confidence | The existing content validator passes locally; keep its CI run and browser QA as release gates. |

**Current static local-reference and image pass:** 35 HTML pages and 672 local references scanned; 0 missing files/fragments/CSS `url()` targets, duplicate IDs, or nonempty images missing alt text. All 10 referenced image files decoded successfully. Three empty-source images are closed lightbox placeholders and receive source and alternative text when opened. All 20 navigation registry targets exist. Of 11 external destinations probed in an earlier pass, 10 responded; LinkedIn returned HTTP 999 and remains unverified, not confirmed broken. External links were not re-probed during this pass.

**Lighthouse 13.8.0 / Edge 159 (previous map version):** Mobile preset scores (Performance / Accessibility / Best Practices / SEO) were Homepage 58 / 100 / 100 / 100, Characters 83 / 100 / 100 / 100, World Map 71 / 100 / 100 / 100, and Gameplay 80 / 100 / 100 / 100. Desktop preset scores were Homepage 96 / 100 / 100 / 100, Characters 100 / 100 / 100 / 100, World Map 100 / 100 / 100 / 100, and Gameplay 100 / 100 / 100 / 100. The earlier `errors-in-console` audit reported zero errors on those four routes. **These scores predate the current atlas replacement and do not certify the current World Map page.** A new Lighthouse run was not possible in this environment because Node.js, npm, and Lighthouse are not installed; no current Lighthouse scores or console-audit result are claimed.

**Atlas v2 follow-up (historical):** Browser rendering and interactions were exercised at 585 × 696 CSS pixels before V3. The prior six-record implementation and its empty Regions control have been superseded.

**Current World Portal follow-up:** Browser previews rendered the homepage and Characters at 585 × 696 CSS pixels, and World Portal and Gameplay at 1282 × 722. World Portal loaded 10 regions, 50 landmarks, 20 route proposals, and 115 quests; selecting Saint Aurelia showed its proposed population, four routes, five landmarks, and 14 linked quest drafts. The Valebloom regional profile loaded six detail sections; Quest Journal loaded 115 records; Discovery Journal loaded 63 targets across 10 regions. The requested four screenshots are captured from these local previews. Browser image checks on the four requested pages found no failed image sources; the abstract founder emblem was cache-busted after a stale browser response. This pass did not inspect browser console logs or run Lighthouse. The 360/390-pixel phone, tablet, 1920 × 1080, 1440p, 4K, keyboard-only, and screen-reader checks have not been exercised for V3.

**Runtime/viewport limits:** The current requested screenshots were captured at 585 × 696 for Homepage and Characters and 1282 × 722 for World Portal and Gameplay. Historical Lighthouse runs used standard mobile and desktop presets only for the earlier map implementation. 1920 × 1080, 1440p, 4K, tablet, iPhone, and Android device dimensions were not directly exercised. Keyboard-only, screen-reader, 200% zoom, browser-console logs, and current Lighthouse scores remain unverified.

## 2. Missing content report

| Priority | Affected file(s) | Estimated impact | Missing content / reasoning |
|---|---|---|---|
| P1 | `characters.html`, `assets/data/characters.json` | High — required to make the character showcase complete | Lyra Windmere and Elaria Thornwatch have no source-backed profile data. Seraphina Valebloom has only a name and a role/title in the existing roster; biography, visual reference, special arts, and story importance need confirmation. |
| P1 | `assets/data/regions.json`, `assets/data/landmarks.json`, `assets/data/travel-routes.json`, `world-map.html` | High — required for an approved World Portal | Draft catalogues now exist, but owner-approved geography, descriptions, population, routes, imagery, creature/resource data, and music are still missing. Route metrics and the proposed world placement must be approved before being treated as canon. |
| P1 | `assets/data/quests.json`, `assets/data/items.json`, `quests.html` | High — required for meaningful game progression | 115 quest records are draft proposals; quest choices/outcomes, canonical stories, rewards, and progression rules remain unapproved. Item and collection catalogues remain empty, and proposed narrative notes grant no items. |
| P1 | `cards-arts.html`, `assets/data/characters.json` | High — required before ability pages can be factual | Combat, Exploration, Bloom, Nature, Sacred, and Ultimate are category names only; mechanics, rules, character associations, and approved artwork are not supplied. |
| P2 | `gallery.html`, `assets/images/` | Medium — adds visual depth without misrepresentation | Additional approved original portraits, location illustrations, and card art are needed; current artwork is labeled by source/status and is not presented as official game art. |
| P2 | `updates.html`, owner-approved project notes | Medium — avoids stale status | No dated release schedule or owner-approved production milestones are established; the page therefore uses a proposed, undated roadmap. |

## 3. Visual upgrade report

| Priority | Affected file(s) | Estimated impact | Recommendation / reasoning |
|---|---|---|---|
| P1 | `styles.css`, `game.css`, `assets/css/site-navigation.css`, `assets/css/showcase.css` | High — establishes recognizable brand across the main journey | Added semantic Emerald Teal, Sanctuary Blue, Rose Gold, Warm Ivory, Deep Forest Green, Moonlit Silver, Bloom Pink, and Cathedral Gold tokens; the showcase routes use Bahnschrift SemiLight and Segoe UI Variable system stacks. Continue migrating older page-specific hardcoded accents. |
| P1 | `index.html`, `profile-banner.svg`, `assets/css/showcase.css` | High — communicates the world before feature details | The home hero now introduces an in-development fantasy atlas, uses the existing original environment art, and links directly to the project’s main areas without implying a released game. |
| P1 | `characters/daniel-bellon-community-architect.html` | Medium — separates creator portfolio from game canon | Reframed the page as a creator profile, clarified that RPG-style stats and story flavor are illustrative, removed the remote Google Fonts import, and restored a visible mobile navigation row. |
| P2 | `characters.html`, `gallery.html`, `projects/` | Medium — improves consistency across older content | Continue replacing the remaining custom neon/company-era treatments with the semantic design tokens while preserving the original portfolio content and its provenance. |
| P2 | `assets/images/`, `gallery.html`, `world-map.html` | Medium — improves “fantasy atlas + modern RPG” identity | Use owner-approved original character and region art when supplied; do not fill open slots with generated portraits, fake screenshots, or unlicensed game assets. |

## 4. Bug fixes and technical report

| Priority | Affected file(s) | Estimated impact | Fix / reasoning |
|---|---|---|---|
| P1 | `characters/daniel-bellon-community-architect.html` | High — avoids duplicate menus and unsupported character claims | Removed the duplicate shared-navigation script include; the creator profile now renders one route navigation and labels unconfirmed roster details/status as pending. |
| P1 | `game.js`, `index.html`, `favicon.ico` | High — removes homepage runtime and network errors | Changed the map-node binding to query all matching elements, and supplied the existing original emblem as the favicon; the earlier Lighthouse audit reported no console errors on the four pre-atlas-update routes. |
| P1 | `assets/data/routes.json`, `world-map.html`, `gameplay.html`, `cards-arts.html`, `updates.html` | High — makes requested destinations reachable | Added registry entries and static pages for the previously missing world, gameplay, cards/arts, and updates journeys. |
| P1 | `world-map.html`, `assets/js/world-map.js`, `assets/css/world-map.css`, `assets/data/regions.json`, `assets/data/landmarks.json`, `assets/data/travel-routes.json` | High — makes the World Portal populated while retaining clear uncertainty | The interface loads region, landmark, route, character, and quest catalogues; provides search/type filtering, profile links, diagram zoom, and browser-local viewed progress. Versioned asset/data URLs avoid stale cached copies; NPC totals stay “Not recorded” unless an explicit value exists. Route lines and metrics are explicitly proposed, not geographic or in-game facts. |
| P1 | `assets/css/showcase.css` | Medium — avoids a failed hero background request | Corrected the relative path to the existing root-level `profile-banner.svg`; local CSS asset scan reports no missing `url()` references. |
| P2 | `index.html`, `characters.html`, `about.html`, `gallery.html`, `connect.html`, `cards-arts.html`, `updates.html` | Medium — simplifies core wayfinding | Added the game-showcase route set to the primary navigation, including About on the cards/arts and updates pages; legacy routes remain available through existing pages and the shared menu. |
| P2 | All 35 HTML pages; `assets/data/*.json` | Medium — guards against regressions | Current Python checks found no broken local paths/fragments, duplicate IDs, nonempty images missing alt text, image decode failures, or invalid catalogue cross-references. The repository's Node-based validator was not run because Node.js is unavailable. |

No current external-link probe, browser-console log inspection, network waterfall, or Lighthouse run was available; none of those checks are claimed as passed.

## 5. UX improvement report

| Priority | Affected file(s) | Estimated impact | Improvement / reasoning |
|---|---|---|---|
| P1 | `index.html`, `assets/data/routes.json` | High — shorter path to the requested content | The homepage uses the World Portal identity and links to the populated region, landmark, route, quest, and character catalogues. |
| P1 | `characters.html`, `characters/world-profile.html`, `cards-arts.html`, `gameplay.html`, `world-map.html` | High — sets accurate expectations | Proposed character/location links and quest records are findable, while missing bios, abilities, geography, art, and game-state rules remain visibly pending. |
| P1 | `gameplay.html`, `updates.html` | High — distinguishes prototype from product | Local browser features, empty catalogues, and absent connected services are named explicitly; the roadmap is proposed and undated. |
| P1 | `world-map.html`, `assets/js/world-map.js`, `characters/world-profile.html`, `assets/js/world-profile.js` | High — connects a populated portal to actionable regional and character records | Region and character records show linked locations, quests, routes, and locally viewed progress; draft facts are labeled and unsupported NPC, weather, resource, media, and canonical game-state fields remain pending. |
| P2 | `characters/daniel-bellon-community-architect.html`, `assets/css/showcase.css` | Medium — retains the portfolio without conflating it with the game | The founder dossier stays accessible as a secondary creator profile with a clear illustrative-content notice and mobile-visible navigation. |
| P2 | `assets/css/showcase.css`, `assets/css/site-navigation.css` | Medium — improves reading and touch/keyboard access | Added responsive card/hierarchy layouts, visible focus treatment, mobile wrapping, and reduced-motion handling; device-level and assistive-technology testing is still needed. |
| P2 | `index.html`, `characters.html` | Medium — protects first impressions | The intro describes YouthSpark as a concept and the roster foregrounds the three requested names while leaving unsourced profile details blank. |

## 6. Recommended roadmap

| Priority | Affected file(s) | Estimated impact | Recommended next step / reasoning |
|---|---|---|---|
| P0 | Owner source pack; `assets/data/characters.json`; `assets/data/regions.json`; `assets/data/landmarks.json` | Very high — prevents canon and asset errors | Review and approve the proposed regions, histories, populations, NPCs, associations, and location hierarchy; confirm character canon and original portrait/region assets before publishing them as facts. |
| P1 | `assets/data/routes.json`, all HTML route shells, `assets/js/site-navigation.js` | High — makes navigation predictable | Migrate remaining feature and legacy pages incrementally to one accessible navigation shell; preserve old URLs until inbound links are checked. |
| P1 | `assets/data/regions.json`, `assets/data/landmarks.json`, `assets/data/travel-routes.json`, `schemas/` | High — turns draft records into a factual World Portal | Review and approve/replace region and landmark descriptions, travel topology, metrics, resident links, and original artwork; validate stable references after approval. |
| P1 | `assets/data/quests.json`, `assets/data/items.json`, `cards-arts.html`, `gameplay.html` | High — converts draft quest leads into approved gameplay | Approve or replace the 115 proposed quests, determine choice/outcome rules, then author item/reward and collection data before enabling any reward claims. |
| P2 | `.github/workflows/mayflower-content-validation.yml`, QA checklist, preview deployment | Medium — catches regressions before release | Confirm the Node validator in CI; test keyboard navigation, reduced motion, contrast, images, local-storage failure behavior, and console/network errors. |
| P2 | Responsive QA matrix | Medium — verifies the actual request across devices | Run browser/device passes at 360/390px, tablet portrait/landscape, 1440px, 1920 × 1080, and 4K; check overflow, readability, navigation, and 200% zoom. |
| P3 | Future backend/API and game client | High future value; not required for this static showcase | Design privacy, consent, account, sync, and migration boundaries only after the static content and gameplay contract are owner-approved. |
