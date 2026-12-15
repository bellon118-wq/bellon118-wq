import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFT = "proposed-unapproved"

REGION_SEEDS = [
    ("saint-aurelia", "Saint Aurelia", "A cathedral district of rose-stone terraces, sheltered courts, and quiet pilgrimage paths. Its proposed identity centers on caretaking, memory, and shared refuge.", "Draft history: the settlement grew around a bell tower whose keepers offered a night-light to travelers. This original account awaits approval.", 3100, 3, "Bell tones, rose-stone warmth, candlelit cloisters, and measured quiet.", ["seraphina-valebloom", "maelin-voss"]),
    ("valebloom", "Valebloom", "A cultivated waterside region of flowering walks, gardens, and creative gathering places. Muse Harbor and its garden and waterway concepts are provisionally situated here.", "Draft history: gardeners and makers shaped the banks into a public commons. This account is a proposal, not confirmed canon.", 5200, 2, "Petal drift, bright canals, soft lanterns, and an open-air festival mood.", ["youthspark-muse", "pella-rowan"]),
    ("rosewood-forest", "Rosewood Forest", "A deep green woodland of old groves, fern paths, and wind-marked clearings. Proposed trails favor patient exploration.", "Draft history: woodwardens kept trail marks so visitors could return without cutting new paths. Origin and date await approval.", 1800, 4, "Moss, rosewood bark, rain hush, and filtered green light.", ["elaria-thornwatch", "oren-fenn"]),
    ("silvermere", "Silvermere", "A lake country of reed shores, small landings, and reflective uplands. The proposed region connects waterside travel with quiet observation.", "Draft history: lake communities used shore lamps to coordinate crossings. This is a proposed tradition, not a confirmed event.", 2400, 3, "Silver water, cool breezes, reed song, and moonlit reflections.", ["lyra-windmere", "tavi-mere"]),
    ("emerald-bay", "Emerald Bay", "A sheltered coast of piers, tide steps, and market coves. Proposed routes link harbor work with the wider sanctuary.", "Draft history: the bay's first beacon was maintained by rotating crews. No official chronology has been supplied.", 6100, 3, "Salt air, green-blue water, gull calls, and busy morning markets.", ["youthspark-muse", "nella-tide"]),
    ("whispering-marsh", "Whispering Marsh", "A wetland of boardwalks, still pools, and reed islands. Its proposed routes are narrow and weather-sensitive.", "Draft history: marsh guides kept spoken route notes as flood seasons changed safe crossings. This lore is unapproved.", 900, 5, "Mist, reed whispers, luminous insects, and careful footsteps.", ["elaria-thornwatch", "sedge-vale"]),
    ("ancient-bloom-basin", "Ancient Bloom Basin", "A bowl-shaped valley of weathered stone, seed chambers, and overgrown courts. This is a proposed archaeological landscape.", "Draft history: an earlier garden culture built meeting places around seed vaults. Culture, dates, and events require approval.", 1200, 6, "Dusty petals, root-shadowed stone, warm earth, and long echoes.", ["seraphina-valebloom", "corin-moss"]),
    ("moonpetal-highlands", "Moonpetal Highlands", "A highland shelf of observatories, wind passes, and frost-bright flowers. Proposed paths reward preparation and clear weather.", "Draft history: sky-watchers marked seasonal changes for lowland travelers. This practice is a new proposal.", 730, 7, "Thin air, silver grass, star clarity, and cold moonlight.", ["lyra-windmere", "aeli-orn"]),
    ("starfall-reach", "Starfall Reach", "An open upland of beacon points, dark-sky overlooks, and scattered impact-glass. All celestial history here is proposed fiction.", "Draft history: travelers shared sky observations from a common ridge; no starfall event or date is established.", 1500, 6, "Wide night skies, blue dusk, wind-carved grass, and distant lights.", ["lyra-windmere", "vessa-lark"]),
    ("verdant-frontier", "Verdant Frontier", "A borderland of orchard clearings, caravan yards, and new-growth corridors. Its proposed identity is exchange between settled routes and open country.", "Draft history: rest stops were maintained by rotating hosts rather than a single authority. This is draft setting material.", 2800, 4, "Fresh leaves, wayfinding bells, orchard shade, and road dust after rain.", ["elaria-thornwatch", "rowan-kell"]),
]

LANDMARK_SEEDS = [
("saint-aurelia","saint-aurelia-cathedral","Saint Aurelia Cathedral","A rose-stone cathedral with a high nave and lantern court, proposed as the region's principal gathering place.","Draft lore: the western bell sounds clearest when the court is empty.",None),
("saint-aurelia","rose","Rose Sanctuary","A partially collapsed Gothic cathedral ruin with a Rose Window, Angel Statues, Cloister Gardens, Bell Tower, and Crypt; the source profile also describes crystal gardens, waterfalls, moonlight, and a huge Earth in the sky.","Source-backed profile elements are retained. Any additional history is a proposed interpretation.",None),
("saint-aurelia","cloister-of-quiet-bells","Cloister of Quiet Bells","A sheltered walk of small bells and enclosed planting beds beside the cathedral precinct.","Draft lore: each bell marks a different kind of welcome.",None),
("saint-aurelia","pilgrims-star-steps","Pilgrim's Star Steps","A stepped path climbing from the lower square to a star-shaped overlook.","Draft lore: travelers leave an intention at the final landing.",None),
("saint-aurelia","angel-gate-bridge","Angel Gate Bridge","A narrow stone bridge framed by carved wings and weathered lamps.","Draft lore: the lamps signal that the sanctuary is open to visitors.",None),
("valebloom","valebloom-gardens","Valebloom Gardens","Cultivated beds, shaded paths, and shared seed tables along a canal.","Draft lore: gardeners trade planting notes at the first bloom of each season.",None),
("valebloom","cherry-gardens","Cherry Blossom Gardens","Gardens within Muse Harbor, preserving the existing location description.","Draft extension: a quiet side path follows petals toward the water.", "muse-harbor"),
("valebloom","waterways","Digital Waterways","Waterways within Muse Harbor, preserving the existing location description.","Draft extension: small light markers guide visitors along the canal after dusk.","muse-harbor"),
("valebloom","moonpetal-shrine","Moonpetal Shrine","A small open-sided shrine set among pale flowers at the edge of the garden walk.","Draft lore: visitors leave a single unmarked petal rather than a written wish.",None),
("valebloom","muse-harbor-stage","Muse Harbor Stage","An outdoor performance platform facing the canal and its public steps.","Draft lore: performers share the stage by neighborhood invitation.", "muse-harbor"),
("rosewood-forest","rosewood-forest-clearing","Rosewood Forest","A broad forest of rose-barked trees and soft, leaf-covered tracks.","Draft lore: old trail cuts are remembered by their wind sound.",None),
("rosewood-forest","verdant-grove","Verdant Grove","A bright clearing where old trees shelter a ring of new growth.","Draft lore: the grove is tended collectively; no named founder is established.",None),
("rosewood-forest","foxglove-crossing","Foxglove Crossing","A footbridge over a shallow woodland stream, bordered by wild foxglove.","Draft lore: a trail marker points toward the safest return path.",None),
("rosewood-forest","dewthread-falls","Dewthread Falls","A narrow fall that runs through a cleft in the forest rock.","Draft lore: the mist forms a short-lived silver thread at sunrise.",None),
("rosewood-forest","thornwatch-glade","Thornwatch Glade","A sheltered glade at the forest edge, proposed as a trail-watch post.","Draft lore: watchers leave route notes for the next traveler.",None),
("silvermere","silvermere-lake","Silvermere Lake","A clear, broad lake with reed-fringed shallows and distant landing lights.","Draft lore: lake pilots use the mountain reflection to judge weather.",None),
("silvermere","glassboat-pier","Glassboat Pier","A timber landing for small passenger boats and fishing craft.","Draft lore: its name refers to still water beneath the pier, not a known vessel.",None),
("silvermere","moonwell-inlet","Moonwell Inlet","A sheltered inlet where pale stones show through the water at night.","Draft lore: a quiet current circles the inlet before turning toward open water.",None),
("silvermere","mirrorstone-ledge","Mirrorstone Ledge","A flat overlook above the lake, used as a rest point on the upland path.","Draft lore: travelers compare reflections here to mark a season.",None),
("silvermere","reedlight-island","Reedlight Island","A low island reached by boat, ringed with reeds and a wayfinding lantern.","Draft lore: visiting crews relight the lantern; no keeper is canonically named.",None),
("emerald-bay","emerald-bay-coast","Emerald Bay","A sheltered green-blue bay with a public quay and working coves.","Draft lore: its color comes from shallow seagrass shelves; no magical cause is established.",None),
("emerald-bay","saltglass-lighthouse","Saltglass Lighthouse","A coastal beacon built from pale stone and sea-worn glass.","Draft lore: its lens is maintained by a shared harbor rota.",None),
("emerald-bay","gullsong-market","Gullsong Market","A morning market of net menders, boatwrights, and provision stalls.","Draft lore: vendors announce opening with a call-and-answer song.",None),
("emerald-bay","tidebell-arch","Tidebell Arch","A stone arch at the quay, hung with small tide bells.","Draft lore: the bells sound when the channel current turns.",None),
("emerald-bay","pearlcurrent-jetty","Pearlcurrent Jetty","A low jetty extending toward the calmer inner water.","Draft lore: boats tie here while waiting for a safe crossing window.",None),
("whispering-marsh","whispering-marsh-wetlands","Whispering Marsh","A wetland of shallow channels, reed beds, and pockets of firm ground.","Draft lore: overlapping reed sounds inspired its name; no speaking entity is confirmed.",None),
("whispering-marsh","cormorant-boardwalk","Cormorant Boardwalk","A raised timber path connecting two dry rises through the marsh.","Draft lore: a cormorant marker points toward the safer direction after rain.",None),
("whispering-marsh","hushwater-pool","Hushwater Pool","A still pool screened by tall reeds and low willow branches.","Draft lore: visitors pause here to hear the wind settle.",None),
("whispering-marsh","pale-reed-cairn","Pale Reed Cairn","A low cairn set on an island of firm ground.","Draft lore: its stones are replaced after seasonal floods.",None),
("whispering-marsh","firefly-copse","Firefly Copse","A small group of trees where fireflies gather above the wet ground.","Draft lore: the light pattern may serve as a wayfinding cue.",None),
("ancient-bloom-basin","ancient-bloom-ruins","Ancient Bloom Ruins","Weathered foundations and overgrown courts gathered around a sealed seed chamber.","Draft lore: builders designed the courts for communal seed keeping; all dates and civilization details are proposed.",None),
("ancient-bloom-basin","rootcrown-vault","Rootcrown Vault","A stone doorway partly surrounded by mature roots; the interior is undesigned.","Draft lore: the vault may have protected planting records; contents remain unspecified.",None),
("ancient-bloom-basin","bloomkeepers-ring","Bloomkeepers' Ring","A circular court with twelve empty stone sockets around a central bed.","Draft lore: each socket may have held a seasonal marker.",None),
("ancient-bloom-basin","petalstone-court","Petalstone Court","A paved court where carved petals guide rainwater toward the gardens.","Draft lore: the drainage pattern may encode a planting calendar.",None),
("ancient-bloom-basin","seedvault-steps","Seedvault Steps","A stepped descent ending at a sealed archive threshold.","Draft lore: the steps may have been designed to sit above a flood line.",None),
("moonpetal-highlands","moonpetal-highlands-shelf","Moonpetal Highlands","An open upland shelf of silver grasses, wind passes, and frost-bright blooms.","Draft lore: highland flowers open under moonlight; this is poetic proposal, not fact.",None),
("moonpetal-highlands","cloudstep-pass","Cloudstep Pass","A mountain path between two sheltered ledges.","Draft lore: cairns at the pass are aligned with a safer descent.",None),
("moonpetal-highlands","silverwind-observatory","Silverwind Observatory","A roofless lookout with a low circular platform for sky watching.","Draft lore: observers leave changing sky notes in a weatherproof cabinet.",None),
("moonpetal-highlands","frostpetal-tor","Frostpetal Tor","A pale rock rise above a field of hardy highland flowers.","Draft lore: a small bronze chime signals a clear horizon.",None),
("moonpetal-highlands","bellwether-perch","Bellwether Perch","A wind shelter built into the lee of a ridge.","Draft lore: travelers listen for a hanging bell before crossing the exposed path.",None),
("starfall-reach","starfall-observatory","Starfall Observatory","A dark-sky platform above the reach, with fixed sighting posts and a low shelter.","Draft lore: observers share seasonal sky records; no impact event is asserted.",None),
("starfall-reach","cometglass-shore","Cometglass Shore","A strand of dark and pale glass-like stones along an inland shore.","Draft lore: stones are proposed as weathered mineral glass, not confirmed star fragments.",None),
("starfall-reach","fallen-star-grove","Fallen-Star Grove","A grove of short trees surrounding an open circle of ground.","Draft lore: a light-seeking plant grows at the grove's edge; species await approval.",None),
("starfall-reach","duskward-beacon","Duskward Beacon","A low beacon tower facing the western path.","Draft lore: the beacon is lit at dusk when the high route is safe.",None),
("starfall-reach","skyloom-causeway","Skyloom Causeway","A raised stone walk across a shallow, windswept basin.","Draft lore: repeating arches frame familiar constellations from the path.",None),
("verdant-frontier","explorers-rest","Explorer's Rest","A roadside inn-yard with covered benches, water barrels, and a shared notice board.","Draft lore: every traveler may leave one useful route note for the next visitor.",None),
("verdant-frontier","sunward-orchard","Sunward Orchard","An orchard on a warm slope, with a public path between the rows.","Draft lore: the orchard is tended by a rotating neighborhood crew.",None),
("verdant-frontier","rootbridge-crossing","Rootbridge Crossing","A footpath over a stream, supported by living roots and timber rails.","Draft lore: the crossing is checked after storms by the nearest waystation.",None),
("verdant-frontier","dawnwell-spring","Dawnwell Spring","A freshwater spring beside a small stone shelter.","Draft lore: the spring marks a first stop on the eastern caravan route.",None),
("verdant-frontier","threewind-caravanserai","Threewind Caravanserai","A broad yard where three approach roads meet beneath a sheltered roof.","Draft lore: hosts keep a common board of route conditions and open beds.",None),
]

NPC_SEEDS = [
("maelin-voss","Maelin Voss","Archive guide and quest giver",0,"pilgrims-star-steps"),
("pella-rowan","Pella Rowan","Seed merchant and quest giver",1,"valebloom-gardens"),
("oren-fenn","Oren Fenn","Trail warden and quest giver",2,"thornwatch-glade"),
("tavi-mere","Tavi Mere","Boatwright and route guide",3,"glassboat-pier"),
("nella-tide","Nella Tide","Harbor provisions keeper and quest giver",4,"gullsong-market"),
("sedge-vale","Sedge Vale","Marsh herbalist and trail guide",5,"cormorant-boardwalk"),
("corin-moss","Corin Moss","Ruin guide and quest giver",6,"ancient-bloom-ruins"),
("aeli-orn","Aeli Orn","Sky-chart keeper and quest giver",7,"silverwind-observatory"),
("vessa-lark","Vessa Lark","Beacon tender and route guide",8,"duskward-beacon"),
("rowan-kell","Rowan Kell","Caravan quartermaster and provisions keeper",9,"threewind-caravanserai"),
]

MAJOR = [
{"id":"lyra-windmere","name":"Lyra Windmere","role":"Not confirmed","faction":None,"currentRegionId":"silvermere","homeLocationId":"silvermere-lake","associatedLandmarkIds":["silvermere-lake","mirrorstone-ledge"],"profileHref":"characters/world-profile.html?character=lyra-windmere"},
{"id":"seraphina-valebloom","name":"Seraphina Valebloom","role":"Cathedral Guardian (source label; canon unconfirmed)","faction":None,"currentRegionId":"saint-aurelia","homeLocationId":"saint-aurelia-cathedral","associatedLandmarkIds":["saint-aurelia-cathedral","rose","cloister-of-quiet-bells"],"profileHref":"characters/world-profile.html?character=seraphina-valebloom"},
{"id":"elaria-thornwatch","name":"Elaria Thornwatch","role":"Not confirmed","faction":None,"currentRegionId":"rosewood-forest","homeLocationId":"thornwatch-glade","associatedLandmarkIds":["rosewood-forest-clearing","thornwatch-glade"],"profileHref":"characters/world-profile.html?character=elaria-thornwatch"},
]

MAIN_SPECS = [
("A Lantern for the Quiet Gate","Set a first welcome light at the cathedral approach and record who answers its signal.",0,0,"seraphina-valebloom"),
("Petals Along the Waterline","Trace the garden canal and restore the missing wayfinding marks.",1,0,"youthspark-muse"),
("The Name Beneath the Moss","Compare old trail marks and recover their proposed place-name.",2,4,"elaria-thornwatch"),
("Silvermere's Second Reflection","Follow a changing reflection from the pier to the lake's sheltered edge.",3,0,"lyra-windmere"),
("Harbor Lights, Shared","Coordinate a safe evening signal between the bay's public landings.",4,1,"youthspark-muse"),
("The Quietwater Ledger","Gather marsh route notes before a proposed high-water crossing.",5,0,"elaria-thornwatch"),
("A Seed Vault Opens","Compare the basin's stone marks and decide what the sealed chamber may hold.",6,0,"seraphina-valebloom"),
("Moonpetal's High Signal","Carry a weather note from the observatory to the sheltered pass.",7,2,"lyra-windmere"),
("The Starfall Register","Bring sky observations together without declaring a cause for the glass stones.",8,0,"lyra-windmere"),
("The Green Road Promise","Join the frontier waystations in writing a common travel notice.",9,0,"elaria-thornwatch"),
("A Bell Between Shores","Compare the cathedral and lake signals to plan a shared visitor route.",0,2,"seraphina-valebloom"),
("The Missing Route Board","Find the trail board removed from the Valebloom canal walk.",1,4,"youthspark-muse"),
("Four Wards of the Bloom","Visit four public gardens and record their different ways of welcoming visitors.",2,1,"elaria-thornwatch"),
("A Current Without Water","Investigate a route marker whose description conflicts with the shoreline.",3,2,"lyra-windmere"),
("The Cartographer's Promise","Reconcile two traveler ledgers before publishing a route guide.",4,2,"youthspark-muse"),
("The Unopened Gate","Determine whether the root-framed doorway is safe; do not enter the sealed interior.",6,1,"seraphina-valebloom"),
("Assembly of Waypoints","Collect regional route notices and prepare a draft portal index.",9,4,"elaria-thornwatch"),
("The Borrowed Beacon","Return a misplaced beacon lens to its proposed harbor keeper.",4,1,"youthspark-muse"),
("The City Beneath Petals","Map visible foundations while separating observation from interpretation.",6,3,"seraphina-valebloom"),
("A Map of Listening","Compare wind, water, and bell notes at three regions.",8,3,"lyra-windmere"),
("The Final Compass","Bring verified direction notes to the frontier crossing and leave unknown bearings blank.",9,2,"elaria-thornwatch"),
("When the Tide Turns","Use the harbor's proposed tide signals to plan an evening passage.",4,3,"youthspark-muse"),
("The Thorn Boundary","Walk the forest edge and agree where the maintained path ends.",2,4,"elaria-thornwatch"),
("Threads of the Sanctuary","Connect public route notes without treating a parent record as a road.",0,3,"seraphina-valebloom"),
("A World Opened","Publish a draft travel folio with unapproved details clearly marked.",9,4,"youthspark-muse"),
]
SIDE_SPECS = [
[("The Bell Note Returned","Return a loose music note to the cloister ledger."),("Three Missing Rosettes","Find the garden markers removed from the cathedral walk."),("Lantern Oil for the Steps","Deliver a proposed supply list to the star steps."),("A Pilgrim's Unsent Letter","Carry an unsealed letter to the public notice board."),("Dust from the Rose Window","Record the window's visible condition for the caretaker.")],
[("A Basket for the Canal","Bring seed baskets from the garden to the water steps."),("The Stage's Spare Ribbon","Find the ribbon used to mark an open performance space."),("A Name for the New Bed","Collect suggestions for a garden plot."),("Petals in the Notice Box","Sort garden notes before the next gathering."),("The Lanterns Along Muse Harbor","Check the public lantern list before dusk.")],
[("Foxglove Footpath","Clear fallen branches from the marked crossing."),("A Warden's Missing Mapcase","Find the empty case beside the forest trail."),("Dewthread at Dawn","Record the falls' flow at first light."),("A Grove for New Growth","Carry seedlings to the shared grove."),("Thornwatch's Trail Notes","Copy maintained-path notices to the glade board.")],
[("A Boat's Quiet Mooring","Help the pier crew make room for a visiting skiff."),("Reeds for the Landing","Gather fallen reeds for the lake-side shelter."),("The Inlet's Pale Stones","Count visible stones at low water."),("A Lantern on Reedlight","Bring a replacement lantern to the island landing."),("A View from Mirrorstone","Deliver a traveler's note from the overlook.")],
[("Gullsong's Empty Stall","Find a temporary market holder for the vacant stall."),("Saltglass Lens Cloth","Deliver clean cloth to the lighthouse keeper."),("A Bell for the Inner Quay","Check which tidebell needs repair."),("Pearlcurrent's Lost Oar","Return a marked oar to its boat crew."),("Provisions Before the Crossing","Prepare a draft harbor provisions list.")],
[("A Boardwalk in Need","List planks to replace after a wet-season walk."),("The Hushwater Jar","Return a water jar left beside the pool."),("Pale Stones, Properly Stacked","Reset the cairn after a heavy rain."),("Firefly Count at Dusk","Record an observation without disturbing the copse."),("Sedge's Herb Bundle","Deliver a labeled bundle to the marsh shelter.")],
[("A Court of Loose Petals","Clear the visitor path without entering the vault."),("The Rootcrown Rubbing","Make a paper rubbing of the outer doorway marks."),("Twelve Empty Sockets","Record the ring's visible stone sockets."),("Water Along Petalstone","Check the court's rain channel after a shower."),("A Safe Stair Notice","Add a caution note beside the steps.")],
[("Cloudstep's Wind Flag","Replace a torn weather flag at the pass."),("A Note for Silverwind","Carry a sky log to the observatory."),("Frostpetal's Footpath","Mark icy patches on the tor approach."),("Bellwether's Loose Hinge","Bring a hinge pin to the ridge shelter."),("A Warm Blanket at the Pass","Deliver a folded blanket to the highland rest point.")],
[("The Shore's Glass Ledger","Record shapes and colors on the cometglass strand."),("A Grove in the Dusk","Replace a fallen marker at the grove edge."),("Duskward's Wick","Carry a weather-safe wick to the beacon."),("Skyloom's Missing Stone","Find a loose causeway stone near the path."),("A Clear Night Notice","Post a sky-viewing notice at the overlook.")],
[("Explorer's Rest Noticeboard","Replace the worn route board at the inn-yard."),("Sunward's Empty Crate","Return an orchard crate to the grower."),("Rootbridge After Rain","Inspect the crossing rails after a storm."),("Dawnwell's Clean Cup","Bring clean cups to the spring shelter."),("Threewind's Guest Ledger","Copy the caravan-yard arrival notes.")],
]
CHARACTER_SPECS = {
"lyra-windmere":[("A Chart for Silvermere","Compare pier and overlook bearings, leaving unknown distances blank.",3,0),("Windward Message","Carry a sealed route note between two lake landings.",3,4),("The Moonpetal Observation","Copy a sky observation to the highland journal.",7,2),("A Quiet Crossing","Help a traveler choose a sheltered Silvermere crossing.",3,1),("The Starfall Margin","Add an unanswered question to the observatory register.",8,0)],
"seraphina-valebloom":[("The Cathedral's Open Door","Prepare a proposed visitor notice for the cathedral approach.",0,0),("A Ledger for the Cloister","Sort caretaker notes without assigning unconfirmed history.",0,1),("The Bell's Second Answer","Compare cathedral bell notes with the public square.",0,2),("Rose Sanctuary's Outer Walk","Document the visible garden path around the ruin.",0,1),("A Guardian's Guest List","Collect names for a draft sanctuary welcome roster.",6,0)],
"elaria-thornwatch":[("Thornwatch's Trail Mark","Check the maintained path from the glade to Foxglove Crossing.",2,4),("A Fernbound Detour","Record a safe detour around a fallen tree.",2,2),("Two Groves, One Note","Compare planting notes at Rosewood and Verdant Grove.",2,1),("The Warden's Shared Ledger","Copy trail observations for the next watch.",9,2),("Beyond the Marked Path","Mark where a proposed route should stop until surveyed.",5,1)],
"youthspark-muse":[("An Idea for the Harbor Walk","Gather visitors' suggestions for a welcoming canal loop.",1,1),("Petal Prompts","Turn garden suggestions into a shared notice-board activity.",1,0),("The Stage's Open Invitation","Prepare a draft invitation for the public stage.",1,4),("Signals Along the Waterway","Check that proposed light markers are legible.",4,3),("A Story Shared at Gullsong","Collect voluntary story prompts at the market.",4,2)],
}
EXPLORATION_SPECS = [
("Saint Aurelia: Bellcourt Survey","Record public paths and visible bell points around the cathedral.",0,0),("Valebloom: Canal Loop Survey","Walk and record the proposed garden-to-canal loop.",1,1),("Rosewood: Maintained Trail Survey","Mark the maintained path and safe return points.",2,4),("Silvermere: Shoreline Survey","Record public landings without estimating the full lake extent.",3,0),("Emerald Bay: Quay Survey","List public piers, market approaches, and beacon points.",4,0),("Whispering Marsh: Boardwalk Survey","Record boardwalk junctions and firm-ground rests.",5,1),("Ancient Bloom: Outer Court Survey","Map the visible approach and sealed thresholds only.",6,0),("Moonpetal: Pass Survey","Record sheltered ledges and exposed sections of the high route.",7,1),("Starfall: Dark-Sky Survey","Note safe viewing points and keep origin theories separate.",8,0),("Verdant: Waystation Survey","Check the three caravan approaches and their notice boards.",9,4)]
HIDDEN_SPECS = [
("The Third Chime","Listen for a third bell note at the cathedral court; no mechanism is assumed.",0,2),("The Garden's Unmarked Gate","Find the garden path missing from the draft canal guide.",1,3),("A Foxglove Facing North","Locate the flower marker mentioned in an unsigned trail note.",2,2),("The Lake's Still Hour","Visit Moonwell Inlet when still and compare shore lights.",3,2),("The Tidebell Without a Rope","Inspect the arch bell with no visible pull cord.",4,3),("A Reed Path in the Mist","Follow pale reeds to a dry rise without leaving the boardwalk.",5,3),("The Empty Thirteenth Mark","Look for a missing marker at the ring; do not enter the vault.",6,2),("The Wind That Turns Twice","Compare two weather flags at Cloudstep Pass before crossing.",7,1),("A Glass Stone at Dusk","Find a shore stone that changes color; no celestial origin is asserted.",8,1),("The Notice Behind the Notice","Check the back of the oldest route board at Explorer's Rest.",9,0)]

def slug(value):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-")

regions = []
for rid, name, desc, history, population, difficulty, atmosphere, character_ids in REGION_SEEDS:
    regions.append({"id":rid,"name":name,"description":desc,"history":history,
      "population":{"estimatedCount":population,"unit":"residents","status":DRAFT},
      "travelConnectionIds":[],"landmarkIds":[],"characterIds":character_ids,"questCount":0,
      "profileHref":"characters/world-profile.html?region="+rid,
      "discoveryPercentage":0,"difficultyRating":difficulty,"artwork":None,
      "artworkStatus":"Awaiting owner-approved original regional artwork; no map image is implied.",
      "atmosphere":atmosphere,"contentStatus":DRAFT,
      "progressNote":"0% is a proposed fresh-save baseline, not a measured player record."})
landmarks=[]
for rid,lid,name,desc,lore,parent in LANDMARK_SEEDS:
    r=next(item for item in regions if item["id"]==rid)
    landmarks.append({"id":lid,"name":name,"regionId":rid,"parentLocationId":parent or rid,
      "description":desc,"lore":lore,"image":None,
      "imageStatus":"Awaiting owner-approved original landmark artwork; no borrowed game art or fabricated screenshot is used.",
      "associatedCharacterIds":list(r["characterIds"]),"associatedQuestIds":[],"travelConnectionIds":[],
      "discoveryRewards":[{"id":"draft-codex-"+lid,"name":"Field note: "+name,
        "description":"Proposed journal entry only; not an inventory item or granted reward.","contentStatus":DRAFT}],
      "discoverableStatus":"undiscovered","importance":"Proposed location importance; owner approval pending.",
      "difficultyRating":r["difficultyRating"],"contentStatus":DRAFT})

character_records=[]
for c in MAJOR:
    character_records.append({**c,"status":"Proposed","faction":"Not confirmed","contentStatus":DRAFT,
      "description":"Portal placement is a proposed association only. Biography, abilities, faction, and story role require owner confirmation.",
      "associatedQuestIds":[],"relationshipIds":[],
      "relationshipsStatus":"No canonical relationships supplied; none are asserted.",
      "currentRegionStatus":DRAFT,"homeLocationStatus":DRAFT,"image":None,
      "imageStatus":"No owner-approved portrait supplied."})
for cid,name,role,ri,home in NPC_SEEDS:
    character_records.append({"id":cid,"name":name,"role":role,"status":"Proposed","faction":"Not confirmed",
      "currentRegionId":REGION_SEEDS[ri][0],"homeLocationId":home,
      "associatedLandmarkIds":[home],"associatedQuestIds":[],"relationshipIds":[],
      "relationshipsStatus":"No relationships authored.","currentRegionStatus":DRAFT,
      "homeLocationStatus":DRAFT,"contentStatus":DRAFT,"approvalStatus":DRAFT,
      "description":"Proposed supporting NPC; name, role, dialogue, and quest-giver function await owner approval.",
      "profileHref":None,"image":None,"imageStatus":"No portrait supplied."})

quests=[]
def add_quest(category,title,summary,ri,li,char_ids=None,visibility="public",prereq=None):
    rid=REGION_SEEDS[ri][0]; landmark=landmarks[ri*5+li]; qid="quest-"+slug(title)
    chars=list(char_ids or [REGION_SEEDS[ri][7][0]])
    quests.append({"id":qid,"title":title,"category":category,"status":"available",
      "contentStatus":DRAFT,"regionId":rid,"locationIds":[rid,landmark["id"]],
      "characterIds":chars,"prerequisiteQuestIds":list(prereq or []),"visibility":visibility,
      "summary":summary,"recommendedLevel":max(1,REGION_SEEDS[ri][5]+(category in ("main","hidden"))),
      "objectives":[{"id":qid+"-objective","type":"complete","description":"Complete this proposed story lead: "+summary,"requiredCount":1}],
      "rewards":[{"id":"draft-reward-"+slug(title),"name":"Field note: "+title,
        "description":"Proposed narrative keepsake only; no inventory item is granted.","contentStatus":DRAFT}],
      "mapHref":"world-map.html?location="+landmark["id"]})
for i,(title,summary,ri,li,cid) in enumerate(MAIN_SPECS):
    add_quest("main",title,summary,ri,li,[cid],prereq=["quest-"+slug(MAIN_SPECS[i-1][0])] if i else [])
for ri,items in enumerate(SIDE_SPECS):
    npc=NPC_SEEDS[ri][0]
    for j,(title,summary) in enumerate(items):
        add_quest("side",title,summary,ri,j,[npc])
for cid,items in CHARACTER_SPECS.items():
    for title,summary,ri,li in items: add_quest("character",title,summary,ri,li,[cid])
for title,summary,ri,li in EXPLORATION_SPECS: add_quest("exploration",title,summary,ri,li)
for title,summary,ri,li in HIDDEN_SPECS: add_quest("hidden",title,summary,ri,li,visibility="secret")

route_specs = [
("aurelia-valebloom-road","Aurelia–Valebloom Pilgrim Road",0,1,"road",14,35,1,"known","No draft gate; verify the surface and distance."),
("valebloom-rosewood-trail","Valebloom–Rosewood Fern Trail",1,2,"forest-trail",11,45,2,"known","Stay on the marked trail in the draft route."),
("rosewood-silvermere-road","Rosewood–Silvermere Canopy Road",2,3,"road",18,50,2,"known","No draft gate; daylight travel proposed."),
("silvermere-emerald-waterway","Silvermere–Emerald Bay Waterway",3,4,"waterway",23,70,3,"known","Boat passage proposed; weather check required."),
("emerald-marsh-boardwalk","Emerald Bay–Whispering Marsh Boardwalk",4,5,"sanctuary-path",16,65,3,"known","Use raised path; high-water closure proposed."),
("marsh-bloom-roottrail","Whispering Marsh–Ancient Bloom Root Trail",5,6,"forest-trail",12,55,4,"known","Guide recommended in the draft route."),
("bloom-moonpetal-pass","Ancient Bloom–Moonpetal Pass",6,7,"road",21,80,5,"known","Weather window and warm gear proposed."),
("moonpetal-starfall-ridge","Moonpetal–Starfall Ridge Path",7,8,"forest-trail",17,75,5,"known","Clear-weather crossing proposed."),
("starfall-verdant-way","Starfall–Verdant Way",8,9,"road",19,60,3,"known","No draft gate; check the beacon notice."),
("verdant-aurelia-sanctuary-path","Verdant–Aurelia Sanctuary Path",9,0,"sanctuary-path",15,45,2,"known","No draft gate; public footpath proposed."),
("aurelia-rosewood-orchard-way","Aurelia–Rosewood Orchard Way",0,2,"road",20,55,2,"known","No draft gate; daylight travel proposed."),
("valebloom-silvermere-canal","Valebloom–Silvermere Canal",1,3,"waterway",25,85,3,"known","Boat and current conditions proposed."),
("rosewood-marsh-reedtrail","Rosewood–Whispering Marsh Reed Trail",2,5,"forest-trail",13,60,4,"known","Local guide proposed; boardwalk only."),
("silvermere-moonpetal-highroad","Silvermere–Moonpetal High Road",3,7,"road",22,90,5,"known","Weather window and warm gear proposed."),
("emerald-verdant-coastroad","Emerald–Verdant Coast Road",4,9,"road",24,75,3,"known","No draft gate; check tide notices."),
("muse-harbor-waterway","Muse Harbor Canal Passage",1,4,"waterway",9,30,1,"known","Small craft proposed; no equipment canonized."),
("rose-sanctuary-cloister-walk","Rose Sanctuary Cloister Walk",0,1,"sanctuary-path",3,12,1,"known","Public access status requires confirmation."),
("hidden-rootcrown-passage","Hidden Rootcrown Passage",6,9,"secret-route",8,40,5,"hidden","Proposed discovery clue; sealed until lore approval."),
("hidden-moonwell-cut","Hidden Moonwell Cut",3,8,"secret-route",7,35,4,"hidden","Proposed discovery clue; route existence is unconfirmed."),
("whispering-cove-ferry","Whispering Marsh–Emerald Cove Ferry",5,4,"waterway",10,45,4,"hidden","Proposed seasonal boat connection; unlock condition unapproved."),
]
routes=[]
for rid,name,a,b,kind,dist,mins,danger,discover,req in route_specs:
    routes.append({"id":"route-"+rid,"name":name,"fromRegionId":REGION_SEEDS[a][0],
      "toRegionId":REGION_SEEDS[b][0],"routeType":kind,
      "distanceKm":{"value":dist,"status":DRAFT},"travelTimeMinutes":{"value":mins,"status":DRAFT},
      "dangerRating":{"value":danger,"scale":"1-5","status":DRAFT},
      "discoverableStatus":discover,"requirements":[req],"contentStatus":DRAFT})
for r in regions:
    r["travelConnectionIds"]=[route["id"] for route in routes if r["id"] in (route["fromRegionId"],route["toRegionId"])]
    r["landmarkIds"]=[lm["id"] for lm in landmarks if lm["regionId"]==r["id"]]
for lm in landmarks:
    lm["travelConnectionIds"]=next(r["travelConnectionIds"] for r in regions if r["id"]==lm["regionId"])
for quest in quests:
    next(r for r in regions if r["id"]==quest["regionId"])["questCount"]+=1
    for lm in landmarks:
        if lm["id"] in quest["locationIds"]: lm["associatedQuestIds"].append(quest["id"])
    for char in character_records:
        if char["id"] in quest["characterIds"]: char["associatedQuestIds"].append(quest["id"])

chars_data=json.loads((ROOT/"assets/data/characters.json").read_text(encoding="utf-8"))
generated_ids={item["id"] for item in MAJOR}|{item[0] for item in NPC_SEEDS}
existing=[character for character in chars_data["characters"] if character["id"] not in generated_ids]
for char in existing:
    if char["id"]=="youthspark-muse":
        char.update({"currentRegionId":"valebloom","currentRegionStatus":DRAFT,
          "associatedLandmarkIds":["cherry-gardens","waterways","muse-harbor-stage"],
          "associatedQuestIds":[quest["id"] for quest in quests if char["id"] in quest["characterIds"]],"relationshipIds":[],
          "profileHref":"characters/youthspark-muse.html",
          "relationshipsStatus":"No canonical in-world relationships supplied.",
          "worldPortalLinksStatus":DRAFT})
all_chars=existing+character_records
for char in all_chars:
    char.setdefault("currentRegionId",None);char.setdefault("homeLocationId",None)
    char.setdefault("associatedLandmarkIds",[]);char.setdefault("associatedQuestIds",[])
    char.setdefault("relationshipIds",[]);char.setdefault("relationshipsStatus","No canonical relationships supplied.")
    char.setdefault("worldPortalLinksStatus",DRAFT if char["id"]!="daniel-bellon" else "creator-profile-not-game-character")
chars_data.update({"characters":all_chars,"schemaVersion":"2.0.0","worldPortalContentStatus":DRAFT})

loc_data=json.loads((ROOT/"assets/data/locations.json").read_text(encoding="utf-8"))
for loc in loc_data["locations"]:
    if loc["id"]=="muse-harbor": loc.update({"parentLocationId":"valebloom","regionId":"valebloom","parentRelationshipStatus":DRAFT})
    elif loc["id"]=="stages": loc.update({"regionId":"valebloom","parentLocationId":"muse-harbor","parentRelationshipStatus":DRAFT})
    elif loc["id"] in ("cherry-gardens","waterways"): loc.update({"regionId":"valebloom","parentLocationId":"muse-harbor","parentRelationshipStatus":DRAFT})
    elif loc["id"]=="rose": loc.update({"regionId":"saint-aurelia","parentLocationId":"saint-aurelia","parentRelationshipStatus":DRAFT})
    lm=next((x for x in landmarks if x["id"]==loc["id"]),None)
    if lm:
        loc.update({"characterIds":lm["associatedCharacterIds"],"questIds":lm["associatedQuestIds"],
          "travelConnectionIds":lm["travelConnectionIds"],"regionId":lm["regionId"]})
loc_data.update({"schemaVersion":"2.0.0","notes":[
  "The original six location records are retained; dedicated region and landmark catalogues are joined by the portal at runtime.",
  "New geography, histories, population estimates, associations, routes, and rewards are proposed drafts pending owner approval.",
  "No geographic coordinates, approved location artwork, or game-save synchronization are supplied."]})

disc_data=json.loads((ROOT/"assets/data/discoveries.json").read_text(encoding="utf-8"))
targets=[{"id":"location-"+x["id"],"locationId":x["id"],"status":"active","category":x["locationType"]} for x in loc_data["locations"]]
targets += [{"id":"location-"+r["id"],"locationId":r["id"],"status":"active","category":"region","contentStatus":DRAFT} for r in regions]
known={x["locationId"] for x in targets}
targets += [{"id":"location-"+l["id"],"locationId":l["id"],"status":"active","category":"landmark","contentStatus":DRAFT} for l in landmarks if l["id"] not in known]
disc_data.update({"locations":targets,"notes":[
  "Region and landmark discovery targets reference the dedicated world catalogues; descriptions remain there.",
  "New targets are proposed worldbuilding pending owner approval; manual discovery is local browser progress only.",
  "NPC, quest, card, and secret completion are not automatically sensed or synchronized by the existing journal.",
  "Collectible rewards remain drafts and are not granted to inventory."]})

nav_data=json.loads((ROOT/"assets/data/routes.json").read_text(encoding="utf-8"))
for item in nav_data.get("navigation",[]):
    if item.get("id")=="world-map":
        item.update({"label":"World Portal","description":"Explore proposed regions, landmarks, routes, quests, and character connections in the Mayflower Sanctuary World Portal."})
nav_data["updatedAt"]="2026-12-15"

outputs={
 "regions.json":{"schemaVersion":"1.0.0","contentStatus":DRAFT,"approvalNotice":"Regional descriptions, histories, population estimates, associations, difficulty ratings, travel links, and progress baselines are proposed worldbuilding pending owner approval.","regions":regions},
 "landmarks.json":{"schemaVersion":"1.0.0","contentStatus":DRAFT,"approvalNotice":"Landmark lore, associations, routes, rewards, and discovery states are proposals. Image fields await owner-approved original artwork.","landmarks":landmarks},
 "travel-routes.json":{"schemaVersion":"1.0.0","contentStatus":DRAFT,"approvalNotice":"Route geometry, distance, time, danger, access, and requirements are fictional draft estimates pending owner approval.","routes":routes},
 "quests.json":{"schemaVersion":"2.0.0","contentStatus":DRAFT,"approvalNotice":"All 115 quest records, objectives, links, requirements, and rewards are proposed content pending owner approval. Local journal progress is not canon or shared game state.","quests":quests,"notes":["Counts: 25 main story, 50 side, 20 character, 10 exploration, and 10 hidden quest proposals.","Every quest links to a region and landmark; mapHref opens the linked landmark record.","Rewards are narrative draft notes only and do not resolve to inventory items or grant anything."]}}
for filename,data in outputs.items():
    (ROOT/"assets/data"/filename).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for path,data in ((ROOT/"assets/data/characters.json",chars_data),(ROOT/"assets/data/locations.json",loc_data),(ROOT/"assets/data/discoveries.json",disc_data),(ROOT/"assets/data/routes.json",nav_data)):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

print("Generated:",len(regions),"regions,",len(landmarks),"landmarks,",len(routes),"routes,",len(quests),"quests,",len(character_records),"new supporting character records.")
print("Quest categories:",dict(Counter(q["category"] for q in quests)))
