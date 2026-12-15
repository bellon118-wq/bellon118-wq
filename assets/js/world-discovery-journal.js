(() => {
  "use strict";
  const script = document.currentScript;
  const root = script && script.src ? new URL("../../", script.src) : new URL("../../", location.href);
  const discoveryKey = "mayflower-player-discovery-v1";
  const questKey = "mayflower-player-progression-v1";
  const $ = id => document.getElementById(id);
  const element = (tag, className, value) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (value !== undefined) node.textContent = value;
    return node;
  };
  let locations = [];
  let regions = [];
  let landmarks = [];
  let characters = [];
  let quests = [];
  let targets = [];
  let save = { schemaVersion: "1.0.0", playerId: "local-player", updatedAt: new Date().toISOString(), discoveredLocationIds: [], discoveredCollectibleIds: [], history: [] };
  let questSave = { quests: {} };
  let storageAvailable = true;

  function readSave() {
    try {
      const parsed = JSON.parse(localStorage.getItem(discoveryKey) || "null");
      if (parsed && typeof parsed === "object") {
        save = {
          ...save,
          ...parsed,
          discoveredLocationIds: Array.isArray(parsed.discoveredLocationIds) ? parsed.discoveredLocationIds : [],
          discoveredCollectibleIds: Array.isArray(parsed.discoveredCollectibleIds) ? parsed.discoveredCollectibleIds : [],
          history: Array.isArray(parsed.history) ? parsed.history : []
        };
      }
      const progress = JSON.parse(localStorage.getItem(questKey) || "null");
      if (progress && progress.quests && typeof progress.quests === "object") questSave = progress;
    } catch (error) {
      storageAvailable = false;
      $("discoverySaveStatus").textContent = "Local storage unavailable · session only";
      console.warn("Could not read the local World Portal journal:", error);
    }
  }

  function discovered(id) {
    return save.discoveredLocationIds.includes(id);
  }

  function persist() {
    save.updatedAt = new Date().toISOString();
    if (storageAvailable) {
      try {
        localStorage.setItem(discoveryKey, JSON.stringify(save));
        $("discoverySaveStatus").textContent = "Exploration saved in this browser";
      } catch (error) {
        storageAvailable = false;
        $("discoverySaveStatus").textContent = "Storage unavailable · session only";
        console.warn("Could not save World Portal discoveries:", error);
      }
    }
    render();
  }

  function mapLink(id) {
    return `world-map.html?location=${encodeURIComponent(id)}`;
  }

  function regionProgress(region) {
    const regionLandmarks = landmarks.filter(item => item.regionId === region.id);
    const ids = [region.id, ...regionLandmarks.map(item => item.id)];
    const found = ids.filter(discovered).length;
    const relatedQuests = quests.filter(quest => quest.regionId === region.id);
    const completed = relatedQuests.filter(quest => questSave.quests[quest.id]?.status === "completed").length;
    const npcCount = characters.filter(character =>
      (region.characterIds || []).includes(character.id) &&
      (character.description || "").startsWith("Proposed supporting NPC")
    ).length;
    return { regionLandmarks, ids, found, relatedQuests, completed, npcCount, percent: ids.length ? Math.round(found / ids.length * 100) : 0 };
  }

  function renderRegions() {
    const grid = $("regionDiscoveryGrid");
    grid.replaceChildren();
    regions.forEach(region => {
      const progress = regionProgress(region);
      const card = element("article", "location-discovery-card");
      card.append(
        element("span", "inventory-tag", "Proposed region"),
        element("h3", "", region.name),
        element("p", "", region.description)
      );
      const details = element("ul", "region-journal-stats");
      [
        `Exploration: ${progress.percent}% · ${progress.found}/${progress.ids.length} places recorded here`,
        `Landmarks: ${progress.regionLandmarks.length}`,
        `NPCs found: Not tracked · ${progress.npcCount} proposed resident records`,
        `Quests completed: ${progress.completed}/${progress.relatedQuests.length} · local checklist`,
        "Secrets found: Not tracked",
        "Cards obtained: No regional card links recorded"
      ].forEach(line => details.append(element("li", "", line)));
      card.append(details);
      const link = element("a", "chip", "Open region record ↗");
      link.href = region.profileHref || `characters/world-profile.html?region=${encodeURIComponent(region.id)}`;
      card.append(link);
      grid.append(card);
    });
  }

  function render() {
    const foundCount = locations.filter(location => discovered(location.id)).length;
    const percent = locations.length ? Math.round(foundCount / locations.length * 100) : 0;
    $("discoveredCount").textContent = foundCount;
    $("knownCount").textContent = locations.length;
    $("explorationPercent").textContent = `${percent}%`;
    const term = $("locationSearch").value.trim().toLowerCase();
    const filter = $("discoveryFilter").value;
    const rows = targets.map(target => ({ target, location: locations.find(item => item.id === target.locationId) }))
      .filter(row => row.location)
      .filter(row => filter === "all" || (filter === "discovered" ? discovered(row.location.id) : !discovered(row.location.id)))
      .filter(row => !term || [row.location.name, row.location.description, row.location.locationType, row.location.lore].join(" ").toLowerCase().includes(term));
    const grid = $("locationDiscoveryGrid");
    grid.replaceChildren();
    if (!rows.length) {
      const empty = element("article", "panel-card discovery-empty");
      empty.append(element("span", "empty-sigil", "✧"), element("h3", "", locations.length ? "No locations match this filter" : "No discovery targets are available"));
      empty.append(element("p", "muted", locations.length ? "Try another search or progress filter." : "The World Portal catalogues could not supply active discovery locations."));
      grid.append(empty);
    } else rows.forEach(({ target, location }) => {
      const done = discovered(location.id);
      const card = element("article", `location-discovery-card${done ? " is-discovered" : ""}`);
      const top = element("div", "discovery-card-top");
      top.append(element("span", "discovery-symbol", "✧"), element("span", "discovery-status", done ? "Recorded here" : "Unexplored"));
      card.append(top, element("span", "inventory-tag", location.locationType || target.category || "Location"), element("h3", "", location.name), element("p", "", location.description || "Location details have not been added."));
      if (done) {
        const record = save.history.filter(item => item.targetType === "location" && item.targetId === location.id).slice(-1)[0];
        card.append(element("p", "muted", record ? `Recorded ${new Date(record.discoveredAt).toLocaleDateString()}` : "Already in this browser journal"));
      }
      const actions = element("div", "discovery-card-actions");
      if (!done) {
        const button = element("button", "btn", "Record discovery");
        button.type = "button";
        button.addEventListener("click", () => {
          if (discovered(location.id)) return;
          save.discoveredLocationIds.push(location.id);
          save.history.push({ targetType: "location", targetId: location.id, discoveredAt: new Date().toISOString() });
          persist();
        });
        actions.append(button);
      } else actions.append(element("span", "chip", "✓ In this journal"));
      const map = element("a", "chip", "Open World Portal ↗");
      map.href = mapLink(location.id);
      actions.append(map);
      card.append(actions);
      grid.append(card);
    });
    renderRegions();
  }

  async function load() {
    readSave();
    try {
      const names = ["locations", "regions", "landmarks", "discoveries", "characters", "quests"];
      const responses = await Promise.all(names.map(name => fetch(new URL(`assets/data/${name}.json?v=world-portal-v3-1`, root))));
      const failed = responses.find(response => !response.ok);
      if (failed) throw new Error(`World catalogue request failed (${failed.status}).`);
      const [locationData, regionData, landmarkData, discoveryData, characterData, questData] = await Promise.all(responses.map(response => response.json()));
      regions = Array.isArray(regionData.regions) ? regionData.regions : [];
      landmarks = Array.isArray(landmarkData.landmarks) ? landmarkData.landmarks : [];
      characters = Array.isArray(characterData.characters) ? characterData.characters : [];
      quests = Array.isArray(questData.quests) ? questData.quests : [];
      const regionRecords = regions.map(region => ({ ...region, locationType: "region", status: "active" }));
      const landmarkRecords = landmarks.map(landmark => ({ ...landmark, locationType: "landmark", status: "active" }));
      const allRecords = [...(Array.isArray(locationData.locations) ? locationData.locations : []), ...regionRecords, ...landmarkRecords];
      locations = [...new Map(allRecords.map(record => [record.id, record])).values()].filter(record => record.status === "active");
      const ids = new Set(locations.map(record => record.id));
      targets = Array.isArray(discoveryData.locations) ? discoveryData.locations.filter(target => target.status === "active" && ids.has(target.locationId)) : [];
      $("discoveryLoadStatus").textContent = `World Portal connected · ${regions.length} regions · ${landmarks.length} landmarks · ${targets.length} discovery records`;
      render();
    } catch (error) {
      $("discoveryLoadStatus").textContent = "World Portal catalogue unavailable";
      $("locationDiscoveryGrid").replaceChildren(element("article", "panel-card discovery-empty", "The world records could not load. Your local discoveries have not been cleared."));
      $("regionDiscoveryGrid").replaceChildren();
      console.error("World Portal Discovery Journal failed to load:", error);
    }
  }

  $("locationSearch").addEventListener("input", render);
  $("discoveryFilter").addEventListener("change", render);
  $("exportDiscoveries").addEventListener("click", () => {
    const blob = new Blob([JSON.stringify({ ...save, exportedAt: new Date().toISOString() }, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "mayflower-discovery-backup.json";
    document.body.append(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
    $("discoverySaveStatus").textContent = "Discovery backup exported";
  });
  $("resetDiscoveries").addEventListener("click", () => {
    if (!confirm("Reset the exploration record saved in this browser? This will not change inventory or quest progress.")) return;
    save.discoveredLocationIds = [];
    save.discoveredCollectibleIds = [];
    save.history = [];
    save.updatedAt = new Date().toISOString();
    try {
      localStorage.removeItem(discoveryKey);
      storageAvailable = true;
      $("discoverySaveStatus").textContent = "Local discoveries reset";
    } catch (error) {
      $("discoverySaveStatus").textContent = "Could not clear local storage";
    }
    render();
  });
  load();
})();
