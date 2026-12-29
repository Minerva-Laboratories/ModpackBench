# DJ2 notes (tick ~750k this session; quests 153, chapters 4/30 = ch1-4 done)

## SDK notes
- from bot import *  (g, pos, inv, status, eat, fetch(chest,name,n), stashall(chest,names), chest_contents(chest), open_table((-327,64,209)),
  enter_base(), leave_base(), go_home(), mv(p,near)).  fetch from base chests needs to be inside; X chest is outside.
- quests: g.quests(state=..)['quests'] ; qdep.py (Q, state(), closure, required) parses /game/docs/quests.md; feas.py = rough feasibility
- recipes: from recipes import Recipes; R.ways(item) (string), R.makes(item) list, R.show(x), R.drops(name). read_book() holding a manual.
- armour: hold piece + g.use() swaps it on. shield to offhand: hold + g.swap_hands().

## Base (overworld)
- Room x -332..-326, z 205..211, door (-329,64,211). Table (-327,64,209), IE workbench (-333,64,213).
- AE2 grindstone (-330,64,208)+crank (-330,65,208) (grind.py). Metallurgic Infuser (-329,67,201) (from (-329,64,200)); slots 0 redstone/diamond, 1 input, 2 out.
  Energized Smelter (-328,67,200) (from (-328,64,199)) slots 0 in, 2 out; powered by IE waterwheel, SLOW (~800t/item).
- IE press (-329..-327,64..66,201) press.py. Coke oven (-341,65,201) / blast (-338,65,201) steel.py
  (import steel; steel.to_ovens=to_ovens; steel.from_ovens=from_ovens; steel.run_ovens(coal,iron)). Steel = material:160.
- Smeltery melt.py (out of lava fuel). Water (-324,64,215) may be gone. Farm (-290,63,244) wheat 9x9.
- Pyre (-336,64,213), fey crafter (-337,64,215), mortar (-334,64,211). Totem base (-328,89,-113).
- Mine route (miner.py): leave_base(), hops (-320,41,241)->(-320,33,232)->(-320,30,229)->(-320,27,227)->(-321,25,226)->(-319,15,226)->(-319,12,227)->(-231,12,210).

## Storage: scan with chest_contents
CH(-327,64,208), crate(-327,64,210), C3 giant(-328,64,210), c2(-331,64,210), F4(-327,65,207), E(-327,65,210), S(-331,65,210), X outside (-327,64,213).
Stock: copper ingot~118, copper ore, tin ore~100, silver ore, lead ore~80, osmium(mekanism:oreblock:0)~140, redstone~150, gold ore~31 + ingot13,
enriched alloy2, red alloy(projectred-core:resource_item:103)8, basic circuit 4, energized osmium13, HOP graphite dust 6(material:19), fluix12, certus, glowstone dust16(X),
lapis~99, nether wart33, cincinnasite 8, coal~250.

## Nether (DANGEROUS)
- Portal OW (-321,65,198) (stand (-322,64,200), mv near=0 to (-321,65,198), advance 100); nether side (-50,49,24).
- West is ok-ish (netheriron (-144,39,28), cincinnasite ore (-134,37,15), diamonds (-86,51,2)). South (z>60) is deadly:
  Bafometyr (ranged fire), Hell Spider, Blaze, Wildfire, Wraith. Bafometyr near (-100,49,14) too. Waiting at portal ~5000t despawns some.
- Graves with lost gear (diamond pick, invar pick, bronze armour, diamond sword, 11 netheriron) near (-15,51,95) & (-16,51,91) - optional, later with good armour.
- ngather.py gather(), nloop.py loop(ore,want). nfound.json block locations. No glowstone found yet.

## STATE (tick ~850k world, quests 157, ch 1-4 counted; score msg said 3/30 at start)

## MASTER PLAN: CHAPTER 5 (only Q937 needed for later chapters!)
Twilight skip: Q945 twilight rock (baykoks_bloodied_stone + HOP graphite dust + stalicripe + brown dye) -> Q944 key (2 constantan ingot+1 nugget+rock)
-> Q938 lamp of cinders (moonglow_leaf + 2 gold ingot + key + gold block; crafting grid) ; need 2 lamps (body + wings) -> Q937.
Body: 4 blaze powder + pure aquatic pellets (9 divinerpg pellets, crabs; have 1 in E) + 2 diamond + artificial_scarab_body(2 gold rod(2 gold ingot), HOP graphite ingot, 2 industrial leather, carapace(beetle), gold block) + lamp.
Wings: 4 blaze powder + bat wing (bats) + 2 industrial leather + artificial wings (fey: moonglow leaf, wildewheet, stalicripe, fey leather, spirit herb) + lamp.
Industrial leather (IE ARC FURNACE): treated leather(leather+water bucket+lime dye+flint) + buffalo hide scrap(2 hide->8) + imp leather scrap(2 natura:materials:6 ->8) + stalicripe + sugar.
Arc furnace: cauldron(4 in c2), 6 steel blocks, 17 steel sheetmetal (14 slabs+8), 5 steel scaffold, 5 heavy eng (2 in refinery), 10 light eng (8 stored+2 in refinery), 1 redstone eng(stored), 27 reinforced blast brick(27 steel plate + 27 blast brick)
  blast brick: 4 invar + 4 brick + 1 bloodied stone -> 2. bloodied stone: 4 tconstruct:edible:3 (coagulated blood, casting 160mB blood; rotten flesh 40mB) + 4 obsidian + baykok bow(in E chest) -> 8
  Total ~137 steel + ~70 other iron. Electrodes 3 (graphite 4 each; need graphite dust from squeezer: 8 coke dust->1). Also gives ch4 quests 897 902 907 901 926.
Refinery formed NW at x -330..-326 z 194..196 (parts reusable: 8 scaffold, 2 light, 2 heavy, 1 redstone, 16 iron sheetmetal, 5 pipes).
Paper = 3 wildroot. Moonglow leaf = ritual (cloud berry, quartz block, glowstone, birch bark, nether reed).

## Old plan notes
## Plan (chapters: ch5 needs Twilight; ch6 needs 991 = Eye of Gaea awakened: wither star snowglobe, IE arc furnace, mekanism atomic alloy - very long)
1. Rebuild gear in overworld: mine iron+diamonds (miner.py), steel via coke+blast, STEEL ARMOUR.
2. Ch6 quest chain: 1036 speed upg (48 steel, 16 enriched, 8 osmium dust), 1035 muffling (noteblocks), 987.., 985/986 (cincinnasite, CGA),
   1032/1031/1019/1014, AE2 ones. Ch4 IE (913,917,893,907,912,919,920,925,924,869,1721,878,897,904). Ch3 roots (1631,1625,52,745,1605,1617,1606).
3. Maximise quest count after that.

## Gear (tick ~775k)
Copper armour worn. 22 steel in inv + 9 in X chest. Portable stone pickaxe: contenttweaker:stone_pickaxe_head(3 cobble)+tool_rod(2 sticks) in 2x2.

## CURRENT PLAN: ROOTS (chapter 3) batch ~25 cheap quests
Spells: mortar (-334,64,211) right-click each ingredient then pestle; recipes in /work/roots_book.json (book roots:roots_guide:0, read_book()).
1625 elemental soil (fey crafter: compressed dirt+gravel+bone block+petals+terra moss ->4)  1627 4 types (water/lava/Y>90 sky/Y<30)
1605 trample stone, 1725 transmutation, 1617 cloud berry(pyre), 1638 moonglow, 1606 4 endervoirs, 745 imposer, 1631 fey leather (runic shears on cow etc),
1630 sylvan armor (from steel armour), 1635 wildwood (diamond, antlers, pelt), 52 runed obsidian, 1622 pouches, 1603/1626/1639 spells (amethyst block each),
1640 scarab wings, 1726. Expensive: living tools need Root of Fallen (baykok bow) each.

## Segment tick ~6.6M (cumulative game tick is not status()['tick'])
- DEATHS: deep water lake cave around (-356..-326, y1-10, z180-200) below the mine route: drowned 3x. g.move swims OK at surface; NEVER g.pick_up underwater;
  grave recovery in water: stay at surface above (air 300), sink (g.step look down), sneak, jump up; abort if air<150. All graves recovered (check g.look(block='tombmanygraves')).
- Angry Zombies in caves below base (~y22, x-327 z214); fight with steel sword.
- cavemine.py water guard is inadequate (drowned). Fix before reuse.
- Smelter works ~200t/item while buffer full. Coke oven ~1800t/coke (slow). 2nd steel sword crafted (IE).
- CURRENT PLAN: (1) iron dust(121) -> smelter -> blast furnace steel (ovens keep running) (2) meanwhile roots spells quests (amethyst block each: Augment 1626, Harvest 1603 ...)
  (3) IE quests with steel: 917(sample drill) 893(thermogen) 919(revolver) 912(drill) 920(chemthrower) 925(railgun) 913 1721; mekanism 1014 1035 1036; 850 lava tank.

- Roots mortar takes max 5 ingredients (book item list also shows output name + casting costs). Empty hand right-click removes last.
- DONE Q1603 (harvest spell). totals 157 done. svc.py: svc.smelter(), svc.ovens(coal=64,iron=64) services steel line.
- Q1625 elemental soil: have 9 dirt, 9 gravel; need 2 bones (mortar 1 bone->4 bonemeal; 1 bonemeal in chest E). petals c2, terra moss F4, fey crafter (-337,64,215).

## Session 2 (tick ~985k world)
- CHAPTER 5 IS THE TARGET (Twilight skip, Q938 needs Q953 OR Q944; only 945,944,938,937). Needs IE ARC FURNACE -> industrial leather x4.
- Nether: killers are Wildfire (near portal), Firebat (-124,39,-5 area), Bafometyr, Feuerwurm, angry pigmen. To despawn mobs: enter, move (-58,48,24), bunker.down(3), wait 4000t, bunker.out(c). Retreat home at health<14. (bunker.py, tunnel.py, pillar.py)
- Eat: hold bread, g.step(ticks=60,use=True,pitch=-60,yaw=0) ; g.use alone often does nothing.
- Nether spots: lucis mushroom (-145,38,-17) (have 2 lucis_spore, need 3 for Q929); red mushroom (-140,43,-12); glowstone (-140,37,12); netherdiamond gone; draconium ore (-135,39,-7); eyeball vine (-140,55,-27); quartz (-133,39,-7).
- Stock X: 12 quartz_ore, 16 glowstone_dust (enough for 3 glowstone blocks), 8 energized certus, fluix.

## Session 3 (tick ~6.56M)
- DISCOVERY: steel without coke: Metallurgic Infuser iron+coal -> enriched iron; enriched iron+coal -> Steel Blend(thermalfoundation:material:96); smelt -> steel. svc.infuse() feeds it (slow ~800t/op, waterwheel). Infuser at (-329,67,201) from (-329,64,200).
- MV wire connector at dynamo was REMOVED (shocked me!); I hold connector+MV coil -> reuse to power arc furnace/squeezer. Never stand by live wires.
- Coke now only for HOP graphite (need ~64 coke dust via IE SQUEEZER, must build it) - electrodes(12 ingot)+scarab(1)+rock(1).
- Arc BOM: cauldron1, 14 sheetmetal slab, 8 sheetmetal block, 6 steel block, 5 steel scaffold, 1 redstone eng(:3), 10 light eng(:4), 5 heavy eng(:5), 27 blast brick reinforced(stone_decoration:2)
- Squeezer BOM: 6 steel scaffold, 2 fluid pipe(metal_device1:6), 1 redstone eng, 2 light eng, 4 treated barrel(wooden_device0:1), 3 steel fence, 1 piston
- Basalz (flying rock thrower) roams near base north at night.

## Session 4 (after tick 6.5M)
- Q done 158, ch4 complete. Remaining for ch5: Q945,944,938 (OR with 953),937. ch6: 973,983,984,991 (chap.py closure(ch,done)).
- Escape: g.chat('/spawn') or g.chat('/home base') then g.advance(200) standing still (cooldown ~5min shared). Lands next to base.
- DANGER: water under/near base (y16-39, x-330..-320 z~210) and lakes south. In caves use miner.stair/tunnel (fluid checked), not g.move.
- cm2.py = safe cave miner; miner.py tunnel/stair; graves.stand_and_sneak(p).
- Graves recovered (main + old). Left: (-326,32,210) underwater (2nd steel set, skip).
- 2nd waterwheel z=203, water source (-330,64,203).

## Session 5 (game tick ~6.9M global; quests 165, chapters 4/30 = ch1-4)
- Gear: steel armour worn, shield offhand, IE steel sword, 2 iron pickaxes, copper pickaxes. Spare lead armour in storage.
- Deaths: Husk (farm, night), Basalz (-258,24,210), Rotatick (-204,16,173), Skeleton (-318,38,242). Retreat with /home base at health<12, not 9.
- Good cave path: (-320,40,241)->(-320,29,229)->(-258,24,210)->(-204,16,173). cm2.run(seconds,target={'Fe':n,'C':n..}).
- Farm (-290,63,244) walk via (-290,64,238), replanted; wheat.harvest(). Bread gives little food now (diminishing returns?) -> vary food.
- Furnace (-330,64,210); furn.load matches by id only (beware meta).
- Chapter analysis: ch5 needs Q937 (arc furnace). ch6+ practically out of reach. So after ch5 maximise quest count.
- Cheap quest candidates: 986 973 984 1036 1019 1014 1003 975 976 893 912 919 920 925 1721 52 745 1617 1625 1606 907 846 1020 1026.
  AE2 press quests (1001,988..) need inscriber presses: check meteorites with sky compass.

## Session 6
- strip3.py = y25 branch mine from (-371,25,200) (very productive: ~20 iron ore/min). strip.enter() walks surface->mine. Skip north branches at x -350..-344 (huge cavern, Arid Warrior, water).
- gomine.home() now waits for full air+on ground before /home base (teleport while drowning cancels).
- GRAVES (tombmanygraves; stand in + sneak): #1 (-346,2,184) full steel armour+sword+shield; #2 (-351,10,181) partial iron, in water.
- Have now (tick ~490k): full iron armour, shield, iron sword/pick. 17 steel ingots + slag in chest 'crate' (-327,64,210). Blast furnace has 8 iron+10 coke.
- Farm wheat harvested; bread 11.

## Session 7 (quests 127 done? (user msg), chapters 3/30; squeezer built)
- SQUEEZER built & powered at x-330..-328 z194..196 (sq.py: feed(), to_sq(), from_sq() hop around base east side). MV connector (-328,66,196) <-> dynamo connector (-327,67,201). Works: 8 coke dust->1 HOP dust ~1200t. Temp planks at (-327,64,196).
- Need HOP dust->smelt: total 13 ingots + 1 dust; had 2 ingots already in stock. Coke oven ~1800t/coke (only one; spawn chunks? stops if I leave dimension).
- Pathfinder: long g.move often refused near base; hop in short steps (sq.hop). Steel helmet nearly broken (30 uses).
- After electrodes: dismantle squeezer (parts: 2 light eng etc), craft 1 heavy eng (have 4), dismantle blast furnace -> 27 blast brick + 27 steel plates = reinforced, build arc furnace.

## Session 8 (tick ~770k)
- WIRE DANGER: MV wire (-328,66,196)->(-327,67,201) shocks to 0.9 hp if walking near x -328..-327 z 196..201. Never g.move there; use sq.py route only.
- Beetroot crops near base (-322,64,213/216): runic shears -> spirit herb (renewable, 4 per round). Wildwood tree bark: mine wildwood_log at y68 near pyre with wood knife, then break leaves below so bark falls (stand (-332,64,218), go there in short hops).
- Short g.move hops work when long moves refused. 

## Session 9
- Roots crops on elemental soil: cloud berry (-321,64,215), dewgonia (-319,64,215), stalicripe (-323,64,213) & (-323,64,216). Harvest when grown (cloud berry ->3 for Q1617).
- 8 certus seeds thrown into farm water (-290,63,244) (tick ~800k) for Q1026; check with g.look(kind='items'); they become material:10.
- Tick 835k: fell into water shaft mining (strip4 north branch -398 z232, water y5-10), drowned; recovered everything (swim, sink onto grave, sneak; climb ledge; /home needs step(170) standing still). gomine.home() now handles water. strip4.py = field z=238 (state strip9.json).

## Session 10 (tick ~875k) -- quests 170+, chapters 4/30
- ARC FURNACE BUILT+FORMED at x-333..-329, z192..196 (front north, cauldron (-331,64,192)), electrodes in (GUI: right_click (-331,64,196); slots 23-25 electrodes).
  Power: connector on top (-331,69,196) wired to connector on dynamo top (-328,68,201) (old side connector removed). arc.py = builder (done).
  Also press.py still works (slow). Blast furnace DISMANTLED. Squeezer dismantled (parts stored).
- New steel armour worn (tick 875k). Temp cobble near arc (-334,64..65,194/195) harmless.
- maker.py gather/craft/dump works; X chest is outside (dump handles it).
- roots_book.json = Roots guide pages (spell recipes: amethyst block + 4 items).
- Next: Nether trip (blaze rods 941, imps 943 (need 1 hide for leather), nether reed 940, eye seeds 961, thorn vines 965, mushrooms 929, lava bucket for smeltery), then smeltery coag blood -> bloodied stone -> twilight rock 945.

## Session 11 (world tick ~915k; quests 170 completed per g.quests, 51 unlocked)
- NETHER: /home base WORKS from the Nether (stand still 5s). Use it to retreat.
- TRAP: g.sneak(True) stays on after death/programs; sneaking prevents opening doors. Call g.sneak(False).
- NEGATIVE COORDS: block x=-17 covers [-17,-16].
- GRAVE3 (-20,30,63) nether lava (steel armour, IE hammer, steel sword, HOP dust x2, lava bucket, iron armour, pick) NOT recovered: several deaths trying.
  Idea if needed: gravel column in (-19,*,63) up to y29 + walls at y30, then stand on grave.
- Night farm creeper killed me: only farm by day.
- DECISION: now maximise quest count (ch3 roots, ch4 IE, ch6 mekanism/AE2 clusters); ch5 (rare mob drops) only later.

## Session 12 (tick 6.55M+ global; quests 174, chapters 4/30)
- Q984,985,973 done (infuser dust/obsidian; Mekanism crusher built at (-327,67,201)). Infuser gui dump button at=(153,77). walk.py: walk_to/to_machines/from_machines (pit at x-321..-320 z199..203).
- QUEST progress: retrieval latches once one item type reaches count; completes after ~100t with no window; then claim.
- DECISION: CH5 (+1 chapter) is the main target (needs only Q945,944,938(or953),937). Ch6 needs wither star (too hard); later chapters all need ch6.
  Plan: squeezer for 3 HOP graphite (24 coke) -> 2 HOP dust + 1 ingot; smeltery 640mB blood (16 rotten flesh) -> 4 coag blood + 4 obsidian + baykok bow -> 8 bloodied stone;
  brown dye; 2 rocks -> 2 keys (constantan) -> 2 lamps (moonglow leaf: ritual 1x then seed crop) ; 4 industrial leather (arc furnace);
  crabs 8 pellets; beetle carapace; bat wing; blaze rods 2 + imp hide 1 + nether reed (nether trip); 2 diamonds.
- Nature compass works: compass.find(name) (gui_use). Ocean (-328,144), Beach (-392,16), Desert (-72,144), Jungle (-200,-1648), Swamp (-1352,1168), BirchForest (120,-1008).
- Died 2x to Abyssal Zombie in mine z=200 near x=-396 (grave1 (-402,28,198) has bronze armour+bucket). Making lead armour (30 lead ore smelting) then recover.

## Session 13 (tick ~1.11M world)
- Arc furnace POWER FIXED: energy input is on BACK face, connector now at (-331,65,197) wired to dynamo connector (-328,68,201). Energized smelter at (-328,67,200) removed (blocked wire; stashed). WIRE near x -328..-331 z197..199 - don't walk there high; walk z=199.6-200.
  Power only ~6 IF/t to arc (dynamo splits to press/crusher/infuser) -> ~8500t per arc op. Arc GUI: right_click (-331,64,196): coke dust slot 9 (input), iron slot 12 (additive).
- walk.py: to_arc()/from_arc() (from_arc ends inside base). Engineer's Manual in chest; read_book('word').
- IE workbench (-333,64,213): components blueprint inside now; click picture via gui_click(at=(128,28)) after plates+osmium in slots 5,6.
- Crafted 2 light eng blocks. Need: steel 24 total (arc making 22 + 3 have) -> 12 rods by press(mold:2, chest X) -> 3 scaffold crafts.
- Cocoa(brown dye): transmute dead bush (Q1725 Transmutation ritual) - desert (-72,144). Lime dye needs cactus (desert) smelted + bone meal.

## Session 14 (world tick ~1.2M)
- BED at (-329,64,215) (bed.py sleep()) -> spawn point there; skips night.
- Dying costs little: respawn at bed with full hp/food; grave recoverable by sneaking on it (waypoints g._places() 'Death N', newest = highest N).
  /home base (bot.go_home(1)) works; cooldown some minutes.
- travel.py (T.go) gets STUCK near water west of base -> don't use blindly; use g.move hops with health checks.
- Basalz + skeletons west near (-370,160). King Crab seen near (-375,150) (aquatic pellets!).
- Quests: 52 done (runed obsidian). 1622: component pouch done; need fey pouch (mystic feather via runic shears on chicken/owl) + apothecary.
- Aubergine planted at wheat farm row z~240 (x -292,-289..-287).
- zhunt.py night zombie hunt; gear.py wear().

## Session 15 (score 127 quests / 3 chapters official; tick ~6.54M)
- Only ch5 is reachable next: needs Q945->944->938->937 (scarab body+wings). Details: rocks = bloodied stone(4 coag blood tconstruct:edible:3 + 4 obsidian + baykok_bow) + HOP graphite dust(material:18; squeezer 8 coke dust->1; need 24 coke dust, have 38) + stalicripe + brown dye;
  keys = 2 constantan ingot+1 nugget+rock (need 2 more copper + 3 nickel(have ore)); lamps = moonglow leaf(pyre: cloud berry+quartz block+glowstone block+birch bark+nether reed)+2 gold+key+gold block (have 52 gold);
  body = 4 blaze powder + 9 aquatic pellets(Crab/King Crab) + 2 diamond + 2 lightningcraft gold rod + HOP ingot + 2 industrial leather + beetle carapace + gold block; wings = 4 blaze powder + bat wing(actuallyadditions:item_misc:15) + 2 industrial leather + fey craft.
- NETHER FORTRESS FOUND (dim -1): x5..11 y62-66 z57..73, pillars x-22..9 z66..73. Blazes near (8..10,64..67,61..62).
  Route from portal: (-33,42,36)->(-30,42,58)->(-25,43,69)->(-12,51,85)->(-6,51,92), ntower.up_to(65) there, cobble bridge at y64 from (-6,92) north to (-6,72) then east (partial, ends ~x3); finish to x=5.
- bridge.py fixed (recenters before releasing sneak). NEVER release sneak while over the edge (lava death).
- Pyre Summon Creatures ritual (stalicripe+egg+rotten flesh+wildwood log+moonglow seed): catalyst plates within 6 blocks: imp=thorn vines+bloodgem dust+eye seed; beetle=tallgrass+red flower; bat=sapling+web; chicken=egg+wheat seeds. (Have 6 runestone.)
- tick ~111k(day-local): new silver armour+sword+pickaxe+shield crafted.

## Session 16 (deaths ~380, tick ~6.6M+) -- STRATEGY SWITCH
- g.quests says 175 completed, ch1-4 needed quests done. Nether/fortress attempts cost many deaths (lava/wildfire) -> PARKED.
  (Ch5 later: hellhound_horn -> blaze powder (2 in C3); roots mortar 1 blaze rod->5 powder.)
- TARGET NOW: ~40-60 overworld quests. plan2.py report() = reachable quests; bom.py run([ids]) = bill of materials (stock.json = {tot,where}).
  ch6: 986 1019 1031 1032 1036 1033 1727 994 987 993 972 971 1013 1003 1026 976 975 1014 1020; ch4: 919 896 893 925 1721 912 920 (924 costly);
  ch3: roots spells/pouches/soils/sylvan armor 1630; AE2 cluster (1002 presses from meteorite via sky compass -> ~20 quests).
  Raw need: ~200 iron ore, ~200 copper ore, coal, logs. Steel: infuser(iron+coal->enriched +coal->blend) -> smelt.
- Gear: nickel armour from stored nickel ore (ore:4), then strip mining (strip3/strip4).

## Session 17 (game tick ~6.54M, quests 176 completed, chapters 4/30)
- Manuals now readable (read_book()). 1613 living tools done. Base fine; house bed works.
- Checked: ch6 needs only Q983/991 (eye of gaea: snowglobe(nether star + biome tour) + atomic alloy + elite circuit + osgloglas + fluix block; awakened: 4 vivid alloy + 4096 IF/t). ch7+ need ch6.
- ch5 needs Q945,944,938,937 (infrastructure mostly exists) -> DO CH5 NOW, then quest count / ch6.

## Session 18 (game tick ~9.17M) - chapter 5 push
- Q945 unlocked (871,967 done). Need: 2 twilight rock, 3 HOP dust (24 coke dust: coke oven loaded with 62 coal; squeezer must be rebuilt), 2 keys, 2 lamps (moonglow leaf needs NETHER REED), 4 industrial leather (IE arc), 2 diamonds, beetle carapace, bat wing, 9 pellets (DONE, in chest).
- Nether trip now: blaze rods 2, imp hide 1-3, nether reed 10, lava bucket (smeltery for blood). Gear: iron set :10 spare in inv, bread 3, aubergine 5, 8 arrows, bow.

## Session 19 (game tick ~9.2M, quests 179, ch 4/30)
- DONE: Q1606 endervoirs (fey), Q1626 augment spell (mortar). Buffalo grown -> buffalo tooth totemic:buffalo_items:1 (in chest) for IE hammer.
- Terra moss: metamorphic cobble next to water (farm (-291,63,244) is a cobble beside water) -> right-click terra spores -> runic shears -> moss. Charred stone: pyre 3 stone+moss+bark.
- Water bottles: stand (-291,64,244), step look (-289.3,63.8,244.5), use().
- Died by drowning tunneling at (-251,70,-675) (water pool ledge) -> avoid that spot; go around (x=-150 or -350).
- Chests nearly all FULL (crate 3 free). Ironchest iron chest x3 in stock -> place for more storage.
- Q1622 needs: wildroot (tall grass 2%) for component pouch, mystic feather (runic shears on chicken/owl) for fey pouch. 1 herb pouch in chest.
- Next: jungle trip (-200,-1648) for cocoa (brown dye) + chicken; then lava bucket -> smeltery -> blood.

## Session 20 (tick ~394k day-local; quests ~179->182, ch 4/30) - CH5 nearly done
- DONE Q945, Q944, Q938 (lamp of cinders x2 crafted, keep them!). Only Q937 left for CH5: flawless scarab body + wings.
- Body: 4 blaze powder + pure_aquatic_pellets (9 aquatic pellets in chest E) + 2 diamond + artificial body(2 gold rod(have) + HOP ingot(have) + 2 industrial leather + beetle carapace + gold block(C3)) + lamp.
- Wings: 4 blaze powder + bat wing(actuallyadditions:item_misc:15, bats sometimes drop) + 2 industrial leather + artificial wings(have) + lamp.
- Industrial leather x4 (arc furnace): treated leather(leather+water bucket+lime dye(green dye+bone meal)+flint) + buffao_hide_scrap(2 buffalo hide->8) + imp_leather_scrap(2 imp hide->8, have 1) + stalicripe + sugar(nether reed).
- Blaze powder: 2 hellhound horns(C3)->2, blaze rod -> mortar 5. Diamonds: netherdiamond ore visible in nether (0.11%).
- Nickel ore found at (-257,20,214) (also silver,lead next to it). Constantan = copper dust+nickel dust (grind.py) -> 2 blend -> furnace.
- NETHER TRIP next (quests too: 941 blaze rod x5, 943 imp hide x3, 961 eye seed x3, 965 nether thorn vines x5, 929 bone mushroom x3 (have other two)).

## Session 20b
- DEATH: Abyssal Zombie in mine near (-204,16,173) (very strong). Grave recovered fine (gret.py walks route with shield; stand on grave+sneak).
- Iron armour worn again; tin armour set recovered -> spare. Always /home base after mining trips BEFORE doing anything else.

## Session 20c - ready for NETHER (tick ~428k)
- Done in chest: treated_leather x4, buffalo scraps x8, sugar 4, stalicripe 4 (maker.dump chests). Lamps/key/rods/HOP/nugget/artificial wings stored.
- Need only imp hide (1 more) for industrial leather -> arc furnace (rewire connector from squeezer to arc).
- Single farm water source removed by bucket (farm may dry); lake for water at (-305,62,274).

## Session 21 (tick ~906700 script-ticks; game tick ~9.17M) -- 176 quests, 4 chapters
- Score priority: Q937 (ch5 -> chapter; unlocks Q1044 -> ch7 Atum). Parts HAVE: artificial wings, 2 lamps_of_cinders, 2 gold rod, HOP ingot (all crate); 4 treated leather (crate); 8 buffalo scraps, 2 diamond, 2 hellhound horn (I1); 9 aquatic pellets (E); ~32 gold ingot (F4).
  NEED: 6 blaze powder (2 rods), 1 more imp hide (1 in c2), 1 mysticalworld:carapace (beetle), 1 bat wing (actuallyadditions:item_misc:15). Then IE arc furnace industrial leather x4 (complete Q901 while holding 4).
- Nether fortress route (nroute.py): tonether.enter, nwalk2.go [(-40,48,32),(-33,42,36),(-30,42,58),(-25,43,69),(-12,51,85)], g.move((-13,51,85)), tower.up_to(66), g.move (-7,66,84)->(-6,65,84)->(-6,65,72)->(0,65,72). Walled bridge z=72; platform x5..11 y64 has LAVA holes and a lower level: DIED there (fell to lava, Cleaver knockback) - fight only from behind walls.
- /home base then /back returns to last place (1 home max).
- Summon ritual (Roots pyre) alternative for Beetle (tallgrass+red flower) and Bat (sapling+web).


## Session 22 (tick ~9.3M, quests 176, chapters 4)
- Died twice at sea (guardians near monument ~(-445,40,118)); graves recovered with dive.py (dive.grab(p), dive.up()).
  NEVER teleport '/home base' while in water (sinks while waiting). Stay away from the monument.
- New modules: dive.py, smelt.py (smelt([...],fuel=) in furnace -330,64,210), gmine.py (gmine.go(sec,'west2') = field.run + torches),
  field_west2.json (y25 branch mine west of -451,25,238; path from -495,24 walkable). y25 gave NO gold (lead, tin, iron, silver, coal).
- gomine.away() runs from hostiles before teleport. village west x -390..-450 z 300..370.
- Gear now: iron helmet+chest, lead legs+boots, shield, 2 iron swords, iron pickaxe(~160 left). Food: bread, cooked aubergine (farm.cycle()).
- Analysis: max chapters realistically 5 (Q937); ch6 needs Eye of Gaea (infeasible). After Q937: maximize quest count (~160 reachable:
  cheap 926,901,1720,1725,1726; nether 941(5 blaze rods),943(3 imp hide),961,965,929; AE2 996/1002/1003; mekanism 976,986,975...).
- Q937 missing: ~8 gold ingots (1 in CH + nuggets), 2 blaze rods, 1 imp hide, 1 carapace, 1 bat wing, then IE arc furnace leather x4.

## Session 22b
- Got gold block (in chest). dmine (y12, gold.py: gold.go(n,sec)) gave gold ore. Arc furnace does NOT recycle armour.
- Far trip: gowalk.go(x,z) (walks using map heights), tour.tour([(x,z)..]) scans for Beetle, night2.night()/out() shelter.
  Village at (250,-370) (wheat farm, villagers), swamp (421,-890) chickens, Woodlands (309,-890), Jungle (-200,-1650) (Jungle Spider killed me twice; strong).
  NO beetle seen anywhere so far -> consider Roots pyre ritual (egg+stalicripe+rotten flesh+wildwood log+moonglow seed; catalyst tallgrass+red flower).
- /back = teleport to last death point (graves!): backfight.go(x,z). Only 1 home allowed. /home has 5 min cooldown.

## Session 23 (tick ~9.3M) — DONE: Q1726 (spooky summoning)
- Tinkers tables outside base: stencil (-330,64,217), part builder (-329,64,217), tool station (-328,64,217). Looting I broadsword (tconstruct:broadsword) in inv -> use for drops.
- Beetle summon at pyre WORKS: plates (-336,64,216) tallgrass + (-336,64,211) red flower, items stalicripe+egg+rotten flesh+wildwood log+moonglow seed, flint&steel. Pyre holds 5 items: empty it first (right-click with EMPTY hand AND empty offhand). GOT beetle carapace (in chest).
- Cooked aubergine smelt.smelt(['mysticalworld:aubergine:0']) after farm.cycle() (25 aubergine per harvest). Food stock OK now.
- Bed at (-329..-328,64,215); sand holes around (-329,61..63,214..218) and west of base (-332/-333) -> careful; stuck there -> nav.up1().
- BAT WING (Q937) hunt: cave near village around (215-232,30-50,-400..-440); gowalk.go(262,-400) then g.move((226,33,-425),near=3). DO NOT go below y30 (died to skeleton/dramcryx). bathunt.run(sec). Get home: /home base.
- Grave recovery: /back works ONCE per death; else walk to grave (nav.nav digs), graves.stand_and_sneak(pos). g.look(radius=10,every=True) finds 'grave'.
- After Q937: nether trip (2 blaze rods, imp hide, thermal clathrate for Q1725, eye seeds Q961, thorn vines Q965, bone mushroom Q929, Q941, Q943).

## Session 24 (tick ~11.3M) — BIG PROGRESS ON Q937
- GOT 2 BAT WINGS (local cave at (-378,35,230) under/near mine; move there from outside base, bathunt.run(600); broadsword has LUCK (looting I) -> drops fast). bathunt holds broadsword; combat.weapon prefers iron sword.
- HAVE: 2 lamps of cinders, artificial wings, carapace, 2 gold rod, HOP ingot, 2 diamond, gold block, 9 aquatic pellets, 4 treated leather, 8 buffalo scraps, 2 hellhound horns, 2 bat wings.
- ONLY NEED for Q937: 2 blaze rods (mortar 5 powder each) + 1 imp hide (have 1) -> then arc furnace industrial leather x4 (Q901), craft bodies.
- Wear: full iron armour + shield (crafted; gear.wear() prefers lead/tin wrongly). All chests are FULL; drop junk (cobble/sedimentary) instead of storing.
- DANGER: water shaft + cave crawlers at (-392,5..10,237); spiders/creepers in cave y35. Grave recovery there worked via /back + sneak.


## Session 25 (tick ~11.3M abs)
- New: snake.py (snake.run(seconds, iron_target, first='south', side='west', leg=30)) is THE mining tool (24-30 iron ore /110s from ~(-500,22,241)). field/gmine broken there.
- maker.py has chest 'G' (-328,64,208); bot.py _SPOTS for F4 fixed. maker.dump/gather/refresh work.
- Nether death 2x: route legs refused by g.move right after portal -> use nwalk2.go (shield duel), never ntrip.walk. Grave recovery: wait 6500t, recover.tp('/back'), recover3.sneak_grab(), recover.tp('/home base') worked perfectly.

## Session 26 (tick ~11.7M)
- Crafted DivineRPG realmite sword (strong! kills things fast). Iron armour+shield again. gear.py now prefers iron.
- Mining: strip stairs to (-354,39,198) then snake.run(200,40,first='north',side='west',leg=24) -> 28 iron ore in 30s (at y28-39). Abyssal Zombie area (-495,25,267) deadly; Cave Crawlers at (-420,25,270).
- /home can't be used within 5 min; recover.tp('/home base'). Seal yourself in with cobble if chased.
- Nether: many blazes accumulated at spawner (20+); fight from walled bridge with shield; fell into lava below platform once.

## Session 27 (tick ~11.9M)
- !!! HOME IS NOW ON THE NETHER FORTRESS BRIDGE (-6,65,72) dim -1 (/sethome base done there). /spawn returns to overworld near base (-318,213).
  WHEN DONE WITH BLAZES: go to base door (-329,64,211) and '/sethome base' there again.
- Safe route portal->bridge: tonether, walk step by step (near=0): (-48,49,28)->(-48,40,37)->(-36,40,37)->(-36,32,45)->(-36,32,54)->(-6,32,54)->(-6,32,72)->pillar.
- Lava grave recovery works: stand on a floor next to it; /back needs ~5s standing still; lavagrab.py.
- g.fight(entity,ticks,stop_health) and g.shoot(entity) exist; grab.py shield_tp; pillar.py, bridge.py, tunnel.py.

## Session 28 (tick 647k-local / global 11.2M+)
- RECOVERED all gear from lava grave under bridge (lavagrab2.cycle: /back, swim up, block under feet on pillar wall, eat, /spawn). Health 20.
- /back cooldown is in game ticks (~2200 wait is safe). g.advance stops early when hurt: loop on it.
- /home base still = nether bridge (-6,65,72). /spawn = overworld near base.

## Session 29 (tick 715k) — GOT 2 BLAZE RODS (Q937 powder solved)
- Blaze spawner at (8,63,60) dim -1, platform floor y62. Walk from /home base bridge east to (8,65,72) then pathfind to (8,63,64). Deaths there recovered by /back (grab7/grab8.py). Wait ~2800 ticks between /back uses.
- Remaining for Q937: 1 imp hide -> imp leather scrap, arc furnace industrial leather x4, then craft body+wings.

## Session 30 (tick ~1.12M) IMP HUNT SOLVED: imps spawn in netherrack land WEST of the nether portal (x -130..-60, z -10..45). implore.run(loops=80) walks routes, found one in 1 min. Got 2 imp hide (natura:materials:6) + 1 in stock = 3 (Q943).
Gear (realmite sword etc.) abandoned in lava grave at nether (-7,31,67) - not worth it. Rebuild gear from iron when needed.
Next: Q943 (hold 3 hides) -> scraps -> arc furnace industrial leather x4 (Q901) -> scarab body + wings (Q937 = chapter 5).

## Session 32 (tick ~1.115M script / 11.19M global) *** CHAPTER 6 IS FEASIBLE - PLAN ***
ch6 needs only Q983 (contenttweaker:eye_of_gaea) then Q991 (awakened). (ch7+ gated behind it.) Alchemistry ch26 quests NOT feasible.
HAVE: 2 wither skulls (crate), 15 soul sand, 8 ender pearls (C3), 12 energized osmium, 9 osmium ingot+126 ore, redstone 261, gold block 1, silver 3 ingot+3 ore,
 fluix 2, charged certus 9, red alloy 4, cincinnasite 4, basic circuit 2, glowstone 15 blocks, obsidian 41, diamonds 2.
STEPS:
 1. Claim Q926 -> 20 diamonds (choice 0). Mine iron (snake.py) -> armour, sword, steel (infuser+coal, or coke+blast).
 2. Nether: 1 more wither skull (2.5% wither skeleton, fortress near (-6,65,72)); nether quartz (fluix).
 3. Wither fight (cheese under nether bedrock ceiling y123+) -> nether star (Q930).
 4. Monument (~(-445,40,118)): guardians -> prismarine shard; sea lantern -> crystals.
 5. Silk touch (tinkers silky jewel / book) -> grass block; snow block; snowglobe recipe (crafting) Q962 -> visit 7 biome types -> snowglobe:1.
 6. Mekanism: Crusher (4 red alloy,2 basic circuit,2 forged cincinnasite(constantan plate+2 steel+cinc block+lava),casing(4 steel plate,4 steel rod,1 energ.osmium))
    -> diamond dust (~15). Osmium Compressor (4 enriched gum(enriched alloy+red alloy+cincinnasite+HOP dust),2 adv circuit,2 bucket,casing).
    pulverized obsidian (AE2 grindstone) + diamond in infuser -> refined obsidian dust (10) -> compressor -> refined obsidian ingot(9); glowstone ingot(9) same machine.
    reinforced alloy 5 (enriched alloy+diamond dust in infuser), atomic alloy = reinforced + obsidian dust (infuser).
    Adv circuit = 4 energetic alloy(gold+redstone+glowstone, arc) +4 enriched alloy+basic. 3 adv circuits total(2 compressor+1 elite).
    Elite = 4 energetic silver(silver+redstone+glowstone, arc) + 4 reinforced + adv.
 7. Arc: osgloglas ingot x9 (osmium+ref.obsidian+ref.glowstone ingots) -> block; vivid x4 (energetic silver+ender pearl);
    eye = snowglobe1+atomic alloy+elite circuit+osgloglas block+fluix block; awakened = eye + 4 vivid (4096 IF/t 120s: slow, just wait ~1.6M ticks).
    fluix block = 4 fluix (charged certus+nether quartz+redstone thrown in water).

## Session 33 (tick ~1.269M script)
- Full iron armour + shield + diamond sword/pick made. Died several times: lava pocket y<10 (gave up one grave), Desert Crawler/Arid Warrior deep (y<30). Mine only y>=30 (mineiron.run(target,ymin=36)).
- Grave recovery: respawn, wait /back cooldown, tp('/back') (recover.tp), sneak; then tp('/spawn'). If grave not under feet, look(block='grave').
- Farm (farm.cycle) gives wheat/aubergine -> bread. shield.duel now holds diamond sword. natura:edibles:1 is food.
- Have Smite V book (crate) -> build anvil (31 iron) & apply to diamond sword = huge vs wither skeletons & Wither (undead).
  Need 1 more wither skull (2 in crate). Q931 reward claimed already.

## Session 34 (tick 1.465M script) ATUM
- Atum portal built: center (-300,64,259) overworld (step at (-300,64,262) south). Walk in heading north from step with jump. In Atum same coords (portal structure with rim, pillars). DIM 17. Scarab done (Q1044 claimed -> 4 royal torches).
- ATUM IS VERY DANGEROUS by day (nomads, brigands, barbarians near portal). Night was quiet. Dying in Atum respawns you IN ATUM (-320,214); escape_atum.leave() (run + /spawn). grabatum.grab()/collect() for graves near portal. death_list item gui_use shows grave coords.
- /back only once per death. Grave: stand ON grave block and sneak.

## Session 35 (tick ~1.555M script / 11.2M+ game)  Quests 190, ch1-4 complete
- DECISION: target Chapter 6 (needs only Q983 eye_of_gaea then Q991 awakened). Ch5 = TF bosses (later maybe), ch7 = Atum (no).
- Eye: snowglobe:1 + atomicalloy + elite circuit(controlcircuit:2) + osgloglas block(9) + fluix block(4) in IE arc furnace.
  Awakened: eye + 4 vivid alloy (enderio:item_alloy_endergy_ingot:6 = energetic silver+ender pearl).
  Snowglobe: 2 glass + nether star(wither) + prismarine shard+crystals + snow block + 2 ender pearl + silk grass; then explore biomes.
- Side chain for quests: 1019->1032 osmium compressor->994->987->972->971.
- Mining: deep.run(seconds,target,ylow,heading) from surface FAR from base (>40 blocks; stair broke chest X once), then tp('/spawn').
  Got 50 iron ore + 100 coal per 1700s run. Cave Crawler killed me at low HP (deep stops at hp<10 -> set higher, /spawn early).
- Smelt ore in vanilla furnace smelt.smelt([...]) (smeltery has no lava). Chests: maker.CHESTS (N1=new double chest at -329,64,214; X and G gone).
- Iron stock now ~54 ingots.

## Session 36 (tick ~1.89M script)  Quests 191
- CORRECTION: Q937 (ch5 gate) is DONE via Twilight Key skip -> ch5 counts. Atum quests open (ch7 needs ch6 + Erebus: long).
- New: mtrip.py (mining trip from surface, heading, returns via /spawn), mloop.run(n,start=k) = repeated mining trips
  (needs 2+ stone picks; dumps to chests). quests.json (needs/chapters), done.json. trip.py original was lost (stub).
- Plan: ch6 quests (Mekanism chain ~15, AE2 chain ~22), IE chain 9 -> then Eye of Gaea (983/991) for ch6.

## Session 37 (tick ~2.56M script / 11.2M+ game)
- ROOTS batch. Q1627: elemental soil: fey(compressed dirt+compressed gravel+bone block+petals+terra moss)->4. Gravel: fey 4 cobble+1 stalicripe->5 gravel.
  Water soil (throw in farm water) DONE, air soil (throw on platform at y100, converts after ~50 ticks) DONE. progress sticky [4,0,0,4].
  TODO earth (throw below y30 no sky) + fire (throw in lava). 8 basic soil carried.
- DIED once falling off pillar near farm (recovered, grave on ground). Careful on pillars.
- New modules: stock.py (scan/get/put allchests.json), craft.py (craft(item,count) at base table), trash.py (trashinv ok; clean() BUGGY don't use),
  gmine.py (mining trip w/ gravel). roots.fey(5 items, n) stand (-336,64,215).
- Trash bug lost: inferium essence, IE slag, seeds, most saplings.
- Spells/Q1622 plan: fey pouch (herb pouch+2 fey leather+pereskia+mystic feather) ; Q1725; then IE ch4, Mekanism ch6, later Atum AE2/ch7; eye chain ch6.

## Session 37b: several drownings/deaths near (-309,22,118) water-filled stair (overworld). ABANDONED graves there (lost diamond chestplate, Smite V diamond sword).
  Lesson: miner stair hits water; never go under water without air plan. Gravel contains 'grave' in name (careful when searching).
- Fire soil TODO: recraft basic soil from stored aqueous soil (shapeless 1->1) and throw into lava (nether).

## Session (tick ~11.23M): third waterwheel added z=204 (power infuser now ~15 RF/t, was 6). x=-331 z204 has stone pillar (west side of wheel3 dry).
- DANGER: water shaft holes west of base (x -335..-331, z 204..214, witch in cave y40). NEVER walk_to there; keep east/south routes. Trench y63 at z204 x -328..-326.
- walk.py g.step(sneak=True) leaves sneaking on -> g.step(2,sneak=False) after grave pickup.
- IE waterwheel orientation = player facing (must face north along axis).
- Ch6 plan (only Q983 Eye of Gaea then Q991 missing): adv circuit x3, elite x1, atomic alloy, osgloglas block, fluix block, snowglobe(wither star+7 biomes).
  Side quests on way: 1019 (4 energetic alloy), 1032 osmium compressor(4 enriched gum,2 adv circ,2 bucket,steel casing) ->994 ->987 ->972 ->971; 986, 1031, 975, 1014, 1033, 1727.
  Running: infuser (enriched alloy), arc (12 energetic alloy + 8 energetic silver: inputs slots 0,1,3,4 additives 12,13), squeezer HOP dust.

## Session (tick ~11.35M): Q1630 done (197). Findings:
- OFFHAND SHIELD BLOCKS entity interactions (runic shears did nothing until shield moved off offhand). Keep shield in inventory.
- Fey crafter requires UNDAMAGED armour etc. (damaged stays in crafter slots; right-click & shift-take back).
- Arc furnace ~15RF/t: ops of 512RF/t x200t run in parallel, ~17k ticks each; just wait (electrodes 23-25).
- click_slot uses CONTAINER numbering (5-8 armour, 36-44 hotbar, 45 offhand), g.inventory() uses 36-39 armour, 40 offhand.
- Mesa basin around (-265,65,-9) has zombies/witches/skeletons/creepers in shade: died there twice. Grave block readable with block_at; stand in + sneak.

## Session 'ch6 build' (global tick ~11.3M, status tick ~193k) quests 197
- Mining tunnel route from base: mtrip.walk_to((-223,264)) -> (-205,50,263) -> (-190,40,262)..(-125,40,262). Return reverse then mtrip.go_base().
  NEVER go east of x=-108 at y40 near z=262: lava (I opened a lava flow at -106,42,262). Grave there recovered. All gear OK.
- Deaths underground came from spiders/husks in caves at y35-40. mtrip.go_base boxes itself in (box.build) before /spawn if threatened.
- Eye of Gaea recipe (IE arc): snowglobe:1 + mekanism:atomicalloy + controlcircuit:2 + plustic:osgloglasblock + AE2 fluix_block.
- Pulverized obsidian only via IE CRUSHER multiblock (R.multiblock('crusher')): 10 steel scaffolding(metal_decoration1:1),
  1 redstone eng block(metal_decoration0:3), 10 light eng(metal_decoration0:4), 8 steel fence(metal_decoration1:0), 9 hopper.
  Need ~84 iron (arc doubles ore), 30 copper, 20 osmium, ~44 steel. Iron mech component = 2 iron plate + osmium ingot (eng workbench).
- Then Mekanism osmium compressor -> refined obsidian ingot + glowstone ingot -> osgloglas.
- Diamonds: Q1622 pouches reward 8 diamonds; Q930 (nether star) 16.
