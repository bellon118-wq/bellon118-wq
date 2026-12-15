(() => {
  "use strict";

  const root = new URL("../../", document.currentScript.src);
  const byId = id => document.getElementById(id);
  const storageKey = "mayflower-atlas-visited-v1";
  const svgNS = "http://www.w3.org/2000/svg";
  const svg = byId("location-map");
  const list = byId("location-list");
  const state = { locations: [], regions: [], landmarks: [], routes: [], characters: [], quests: [], selectedId: null, filter: "all", query: "", visited: new Set(), zoom: 1, storageAvailable: true };
  const labels = { world: "World", region: "Region", district: "District", landmark: "Landmark" };

  const svgElement = (name, attributes = {}) => {
    const element = document.createElementNS(svgNS, name);
    Object.entries(attributes).forEach(([key, value]) => element.setAttribute(key, value));
    return element;
  };
  const getLocation = id => state.locations.find(location => location.id === id);
  const text = (id, value) => { byId(id).textContent = value; };
  const loadVisited = () => {
    try {
      const saved = JSON.parse(localStorage.getItem(storageKey) || "[]");
      state.visited = new Set(Array.isArray(saved) ? saved.filter(id => state.locations.some(location => location.id === id)) : []);
      const reduceMotion = localStorage.getItem("mayflower-atlas-reduced-motion-v1") === "true";
      byId("atlas-reduced-motion").checked = reduceMotion;
      document.body.classList.toggle("atlas-reduced-motion", reduceMotion);
    } catch (error) {
      state.visited = new Set();
      state.storageAvailable = false;
    }
  };
  const saveVisited = () => {
    try {
      localStorage.setItem(storageKey, JSON.stringify([...state.visited]));
      return true;
    } catch (error) {
      state.storageAvailable = false;
      text("atlas-status", "This browser cannot save atlas progress. Your current view still works until the page is closed.");
      return false;
    }
  };
  const childrenOf = id => state.locations.filter(location => location.parentLocationId === id);
  const locationName = id => getLocation(id)?.name || "Not recorded";
  const countType = type => state.locations.filter(location => location.locationType === type).length;
  const setCount = (type, count) => document.querySelectorAll(`[data-count="${type}"]`).forEach(node => { node.textContent = String(count); });

  function getTreeLayout() {
    const rootLocation = state.locations.find(location => location.locationType === "world");
    const regions = state.locations.filter(location => location.locationType === "region");
    if (!rootLocation || !regions.length) {
      const roots = state.locations.filter(location => !location.parentLocationId);
      const nodes = [];
      const visit = (location, depth, center) => {
        nodes.push({ location, x: center, y: 80 + depth * 185 });
        childrenOf(location.id).forEach((child, index, children) => {
          const spread = Math.max(220, children.length * 140);
          const x = children.length === 1 ? center : center - spread / 2 + spread * index / (children.length - 1);
          visit(child, depth + 1, x);
        });
      };
      roots.forEach((location, index) => visit(location, 0, roots.length === 1 ? 500 : 170 + 660 * index / (roots.length - 1)));
      return nodes;
    }

    const columnWidth = 220;
    const width = Math.max(1000, regions.length * columnWidth + 100);
    const nodes = [{ location: rootLocation, x: width / 2, y: 55 }];
    let maxRows = 0;
    regions.forEach((region, index) => {
      const x = 110 + index * columnWidth;
      nodes.push({ location: region, x, y: 165 });
      const members = state.locations
        .filter(location => location.regionId === region.id && location.id !== region.id)
        .sort((a, b) => a.locationType.localeCompare(b.locationType) || a.name.localeCompare(b.name));
      maxRows = Math.max(maxRows, members.length);
      members.forEach((location, row) => nodes.push({ location, x, y: 270 + row * 100 }));
    });
    const height = Math.max(570, 350 + maxRows * 100);
    svg.setAttribute("viewBox", `0 0 ${width} ${height}`);
    svg.style.width = `${width}px`;
    svg.style.height = `${height}px`;
    return nodes;
  }

  function renderMap() {
    svg.replaceChildren();
    const layout = getTreeLayout();
    const positions = new Map(layout.map(node => [node.location.id, { x: node.x, y: node.y }]));
    const query = state.query.trim().toLocaleLowerCase();
    const visible = new Set(state.locations.filter(location => {
      const typeMatch = state.filter === "all" || location.locationType === state.filter;
      const textMatch = !query || `${location.name} ${location.description || ""} ${location.lore || location.history || ""}`.toLocaleLowerCase().includes(query);
      return typeMatch && textMatch;
    }).map(location => location.id));
    const connectors = svgElement("g", { "aria-hidden": "true" });
    layout.forEach(({ location }) => {
      const parent = positions.get(location.parentLocationId);
      const child = positions.get(location.id);
      if (!parent || !child || !visible.has(location.id) || !visible.has(location.parentLocationId)) return;
      const mid = (parent.y + child.y) / 2;
      connectors.append(svgElement("path", { class: "atlas-connector atlas-hierarchy-connector", d: `M ${parent.x} ${parent.y + 42} C ${parent.x} ${mid}, ${child.x} ${mid}, ${child.x} ${child.y - 36}` }));
    });
    svg.append(connectors);

    const routeLayer = svgElement("g", { "aria-hidden": "true" });
    state.routes.forEach((route, index) => {
      const from = positions.get(route.fromRegionId);
      const to = positions.get(route.toRegionId);
      if (!from || !to) return;
      const arc = Math.max(20, 38 + (index % 7) * 11);
      routeLayer.append(svgElement("path", {
        class: `atlas-route atlas-route-${route.routeType}${route.discoverableStatus === "hidden" ? " is-hidden-route" : ""}`,
        d: `M ${from.x} ${from.y - 38} Q ${(from.x + to.x) / 2} ${Math.min(from.y, to.y) - arc} ${to.x} ${to.y - 38}`,
        "data-route-id": route.id
      }));
    });
    svg.append(routeLayer);

    layout.forEach(({ location }) => {
      if (!visible.has(location.id)) return;
      const { x, y } = positions.get(location.id);
      const group = svgElement("g", {
        class: "atlas-node",
        "data-location": location.id,
        "data-type": location.locationType,
        role: "button",
        tabindex: "0",
        "aria-pressed": String(location.id === state.selectedId),
        "aria-label": `${location.name}, ${labels[location.locationType] || "Location"}${state.visited.has(location.id) ? ", viewed in this browser" : ", not yet viewed here"}`
      });
      const rect = svgElement("rect", { x: x - 100, y: y - 33, width: 200, height: 66, rx: 5 });
      const dot = svgElement("circle", { class: "node-dot", cx: x - 84, cy: y - 14, r: 5 });
      const name = svgElement("text", { class: "node-name", x: x - 70, y: y - 10 });
      name.textContent = location.name;
      const type = svgElement("text", { class: "node-type", x: x - 70, y: y + 11 });
      type.textContent = labels[location.locationType] || "Type not recorded";
      const visit = svgElement("text", { class: "node-visit", x: x - 70, y: y + 27 });
      visit.textContent = state.visited.has(location.id) ? "VIEWED IN THIS BROWSER" : "";
      group.append(rect, dot, name, type, visit);
      group.addEventListener("click", () => selectLocation(location.id, true));
      group.addEventListener("keydown", event => {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          selectLocation(location.id, true);
        }
      });
      svg.append(group);
    });
  }

  function renderFacts(location) {
    const parent = location.parentLocationId ? locationName(location.parentLocationId) : "No parent entry";
    const region = location.regionId ? locationName(location.regionId) : "No region record";
    const linkedRoutes = Array.isArray(location.travelConnectionIds)
      ? location.travelConnectionIds.map(id => state.routes.find(route => route.id === id)).filter(Boolean)
      : [];
    const travel = linkedRoutes.length
      ? linkedRoutes.map(route => `${route.name} (${route.distanceKm.value} km · ${route.travelTimeMinutes.value} min · danger ${route.dangerRating.value}/5 · proposed)`).join("; ")
      : "No travel links documented";
    const quests = Array.isArray(location.questIds) ? location.questIds : [];
    const linkedQuests = quests.map(id => state.quests.find(quest => quest.id === id)?.title || state.quests.find(quest => quest.id === id)?.name || id);
    const fields = [
      ["Parent record", parent],
      ["Region", region],
      ["Importance", location.importance || "Not recorded"],
      ["Travel links", travel],
      ["NPC count", Number.isInteger(location.npcCount) ? String(location.npcCount) : "Not recorded"],
      ["Quest count", `${Number.isInteger(location.questCount) ? location.questCount : linkedQuests.length} linked · ${state.quests.length} proposed in catalogue`],
      ["Enemy presence", location.enemyPresence || "Not recorded"],
      ["Discoverable status", location.discoverableStatus || "Not recorded in game data"],
      ["Future expansion", location.futureExpansionStatus || "Not recorded"],
      ...(location.locationType === "region" ? [
        ["Population estimate", location.population?.estimatedCount ? `${location.population.estimatedCount.toLocaleString()} · proposed` : "Not recorded"],
        ["Landmarks", (location.landmarkIds || []).map(locationName).join(", ") || "No landmarks linked"],
        ["Discovery baseline", `${location.discoveryPercentage ?? "Not recorded"}% · draft baseline`],
        ["Difficulty", location.difficultyRating ? `${location.difficultyRating}/10 · proposed` : "Not recorded"],
        ["Atmosphere", location.atmosphere || "Not recorded"]
      ] : []),
      ...(location.locationType === "landmark" ? [
        ["Artwork", location.image || location.imageStatus || "Not supplied"],
        ["Discovery rewards", (location.discoveryRewards || []).map(reward => reward.name).join(", ") || "Not recorded"]
      ] : [])
    ];
    const dl = byId("detail-facts");
    dl.replaceChildren();
    fields.forEach(([term, value]) => {
      const row = document.createElement("div");
      const dt = document.createElement("dt");
      const dd = document.createElement("dd");
      dt.textContent = term;
      dd.textContent = value;
      row.append(dt, dd);
      dl.append(row);
    });

    const characterList = byId("detail-characters");
    characterList.replaceChildren();
    const characters = (location.characterIds || []).map(id => state.characters.find(character => character.id === id)).filter(Boolean);
    if (!characters.length) {
      const item = document.createElement("li");
      item.textContent = "No character links are listed for this record.";
      characterList.append(item);
    } else {
      characters.forEach(character => {
        const item = document.createElement("li");
        if (character.profileHref) {
          const link = document.createElement("a");
          link.href = new URL(character.profileHref, root).href;
          link.textContent = character.name;
          item.append(link);
        } else item.textContent = character.name;
        characterList.append(item);
      });
    }
    text("detail-quests", linkedQuests.length ? linkedQuests.join(", ") : "No authored quests are linked in the current data.");

    const historyState = location.history || location.lore
      ? `Draft lore · pending approval: ${location.history || location.lore}`
      : location.historyStatus === "documented" && location.historyNote
        ? `Source note: ${location.historyNote} No historical narrative is recorded.`
        : "No historical narrative is recorded.";
    const eventState = location.eventsStatus === "documented" && location.eventsNote
      ? location.eventsNote
      : "No events are documented.";
    text("detail-history", `${historyState} ${eventState}`);
  }

  function updateProgress() {
    const total = state.locations.length;
    const viewed = state.visited.size;
    const percent = total ? Math.round((viewed / total) * 100) : 0;
    byId("progress-bar").max = String(Math.max(total, 1));
    byId("progress-bar").value = String(viewed);
    text("progress-value", `${percent}%`);
    text("progress-label", `${viewed} of ${total} records viewed · ${state.storageAvailable ? "stored in this browser" : "not saved"}`);
  }

  function selectLocation(id, markVisited) {
    const location = getLocation(id);
    if (!location) return;
    state.selectedId = id;
    if (markVisited) {
      state.visited.add(id);
      saveVisited();
    }
    const selectedRegion = location.locationType === "region" ? location : location.regionId ? getLocation(location.regionId) : null;
    text("focus-rail", location.name);
    text("focus-region", selectedRegion?.name || "Not recorded");
    text("focus-population", selectedRegion?.population?.estimatedCount ? `${selectedRegion.population.estimatedCount.toLocaleString()} · proposed` : "Not recorded");
    const routeCount = (location.travelConnectionIds || []).length;
    text("focus-routes", routeCount ? `${routeCount} proposals` : "Not recorded");
    text("hud-location", location.name);
    text("hud-travel", routeCount ? `${routeCount} proposed routes` : "Not recorded");
    text("detail-title", location.name);
    const contentStatus = location.contentStatus === "proposed-unapproved" || location.approvalStatus === "proposed-unapproved" ? " · proposed draft" : "";
    text("detail-type", `${labels[location.locationType] || "Type not recorded"}${contentStatus}`);
    text("detail-description", location.description || "No description is recorded for this location.");
    const discovery = byId("detail-discovery");
    const viewed = state.visited.has(id);
    discovery.textContent = viewed
      ? "Viewed in this browser · game discovery status not recorded"
      : "Not yet viewed here · game discovery status not recorded";
    discovery.dataset.visited = String(viewed);
    const next = childrenOf(id);
    text("detail-next", next.length
      ? `Suggested next browse: ${next.map(child => child.name).join(", ")}. These are catalogue relationships, not travel directions or objectives.`
      : "No child locations are linked. Browse another catalogue entry; no in-game objective is currently authored.");
    text("next-step", next.length ? "Browse a linked record" : "No objective documented");
    byId("open-location").href = `world-map.html?location=${encodeURIComponent(id)}`;
    byId("open-location").textContent = `Open ${location.name} record ↗`;
    const profileLocation = location.profileHref ? location : selectedRegion;
    const profileLink = byId("open-profile");
    if (profileLocation?.profileHref) {
      profileLink.href = new URL(profileLocation.profileHref, root).href;
      profileLink.textContent = location.locationType === "region" ? `Open ${location.name} regional record ↗` : `Open ${profileLocation.name} regional record ↗`;
      profileLink.hidden = false;
    } else profileLink.hidden = true;
    history.replaceState(null, "", `?location=${encodeURIComponent(id)}`);
    renderFacts(location);
    updateProgress();
    updateList();
  }

  function updateList() {
    const query = state.query.trim().toLocaleLowerCase();
    const matched = state.locations.filter(location => {
      const typeMatch = state.filter === "all" || location.locationType === state.filter;
      const queryMatch = !query || `${location.name} ${location.description || ""} ${location.lore || location.history || ""}`.toLocaleLowerCase().includes(query);
      return typeMatch && queryMatch;
    });
    list.replaceChildren();
    matched.forEach(location => {
      const item = document.createElement("li");
      const button = document.createElement("button");
      button.type = "button";
      button.setAttribute("aria-current", String(location.id === state.selectedId));
      button.append(document.createTextNode(location.name));
      const meta = document.createElement("small");
      meta.textContent = state.visited.has(location.id) ? "Viewed" : labels[location.locationType] || "Location";
      button.append(meta);
      button.addEventListener("click", () => selectLocation(location.id, true));
      item.append(button);
      list.append(item);
    });
    byId("location-empty").hidden = matched.length !== 0;
    renderMap();
  }

  function setFilter(filter) {
    if (filter === "region" && !countType("region")) return;
    state.filter = filter;
    document.querySelectorAll(".atlas-filters [data-filter]").forEach(button => button.setAttribute("aria-pressed", String(button.dataset.filter === filter)));
    document.querySelectorAll(".atlas-tools [data-filter]").forEach(button => {
      if (button.dataset.filter === "landmark") button.setAttribute("aria-pressed", String(filter === "landmark"));
    });
    updateList();
  }

  function setZoom(zoom) {
    state.zoom = Math.max(.85, Math.min(1.35, zoom));
    svg.style.transform = `scale(${state.zoom})`;
    text("zoom-level", `${Math.round(state.zoom * 100)}% · diagram`);
  }

  function bindControls() {
    document.querySelectorAll(".atlas-filters [data-filter]").forEach(button => button.addEventListener("click", () => setFilter(button.dataset.filter)));
    document.querySelectorAll(".atlas-tools [data-filter]").forEach(button => button.addEventListener("click", () => setFilter(button.dataset.filter)));
    byId("location-search").addEventListener("input", event => { state.query = event.target.value; updateList(); });
    byId("zoom-in").addEventListener("click", () => setZoom(state.zoom + .1));
    byId("zoom-out").addEventListener("click", () => setZoom(state.zoom - .1));
    byId("zoom-reset").addEventListener("click", () => setZoom(1));
    byId("clear-atlas-progress").addEventListener("click", () => {
      state.visited.clear();
      saveVisited();
      if (state.selectedId) selectLocation(state.selectedId, false);
      else { updateProgress(); updateList(); }
      text("atlas-status", "Local exploration progress cleared.");
    });
    byId("atlas-reduced-motion").addEventListener("change", event => {
      document.body.classList.toggle("atlas-reduced-motion", event.target.checked);
      try {
        localStorage.setItem("mayflower-atlas-reduced-motion-v1", String(event.target.checked));
      } catch (error) {
        state.storageAvailable = false;
        text("atlas-status", "Motion preference applies to this page, but browser storage is unavailable.");
      }
    });
    window.addEventListener("popstate", () => {
      const id = new URLSearchParams(location.search).get("location");
      if (id && getLocation(id)) selectLocation(id, false);
    });
  }

  async function start() {
    try {
      const [locationsResponse, regionsResponse, landmarksResponse, routesResponse, charactersResponse, questsResponse] = await Promise.all([
        fetch(new URL("assets/data/locations.json?v=world-portal-v3-1", root)),
        fetch(new URL("assets/data/regions.json?v=world-portal-v3-1", root)),
        fetch(new URL("assets/data/landmarks.json?v=world-portal-v3-1", root)),
        fetch(new URL("assets/data/travel-routes.json?v=world-portal-v3-1", root)),
        fetch(new URL("assets/data/characters.json?v=world-portal-v3-1", root)),
        fetch(new URL("assets/data/quests.json?v=world-portal-v3-1", root))
      ]);
      for (const [response, label] of [[locationsResponse, "location"], [regionsResponse, "region"], [landmarksResponse, "landmark"], [routesResponse, "travel route"], [charactersResponse, "character"], [questsResponse, "quest"]]) {
        if (!response.ok) throw new Error(`${label} catalogue request failed (${response.status}).`);
      }
      const [locationsData, regionsData, landmarksData, routesData, charactersData, questsData] = await Promise.all([
        locationsResponse.json(), regionsResponse.json(), landmarksResponse.json(), routesResponse.json(), charactersResponse.json(), questsResponse.json()
      ]);
      if (!Array.isArray(locationsData.locations) || !locationsData.locations.length) throw new Error("The location catalogue contains no usable records.");
      state.regions = Array.isArray(regionsData.regions) ? regionsData.regions : [];
      state.landmarks = Array.isArray(landmarksData.landmarks) ? landmarksData.landmarks : [];
      state.routes = Array.isArray(routesData.routes) ? routesData.routes : [];
      state.characters = charactersData.characters || [];
      state.quests = questsData.quests || [];
      const replacedIds = new Set([...state.regions, ...state.landmarks].map(record => record.id));
      const baseLocations = locationsData.locations.filter(location => !replacedIds.has(location.id));
      const regionLocations = state.regions.map(region => ({
        ...region, locationType: "region", status: "active", parentLocationId: "mayflower-sanctuary",
        mapMarkerId: region.id, regionId: null, importance: "Proposed region · approval pending",
        npcCount: Number.isInteger(region.npcCount) ? region.npcCount : null,
        enemyPresence: "Not defined in draft", discoverableStatus: "proposed", futureExpansionStatus: "proposed",
        historyStatus: "proposed", historyNote: region.history,
        questIds: state.quests.filter(quest => quest.regionId === region.id).map(quest => quest.id)
      }));
      const landmarkLocations = state.landmarks.map(landmark => ({
        ...landmark, locationType: "landmark", status: "active", mapMarkerId: landmark.id,
        characterIds: landmark.associatedCharacterIds, questIds: landmark.associatedQuestIds,
        importance: landmark.importance, enemyPresence: "Not defined in draft",
        discoverableStatus: landmark.discoverableStatus, futureExpansionStatus: "proposed",
        historyStatus: "proposed", history: landmark.lore
      }));
      state.locations = [...baseLocations, ...regionLocations, ...landmarkLocations];
      loadVisited();
      const counts = { all: state.locations.length, world: countType("world"), region: countType("region"), district: countType("district"), landmark: countType("landmark") };
      Object.entries(counts).forEach(([type, count]) => setCount(type, count));
      document.querySelectorAll('.atlas-tool[data-filter="region"]').forEach(button => { button.disabled = counts.region === 0; });
      document.querySelectorAll('[data-quest-count]').forEach(node => { node.textContent = String(state.quests.length); });
      document.querySelectorAll('[data-location-count]').forEach(node => { node.textContent = String(state.locations.length); });
      byId("progress-bar").max = String(state.locations.length);
      bindControls();
      const requested = new URLSearchParams(location.search).get("location");
      const initial = getLocation(requested)?.id || state.locations.find(item => !item.parentLocationId)?.id || state.locations[0].id;
      byId("atlas-app").hidden = false;
      text("atlas-status", state.storageAvailable
        ? `World Portal draft loaded · ${state.regions.length} regions · ${state.landmarks.length} landmarks · ${state.routes.length} route proposals · ${state.quests.length} quest proposals.`
        : `World Portal draft loaded · browser storage is unavailable; visit progress will not persist.`);
      selectLocation(initial, false);
      setZoom(1);
    } catch (error) {
      text("atlas-status", `The atlas could not load its source data: ${error.message} Check the connection and reload the page.`);
      byId("atlas-app").hidden = true;
    }
  }

  start();
})();
