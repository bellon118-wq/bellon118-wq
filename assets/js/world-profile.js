(() => {
  "use strict";
  const root = new URL("../../", document.currentScript.src);
  const params = new URLSearchParams(location.search);
  const $ = id => document.getElementById(id);
  const linkToMap = id => `../world-map.html?location=${encodeURIComponent(id)}`;
  const escapeValue = value => value == null || value === "" ? "Not recorded" : String(value);

  function make(tag, className, value) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (value !== undefined) node.textContent = value;
    return node;
  }

  function setFacts(facts) {
    const list = $("profile-facts");
    list.replaceChildren();
    facts.forEach(([label, value]) => {
      const row = document.createElement("div");
      row.append(make("dt", "", label), make("dd", "", value));
      list.append(row);
    });
  }

  function addSection(title, entries, emptyText) {
    const section = make("section", "world-profile-section");
    section.append(make("h2", "", title));
    if (!entries.length) {
      section.append(make("p", "", emptyText));
    } else {
      const list = make("ul", "world-profile-list");
      entries.forEach(entry => {
        const item = document.createElement("li");
        if (entry.href) {
          const anchor = make("a", "", entry.title);
          anchor.href = entry.href;
          item.append(anchor);
        } else item.append(make("strong", "", entry.title));
        if (entry.tag) item.append(make("span", "world-profile-tag", entry.tag));
        if (entry.description) item.append(make("span", "", entry.description));
        if (entry.details) item.append(make("small", "", entry.details));
        list.append(item);
      });
      section.append(list);
    }
    $("profile-sections").append(section);
  }

  function recordLink(id) {
    return linkToMap(id);
  }

  function showRegion(region, data) {
    $("profile-kind").textContent = "Proposed regional record · World Portal";
    $("profile-title").textContent = region.name;
    $("profile-description").textContent = region.description;
    $("profile-approval").textContent = `${region.history} All new regional content, estimates, and associations are pending owner approval.`;
    $("profile-map-link").href = recordLink(region.id);
    $("profile-map-link").textContent = `Open ${region.name} in the World Portal`;
    $("profile-art").textContent = region.artworkStatus || "Regional artwork not supplied.";
    $("profile-art").setAttribute("aria-label", "Regional artwork placeholder. No approved image supplied.");

    const landmarks = data.landmarks.filter(item => item.regionId === region.id);
    const residents = data.characters.filter(item => (region.characterIds || []).includes(item.id));
    const quests = data.quests.filter(item => item.regionId === region.id);
    const routes = data.routes.filter(item => (region.travelConnectionIds || []).includes(item.id));
    let discoveries = {};
    try {
      discoveries = JSON.parse(localStorage.getItem("mayflower-player-discovery-v1") || "{}");
    } catch (error) {
      discoveries = {};
    }
    const found = new Set(discoveries.discoveredLocationIds || []);
    const progressIds = [region.id, ...landmarks.map(item => item.id)];
    const discoveredCount = progressIds.filter(id => found.has(id)).length;
    const progress = progressIds.length ? `${Math.round(discoveredCount / progressIds.length * 100)}% in this browser` : "Not recorded";

    setFacts([
      ["Population", `${region.population.estimatedCount.toLocaleString()} proposed residents`],
      ["Difficulty", `${region.difficultyRating}/10 · proposed`],
      ["Quest records", `${quests.length} proposed · not published game quests`],
      ["Local discovery", progress]
    ]);
    addSection("Landmarks", landmarks.map(item => ({
      title: item.name, href: recordLink(item.id), description: item.description,
      tag: "Proposal", details: item.imageStatus
    })), "No landmarks are linked.");
    addSection("Characters & proposed residents", residents.map(item => ({
      title: item.name, href: item.profileHref ? new URL(item.profileHref, root).href : null,
      description: item.description || item.role || "No profile description supplied.",
      tag: item.contentStatus === "proposed-unapproved" ? "Approval pending" : "Source record"
    })), "No character connections are recorded.");
    addSection("Travel routes", routes.map(route => ({
      title: route.name,
      description: `${route.routeType} · ${route.distanceKm.value} km · ${route.travelTimeMinutes.value} min`,
      tag: `Danger ${route.dangerRating.value}/5 · proposed`,
      details: (route.requirements || []).join(" ")
    })), "No travel routes are linked.");
    addSection("Quest availability", quests.map(quest => ({
      title: quest.title, href: new URL(quest.mapHref, root).href,
      description: quest.summary, tag: `${quest.category} · proposal`
    })), "No quest records are linked.");
    addSection("Creatures & resources", [], "No creatures or harvestable resources have been authored.");
    addSection("Regional media & atmosphere", [
      { title: "Artwork", description: region.artworkStatus },
      { title: "Regional music", description: "No owner-approved regional music supplied." },
      { title: "Weather, wildlife, and events", description: "Not recorded; no world-state simulation is connected." },
      { title: "Atmosphere", description: region.atmosphere, tag: "Proposed" }
    ], "");
  }

  function showCharacter(character, data) {
    const region = data.regions.find(item => item.id === character.currentRegionId);
    const home = [...data.regions, ...data.landmarks].find(item => item.id === character.homeLocationId);
    const landmarks = (character.associatedLandmarkIds || []).map(id => data.landmarks.find(item => item.id === id)).filter(Boolean);
    const quests = (character.associatedQuestIds || []).map(id => data.quests.find(item => item.id === id)).filter(Boolean);
    $("profile-kind").textContent = "Character record · World Portal";
    $("profile-title").textContent = character.name;
    $("profile-description").textContent = character.description || "Existing source record; only documented details are shown.";
    $("profile-approval").textContent = character.contentStatus === "proposed-unapproved"
      ? "Location links, profile fields, and quest associations are proposed, not approved Mayflower canon."
      : "Source notes are retained; game-canon associations remain subject to confirmation.";
    $("profile-map-link").href = recordLink(character.homeLocationId || character.currentRegionId);
    $("profile-map-link").textContent = "Open associated place in World Portal";
    $("profile-art").textContent = character.imageStatus || "No owner-approved portrait supplied.";
    $("profile-art").setAttribute("aria-label", `Portrait placeholder for ${character.name}. No approved image supplied.`);
    setFacts([
      ["Role", escapeValue(character.role)],
      ["Faction", escapeValue(character.faction)],
      ["Current region", `${region?.name || "Not recorded"}${character.currentRegionStatus === "proposed-unapproved" ? " · proposed" : ""}`],
      ["Home location", `${home?.name || "Not recorded"}${character.homeLocationStatus === "proposed-unapproved" ? " · proposed" : ""}`],
      ["Relationships", character.relationshipsStatus || "Not recorded"],
      ["Special arts", "Not supplied"],
      ["Story importance", "Not supplied"],
      ["Background", "Not supplied"]
    ]);
    addSection("Associated landmarks", landmarks.map(item => ({
      title: item.name, href: recordLink(item.id), description: item.description, tag: "Proposed association"
    })), "No landmark associations are recorded.");
    addSection("Associated quests", quests.map(quest => ({
      title: quest.title, href: new URL(quest.mapHref, root).href,
      description: quest.summary, tag: `${quest.category} · proposal`
    })), "No quest associations are recorded.");
    addSection("Relationships", (character.relationshipIds || []).map(id => ({
      title: data.characters.find(item => item.id === id)?.name || id,
      description: "Relationship awaits owner-confirmed source material."
    })), character.relationshipsStatus || "No canonical relationships supplied.");
  }

  async function load() {
    try {
      const names = ["characters", "regions", "landmarks", "travel-routes", "quests"];
      const responses = await Promise.all(names.map(name => fetch(new URL(`assets/data/${name}.json?v=world-portal-v3-1`, root))));
      const failed = responses.find(response => !response.ok);
      if (failed) throw new Error(`Catalogue request failed (${failed.status}).`);
      const [characters, regions, landmarks, routes, quests] = await Promise.all(responses.map(response => response.json()));
      const data = {
        characters: characters.characters || [], regions: regions.regions || [],
        landmarks: landmarks.landmarks || [], routes: routes.routes || [], quests: quests.quests || []
      };
      const regionId = params.get("region");
      const characterId = params.get("character");
      if (regionId) {
        const region = data.regions.find(item => item.id === regionId);
        if (!region) throw new Error("The requested region record is not in the catalogue.");
        showRegion(region, data);
        document.title = `${region.name} | World Portal`;
      } else if (characterId) {
        const character = data.characters.find(item => item.id === characterId);
        if (!character) throw new Error("The requested character record is not in the catalogue.");
        showCharacter(character, data);
        document.title = `${character.name} | World Portal`;
      } else {
        throw new Error("Choose a region or character record from the World Portal.");
      }
      $("world-profile").hidden = false;
      $("profile-status").textContent = "World catalogue connected · proposed details are visibly marked.";
    } catch (error) {
      $("profile-status").textContent = "World record unavailable";
      $("profile-error").hidden = false;
      $("profile-error").textContent = `${error.message} Return to the World Portal and select a valid record.`;
      console.error("World Portal profile failed to load:", error);
    }
  }

  load();
})();
