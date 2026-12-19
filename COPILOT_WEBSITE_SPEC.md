# COPILOT WEBSITE SPECIFICATION

## 🌿 MAYFLOWER SANCTUARY

**Worlds Worth Exploring**

This document records the requested direction for the Mayflower Sanctuary GitHub Pages project. It is a product/design brief and roadmap; items labeled planned or requiring owner assets are not claims that those features or assets already exist.

## Project overview

Build a responsive, static GitHub Pages website that feels like a polished indie-fantasy game showcase: a fantasy atlas and modern RPG presentation that explains the world, characters, gameplay ideas, original visual identity, development state, and roadmap. Daniel's creator portfolio and other projects remain accessible as secondary content rather than being silently removed.

The intended inspiration includes Aion 2, Infinity Nikki, Frieren, and waterfront/fantasy sanctuaries. These are references for atmosphere and interaction only; do not use unlicensed game logos, screenshots, or official art as Daniel's work.

The site represents:

- Mayflower Sanctuary as a game-world concept and web prototype, not a released game
- Its documented locations, character concepts, gameplay directions, card/art categories, and development progress
- Existing browser-local prototypes, clearly distinguished from live online services
- Daniel Bellon as creator, with his original profile retained as secondary portfolio material
- Supporting projects and links such as DragonAI7, MYBLIN9, and SweeTeez without conflating them with Mayflower canon

## Visual direction

Blend the fantasy atmosphere of Aion 2, Infinity Nikki, and Frieren with a waterfront sanctuary identity and modern RPG UI. These are visual references only; do not use unlicensed assets, logos, or official art. Keep it polished, responsive, and easy to navigate without generic corporate styling.

```css
:root {
  --emerald-teal: #2EA991;
  --sanctuary-blue: #83AFC2;
  --rose-gold: #BA806D;
  --warm-ivory: #F3EBDD;
  --deep-forest: #0A1B17;
  --moonlit-silver: #BCCAC6;
  --bloom-pink: #D995B0;
  --cathedral-gold: #C9A96E;
}
```

Typography: Segoe UI Variable for body copy, Bahnschrift SemiLight for headings, and Bahnschrift Condensed for accents, using local/system fallbacks rather than requiring a remote font.

Design language: rounded panels, selective glass effects, soft gradients, teal glow accents, restrained animated hover states, accessible contrast and focus states, mobile responsiveness, and reduced-motion support. Use original or owner-supplied imagery; never imply illustrative placeholder art is a real character, game screenshot, or official asset.

## Site structure

Primary destinations:

- Home
- About
- Characters
- World Portal (official identity; `world-map.html` retained for URL compatibility)
- Gameplay
- Cards & Arts
- Development Updates
- Media Gallery
- Contact

Existing projects, creator pages, and browser prototypes remain as secondary destinations. Keep old routes working while navigation is migrated.

## Home

Hero content:

- **Mayflower Sanctuary**
- An indie-fantasy world and web prototype in development
- Direct paths to characters, locations, gameplay, art, progress, and contact

The opening should use original sanctuary concept art and clear project context. The current profile banner is original artwork and may be reused as atmosphere; it is not a screenshot, map, or literal photograph of a Mayflower location.

## Character Screen

A secondary, game-styled creator profile for Daniel Bellon:

| Field | Requested content |
|---|---|
| Name | Daniel Bellon |
| Title | AI Creator |
| Faction | MYBLIN9 |
| Status | Creator profile; not a playable Mayflower character |
| Location | Boston, MA |
| Specialties | AI, Gaming, Marketing, Worldbuilding |

Equipment: GitHub Copilot, VS Code, Windows 11, RTX gaming PC, and creative AI tools.

Profile attributes (user-provided, playful self-ratings—not measured or independently verified): Creativity 95, Worldbuilding 90, Technical Skills 88, Marketing 92, Community 85.

Active quests: MYBLIN9, DragonAI7, Website Development, AI Character Creation. Present these as Daniel's current creative focus, not as shipped products or completed quests.

## Character Roster

The roster should eventually include AI characters, NPCs, concepts, and personas in a responsive grid. A mature entry contains a portrait, name, role, faction, rarity, status, tags, and a link to its profile. Search and rarity/faction filters are future enhancements; do not show nonfunctional controls.

The 2026-12-19 source pack names six ONE_GAME core characters: Lyra Windmere, YOUTHSPARK_Muse, Seraphina Valebloom, Elaria Thornwatch, Astra, and Neko. Lyra's visual lock is a dark braid, emerald ribbon, green eyes, lantern, and sabre. YOUTHSPARK_Muse's benchmark lock is teal/pink pigtails, crystal-cyan eyes, and the Astral Armillary Scepter; height (165 cm) and a cheek mole are unconfirmed. Keep the Elara / Elaria canon split unresolved. Character models, rigs, and animations were reported missing in the source snapshot.

### Example roster entry supplied for the concept

- Name: YOUTHSPARK_Muse
- Role: AI Idol
- Rarity: Legendary
- Faction: MYBLIN9
- Requested status: Active

Keep the existing dossier as portfolio content, but identify game-style timelines, attributes, and story flavor as illustrative rather than Mayflower canon or verified biography. Do not present it as a shipped-game character.

## Character profile template

Prioritize Lyra Windmere, Seraphina Valebloom, and Elaria Thornwatch. When owner-approved material is available, each profile should support:

- Hero portrait or banner
- Name, role, faction, status, rarity, creator
- Biography/backstory
- Skills/abilities
- Gallery
- Related projects with verified links

Portraits, overviews, backgrounds, roles, special arts, and story importance must be sourced or confirmed. Do not publish empty template fields as if they were facts; use a concise pending state instead.

## World Portal and Gameplay

The World Portal is the official combined destination for world regions, landmarks, routes, quests, character associations, discovery records, and future collections. Current catalogues contain 10 region proposals, 50 landmark proposals, 20 route proposals, and 115 quest proposals. These are draft records only: histories, population estimates, distances, travel times, danger ratings, residents, rewards, and character placements require owner approval. Do not imply geographic scale or real in-game state. The 2026-12-19 pack supplies location staging references for Grand Harbor, a conservatory, a library, a flooded crypt, and a harbor shrine; their names are not canon until approved. No owner-approved regional art, music, creatures, or resource mechanics are established. The existing browser-local discovery and quest prototypes are not connected to a game save.

Gameplay sections should cover Exploration, Combat Arts, Quest Choices, Collection, and Progression. The supplied ONE_GAME checklist also names a menu, Central Plaza, six walking NPCs and shops, a story quest, combat with companions, a cathedral map, Tarocchi, a gallery, Books I–II, Training Grounds, and Character Test Lab; these remain staging scope, not independently verified game functionality. The source pack reports staging, a 3/10 rating, pending playtest, zero 3D models, and a Dec 31, 2026 Playable Foundation target. Existing local web prototypes may be described accurately, but authored quests, combat mechanics, collection rewards, connected accounts, and shipping status must not be invented.

## Cards & Arts

Reserve clear sections for Combat, Exploration, Bloom, Nature, Sacred, and Ultimate Arts. Category names alone do not establish powers or rules; leave their definitions and artwork pending until approved.

The source pack adds a purple Signal / glitch VFX staging sheet with the listed Signal Drop, Dead Air, White Noise Walk, Frequency Drain, and Faded concepts. Its character owner is unconfirmed. Neko paw / Dream Pulse is also staging-only; no move rules are supplied. Tarocchi is listed, but its card rules and artwork are not supplied.

## Gallery

Planned categories: Characters, NPCs, Concept Art, Landscapes, Waterfront Sanctuaries, AI Projects.

The gallery now includes staging references for Lyra, the Mayflower crest, and the named world locations, alongside existing project artwork. Location labels remain non-canon until approved. The viewer must remain keyboard operable, closable with Escape, return focus to its trigger, and have a useful caption/alt description.

## Favorite Games

Display an interactive game roster for:

1. Aion 2
2. Infinity Nikki
3. Once Human
4. Dead or Alive Xtreme Venus Vacation
5. Neverness to Everness
6. Arknights: Endfield
7. Dead or Alive 6 / Last Round
8. Zenless Zone Zero
9. The Witcher
10. Aniimo

A complete game card may contain a cover image, description, why Daniel enjoys it, a verified official website link, and screenshots. Only use artwork Daniel supplies or assets that are explicitly licensed for this use. Until then, continue using clearly labeled original unofficial mood illustrations. Do not fabricate screenshots, game logos, playing history, endorsements, or official links.

## DragonAI7

Treat DragonAI7 as Daniel's creative laboratory and blog. Sections may cover AI experiments, worldbuilding, future concepts, creative articles, and character development. Use a blog-style layout and link to the real DragonAI7 site when a destination exists. Clearly separate published articles from ideas and drafts.

## Asset structure

Suggested structure as the library grows:

```text
assets/
  images/
    profile/
    characters/
    npcs/
    games/
    locations/
    gallery/
  icons/
  backgrounds/
```

Suggested owner filenames:

```text
assets/images/profile/daniel-main.jpg
assets/images/characters/youthspark-muse.jpg
assets/images/games/infinity-nikki.jpg
assets/images/backgrounds/sanctuary-hero.jpg
```

Only create and populate these folders as real, suitable assets are ready; do not add empty or fake JPEG files merely to match this tree.

## Owner assets needed

Ask Daniel to provide or approve these before representing them as real project/game imagery:

- **Profile:** Daniel main portrait and alternate portrait
- **Characters:** YOUTHSPARK_Muse; SweeTeez members; MYBLIN9 characters; NPC concepts; future characters
- **Locations:** Waterfront Sanctuary; Mayflower Sanctuary; DragonAI7 environment; fantasy landscapes
- **Games:** favorite-game covers, screenshots, and logos, with permission/licensing confirmation where needed

For assets not supplied yet, use existing original profile/project SVGs and explicit empty states. Do not hotlink external images.

The 2026-12-19 pack now supplies staging-only Lyra portrait and world-location references, plus a crest and VFX sheet. Keep them labeled as staging; do not present them as production art or approved geography.

## Technology and deployment

- HTML5, CSS3, and JavaScript; optional Bootstrap 5 or React + Vite only if the project later needs them.
- Deploy as a static GitHub Pages site.
- No backend required.
- Keep paths compatible with the repository's GitHub Pages project URL.
- Preserve semantic HTML, keyboard access, responsive layouts, and `prefers-reduced-motion` behavior.

## Future roadmap

Not all items are implemented today. Candidate future features:

- Character search
- Rarity and faction filters
- Lore database and timeline
- Achievements
- Interactive map
- Character relationships
- YAML and JSON character downloads

Implement only when there is real content and a clear interaction model. Downloads must represent authored, accurate data, not invented lore.

## Final goal

“A polished fantasy atlas and modern RPG showcase where visitors can understand Mayflower Sanctuary, explore its confirmed character and location concepts, see what is being prototyped, and follow an honest roadmap.”

## Current implementation boundary

This specification is the intended destination, not proof that every game feature is already built. `world-map.html` is the World Portal entry for the 10-region, 50-landmark, 20-route, and 115-quest proposed catalogues. A reusable profile route presents region and character records; browser-local discovery and quest systems remain prototypes. The 2026-12-19 source pack is integrated across gameplay, character, card/art, inventory, gallery, and development-update pages, while staging status and unresolved canon remain explicit. Proposed lore, metrics, character associations, routes, and rewards are not approved canon; the ONE_GAME build has not been independently playtested.