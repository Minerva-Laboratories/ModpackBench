# NOTES
- /work/h.py: g, t(f,*args) prints result or refusal, inv(), st(). /work/rec.py: mk(item), us(item), show(recipe).
- Home: tiny compact machine at overworld (dim 0) 771,122,259. Inside = dim 144, inner room x1-3 y41-43 z1-3 (walls 0 and 4, 40 and 44).
- Enter: hold PSD, right_click the machine. 2 PSDs carried (spare from Q142).
- Punching walls (empty hand, 8 ticks) costs ~1 health per hit; food 20 regenerates it.
- Dirt: 4 dirtdust. Rummage dirt = right click with empty hand, air above it; 25% to become farmland.
- Toggling sneak (h.grow) speeds crop growth; bonsai ripe at meta 7. No health regen below food 18. Bonsai/wheat need farmland (rummage dirt until it converts).
- Crafting station placed at 2,41,3 (home room). Farm cells: 1,41,1 / 1,41,3 oak bonsai, 3,41,1 / 3,41,3 wheat. h.farm(rounds) grows+harvests, h.claim() claims rewards.
- Crafting station item: crafting table (4 planks) then shapeless 1:1.
- Furnace at 2,42,3 on top of the station; h.furnace(item,meta,count,fuel) loads it and takes output. poopfuel (poop+wheat) burns 6400 ticks = 32 items.
- Coarse dirt being rummaged at 2,41,1 (beetroot + sugarcane seeds). Bonsai ripe: right click = 4 cuttings, replants.
- Chest at 1,41,2: h.store((item,meta),..), h.take((item,meta,count),..), h.chest(). h.station((item,count[,meta]),..) crafts in the station. h.trash((item,meta),..).
- Keep inventory free: g.empty_hand() fails when the inventory is full.
- Wooden crucible 3,41,2 (seeds -> water, 250 mB each), wooden barrel on top 3,42,2 (1000 mB water + dust = clay).
- Q15 reward choice taken: slow radaway (for Q139, which also needs golden apple + golden carrot). Radaways, uranium block, gold, strongbox, hoppers, sieve in the chest.
- h.free_hand() copes with a full inventory. Reward choices: g.quest_claim(id, choice).
- PLAN Q23 Small Compactor (multiblock 'modularmachinery:compactor', 2x2 footprint, 3 high): 4 modularium + 2880 RF -> 1 compact machine wall; 26 walls -> tiny machine. Modularium = smelt blend (4 iron dust, 4 uranium grit, 1 redstone). Needs decay generator + uranium block for power. Needs part of the home room cleared.
- Second chest at 2,41,1 (h.CHEST2; chests cannot open right under the ceiling y44). h.crush(block,0,n,steps) hammers cobble->gravel->sand->dust in cell 1,42,2 (above the chest; keep it empty).
- Iron pickaxe on floor [2,40,2] (180 hits, ticks=11): 79 redstone, 43 uranium grit, 20 silver, 30 gold grit, 8 flint. Decay generator, uranium block, gold ingots are in the first chest.
- IE metal metas: 0-8 ingots copper, aluminium, lead, silver, nickel, uranium, constantan, electrum, steel; 9-17 the dusts in the same order; 18 iron grit, 19 gold grit. thermalfoundation:material:129 = tin ingot.
- NEXT: 12 modularium (12 blends: 48 iron grit, 48 uranium grit) -> 6 casings -> auto clicker (Q24) + controller, input bus, output bus, energy hatch (Q23).
- Auto clicker made (Q24). Tiny compact machine can also be CRAFTED: 4 walls + 4 planks + 1 casing (Q10). 1 compactor run = 4 modularium -> 1 wall.
- Building compactor parts (Q23) now; need 3 brick blocks (2 more: 2 clay = 2 dust + 2000 mB water, 8 balls smelted).
- Outside (dim 0) is only a shaft x771, y123-126, z258-259; the home machine is at 771,122,259 (top face visible from 771,123,258). Leave home: hold PSD, g.use(). Storage chests there: h.OUT1 [771,124,259], h.OUT2 [771,125,259].
- COMPACTOR PLAN in home room, columns x2-3, z1-2 (rotation 270 of the layout): bottom y41: hatch (2,2), controller (2,1), bricks (3,2),(3,1); y42: hopper facing north (2,2), output bus (2,1), glass pane+brick = check with rotation (orig C at (x0,z1), F at (x1,z1)); -> brick (3,2), pane (3,1); y43: upper facing north (2,2), input bus (2,1), slabs (3,2),(3,1). Decay generator (2,41,3) touching the hatch, uranium block (2,42,3). Player stands in column (1,2). Needs first: 16 modularium. 4 walls = Q11, + casing + 4 planks = tiny machine (Q10).
- REARRANGING home for the compactor (tick ~103000): inner chests, crucible, barrel, wheat (3,1) and furnace taken down; contents in OUT1/OUT2. 19 modularium in the inventory. Player cell becomes [1,41,2]. Pane goes to (3,42,1), controller must face west (place it from x=1).
- COMPACTOR WORKS (home room, player cell [1,41,2]). h.bus_load('modularmachinery:itemmodularium',4) then ~250 ticks, h.bus_take() -> 1 wall. Bus slot number is 36 (outside main/hotbar), holds 4 per load. Crafting station now at [2,43,3], generator (2,41,3), uranium block (2,42,3). Bonsais (1,1),(1,3) still in place; furnace, crucible, barrel, 2 chests are carried or in the outside chests.
- 40 quests. SECOND tiny machine (workshop) at dim 0 [771,126,258], entered with PSD from the shaft; you arrive inside dim 144 at [1026, 41, 2].
- PATH TO Q92 (order): 72 hemp seed, 71, 78, 70, 69, 67 sewage bucket, 89 niter, 37 sawmill, 85, 51 gunpowder, 50, 35 steel, 61 power, 53 sugarcane seed, 43 prestoff, 42 leather, 80 treated wood, 62, 60 metal press, 73, 65 more room, 47 crusher, 46, 57, 97 melter, 45, 44, 90, 108, 105 miniaturization, 102 ender pearl, 101, 111, 116 high impact compactor, 113 diamonds, 115, 104, 5 bedrock breaker, 93 bedrock pickaxe, 66 tunnel tools, 92.
- Checkbox quests: tick only after doing what they say (149 set spawn with PSD shift+right click; 184 needs a real thermoelectric array; 136 is just a joke text).
- Workshop room interior x1025-1027, y41-43, z1-3. Fixtures: station.. see below.
- Workshop: chests h.W1 [1025,41,2], h.W2 [1026,41,1]; crucible (1027,41,2), barrel (1027,42,2); free cell [1026,41,2]; spawn point set there. h.enter_ws(), h.leave().
- 43 quests. Workshop farm plan: water source at (1027,41,3) corner, sugarcane on dirt (1026,41,3), hemp on farmland (1025,41,3) (fiber -> string Q71/Q78). Jungle bonsai sapling + water source = jungle sapling (Q100, uses up the source). h.rummage(item,meta,cell,n).
- 45 quests. Sewage = water source + poop dropped into it (happened by itself in the free cell when sneaking); scoop with g.right_click([1026,40,2],face='up') holding the bucket. Hemp: break only the TOP block (y43), it regrows. Sugarcane needs water next to its dirt (1026,41,3). Station in the workshop at [1026,43,1].
- Bucket water into the corner without flooding the free cell: g.right_click([1027,41,4],face='north',hit=[0.3,0.9,0.0]). Farm loop h.wsfarm(n): grows, cuts hemp top (1025,43,3) and cane top (1026,43,3), feeds seeds to the crucible.
- Workbench (Q80) needs 1 more treated plank (8 planks + sewage bucket -> 8). Then prestoff = paper thrown in sewage, 3 prestoff = leather; niter = dust in sewage.
- 49 quests. h.toss(item,meta,count) drops things into the corner fluid (stands on the dirt block first). h.corner_water() refills it, h.corner() shows it; poop in water = sewage. Jungle sapling (item) kept in the inventory for cocoa (Q99).
- 50 quests. Paper in sewage consumes the source (1 water bucket + 1 poop per prestoff); 1 dust -> 2 niter and the sewage turns back into plain water (costs 1 poop, no water). h.make_sewage() refills the corner and drops poop in.
- 52 quests. Poop comes about once per 30-50 wsfarm rounds (~5500 ticks each). Misc items (fences, mesh, sieve, seeds, saplings, clipboard, leather, 3 modularium) are in h.W2. 8 niter in the inventory for gunpowder.
- 54 quests. Sieve with string mesh at h.SV [1025,42,2] (above W1, chest still opens): hold dust, right_click once to load, then empty hand right_click until it is done. h.ws_pebbles(), h.ws_crush(item,n,steps), h.sift(item). Goal: 2+ sulfur (7% from dust) for gunpowder; 4 sand kept for TNT.
- Wood: h.home_wood(rounds) (from the workshop; ends in the shaft) farms the two home bonsais. Iron hammer from OUT1 is used by ws_crush.

- Home entry point reset to the free cell [1,41,2].
- 55 quests. 2 sulfur + 8 niter + 4 sand + bone meal in hand; sawdust still needed (sawmill: 1 bonsai cutting -> 2 planks + 1 sawdust; do NOT turn all cuttings into planks). Batch: sawmill (Q37), fabricator (Q49), vacuumulator (Q152) = iron 28, tin 16, copper 21, glass 12, gold 2. New furnace goes to h.WF [1025,43,2] above the sieve. ALWAYS break furnace/machines with a pickaxe in hand or they are lost.
- 58 quests (Q37 sawmill, Q49 fabricator, Q152 vacuumulator done). Workshop power: decay generator #2 at (1027,43,1), uranium block (1027,42,1), sawmill at h.SAW [1027,43,2] (touches the generator). Then cuttings -> sawdust -> gunpowder (Q51) -> TNT (Q50) -> steel (Q35).
- Sawmill powered and working at h.SAW. h.home_wood(rounds,make=False) keeps the cuttings; h.saw() turns them into planks + sawdust.
- 60 quests (Q85, Q51, Q50 done); 1 TNT in the inventory. NEXT: Q35 steel = explode iron blocks with TNT, in a spare tiny machine (not in the workshop/home!), not in water, not in a claimed chunk.
- Steel: placed iron block hit by an explosion -> 75% chance of 6 steel dust (IE metal:17). dim 144 rooms are unclaimed ("Wilderness"), the shaft in dim 0 is claimed. Plan: THIRD tiny machine as blast room (16 modularium for 4 walls + 2 for a casing + 4 planks), placed for now at dim 0 [771,126,259] (blocks chest OUT2 while there). Flint and steel to light the TNT.
- DANGER: when a pickaxe breaks during left_click, the remaining hits are bare-handed and cost health (dropped to 1.0 once). ws_punch now caps hits at uses_left. h.eat() eats bread up to food 18.

- 62 quests (Q35 steel done, tick ~258900). BLAST ROOM = third tiny machine at dim 0 [771,126,259] (blocks chest OUT2 while it stands there), inside dim 144 x2049-2051, y41-43, z1-3, arrive at [2050,41,2]. Recipe that works: TNT at (2050,41,1), 9 iron blocks in the cells around it, light it with flint and steel from [2050,41,2], leave with PSD, wait 120 ticks, go back in and pick_up(): 9 blocks gave 48 steel grit (metal:17). Smelt it to steel ingots.
- g.inspect on air raises Refused. Spare machine casing (1) and 18 modularium in the inventory.
- NEXT: smelt steel; Q34 steel pickaxe, Q61 thermoelectric generator + uranium block + water bucket, Q41 blaze rod, Q62 molds blueprint + plate mold, Q60 metal press. Regrow wheat (bread, poopfuel).

- 63+ quests. IE engineer's hammer (immersiveengineering:tool:0) in the inventory; 43 steel ingots made. Workshop farmland (1025,41,3) now grows WHEAT: h.wheatfarm(rounds) (~1 wheat per 900 ticks), wheat + poop = poopfuel (one lasts many smelts). Steel pickaxe on the floor (ws_punch('thermalfoundation:tool.pickaxe_steel',120,10)) gives lapis (minecraft:dye:4), quartz, flint, NC dusts 3/5/6/7.
- Inventory fills up fast: a full inventory makes take()/furnace() crash, so store() bulk (redstone, dusts, hemp) in W1 first.
- Q61 parts: 3 steel + 5 constantan plates + copper coil block (8 LV coils = 8 copper wire + 2 sticks, + iron); uranium block = 9 uranium ingots; water bucket. Plates = ingot + hammer.
- Q62 parts: blueprint molds = steel plate, 3 lapis, 3 paper; plate mold = 5 steel plates + wire cutters on the engineer's workbench.
- Q60 parts: heavy eng. block x2 = 4 steel, 2 steel mech. components (4 steel plates + copper each), 2 pistons, electrum; redstone eng. block x2 = 4 iron, 4 redstone, copper; scaffolding x6 = 3 steel + 3 steel rods; 2 conveyors.

- Q61 done, Q62 parts made (blueprint molds, plate mold). ENGINEER'S WORKBENCH stands in the blast room at (2050-2051,41,1), opened from [2050,41,2]; REMOVE IT before the next TNT blast. Its window: blueprint in slot 0, inputs from slot 9 on (cutters 9, plates 10), results appear in slots 1-8 (1 = plate mold). Never load onto a filled slot, it swaps.
- Water bucket: g.right_click([1027,41,4],face='north',hit=[0.3,0.9,0.0]) scoops the corner water and pours it back.
- W1 and W2 are FULL: need more storage.

- 67 quests (Q60 done, tick ~499500). All metal press parts in the inventory. PRESS LAYOUT (bottom to top, each row along one axis): y0 scaffolding, redstone eng. block, scaffolding; y1 conveyor, piston, conveyor; y2 heavy eng. block over the piston. Needs the plate mold + power (2000 RF per smash).
- h.wheatfarm now repairs the farm (h.farm_ok: water, hoe, wheat, cane). NEVER run it without water in the corner: farmland turned to dirt once and 190000 ticks were wasted; poop only comes while crops are growing.
- h.enter_blast(), h.BC = storage chest in the blast room, h.WB = engineer's workbench. Conveyor craft needs nbt='conveyorType:"immersiveengineering:conveyor"'.
- PLAN Q73 + Q65: 20 walls + 5 casings (1 in W1) = 88 modularium (18 in W1). So ~70 blends = 280 iron grit (4 stone pickaxes), 280 uranium grit (68 in BC, 3-4 iron pickaxes), 70 redstone; 16 planks for the tiny machines. Smash 4 tiny machines in the press, then 4 walls + 4 smashed + casing = small machine.

- DANGER 2: starved to health 1.0 / food 0 at tick ~528700 while punching. h.ws_punch now calls h.fed() first (eats, bakes bread, raises Hungry). Keep 5+ bread; long farm/furnace waits also cost food.
- Third chest h.BC2 [2051,41,2] in the blast room (silver, gold, nickel grit, NC dusts, uranium ingots). 49 modularium blends in the workshop furnace, 17 modularium in hand, 18 + 1 casing in W1.

- COMPACTOR POWER: one uranium block gives only 4 RF/t and decays after ~24500 ticks to U-238 (almost no power); a wall takes 2880 RF. Overloading the input bus with low power left the machine stuck: hatch and generator read 0 forever, even with new uranium. FIX: empty the input bus, mine the energy hatch (2,41,2) with the steel pickaxe and put it back. h.compact() now loads 4 at a time with a full buffer only.
- Home: cell (1,41,3) is open now (farmland + bonsai removed, sapling in the inventory) so that the generator (2,41,3) can be seen. A uranium block item fell to (3,42,3), out of reach.

- METAL PRESS FORMED in the blast room, back row z=3 (x2049-2051, y41-43). RULE: the piston must face DOWN. Placed at y43 (above eye level) a piston faces down; a sticky piston at y41 (placed from on top of a chest, faces up) pulsed with a redstone block at (2050,41,2) pulls it to y42. Then replace the sticky piston with the redstone engineering block, heavy block on top, engineer's hammer on the piston's north face. NO TNT in this room any more: press, workbench and two chests stand there.

- PRESS WORKS: h.press_feed(item,meta,out,n) from [2050,41,2]; west belt = input, 2000 IF and ~120 ticks per smash, h.press_info() shows the charge. To charge it: decay generator at (2050,43,2) touching the top block, uranium blocks at (2051,43,2) and (2049,43,2) (8 RF/t); take the generator and the west uranium block away again to climb on the chest.
- Q65 needs 4 walls + 4 smashed + casing: 3 walls in hand, 1 more wall = 4 modularium (iron grit + uranium grit are in BC2).

- 69 quests (Q73, Q65 done, tick ~600300). SMALL MACHINE (compactmachines3:machine:1, 5x5x5 inside) is in the inventory, not placed yet. NEXT: Q47 crusher parts, Q222/Q224/Q221, then Q46 and on along the path to Q92.

- 73 quests (Q222, Q136, Q39, Q52 done). Poop injector blueprint and cake in the inventory. Q47 plan: steel is exactly enough (19 ingots + 1 rod + 4 scaffolding in BC): 3 fence crafts, 1 scaffolding craft, 9 rods. Iron needed ~105 (45 hoppers, 20 + 40 plates for 10 light eng. blocks), copper 25 (27 in W1), 72 planks for 9 chests.
  Place for the small machine: replace chest OUT1 (771,124,259) with it, move OUT1's contents into the new room.

- SMALL MACHINE placed at dim 0 [771,124,259] (OUT1 chest is gone). h.enter_small(). Inside dim 144 x3073-3077, y41-45, z1-5. Bonsai farm on the floor at z4-5 (dirt/farmland, water in the corner (3077,41,5)), stand at [3075,41,3]. Crusher is to go on z1-3.
- To place at 771,124,259 stand at [771,123,258].

- Bonsai farm works: h.bonsai(rounds) in the small room, ~100 cuttings per 6000 ticks. Keep a FREE inventory slot or the cuttings stay on the floor. Crafting table h.CT, chest h.C1 (grits, generator, uranium block, modularium 4, cake, redstone block) in the small room.

- ALL crusher parts are in the inventory. LAYOUT (small room): front row0 = z3, row1 = z2, row2 = z1; w0 = x3073 ... w4 = x3077; y41-43. layer0 rows ABABB/ABABB/ABBBB, layer1 ACCCD/ACACA/ACCC., layer2 .EEE. x3 (A light eng., B scaffolding, C steel fence, D redstone eng., E hopper). Form with the hammer on (3075,42,3) south face. Energy port expected at (3073,42,2): generator on top at (3073,43,2). Output expected at (3075,41,4).
  The z4 row becomes standing room; the arrival point must be moved off [3075,41,3] with the PSD first.

- 74 quests. CRUSHER FORMED (Q47) in the small room, z1-3. Energy port (3073,42,2), 0/32000 IF at first. Table h.CT and chest h.C1 are now at (3073,41,4) and (3073,42,4), arrival point and stand = [3075,41,4]. Generator goes on (3073,43,2), placed from on top of the chest [3073,43,4].

- Crusher is powered: generator (3073,43,2) + uranium (3073,44,2), ~4 IF/t, 2000 IF per small machine.
- BIG GRIND for Q46 + Q57: normal machine = 4 smashed small machines + 4 walls + casing. One small = 20 walls + 5 casings (~90 modularium) + 16 planks. Total ~380 modularium = ~1500 iron grit + ~1500 uranium grit + ~380 redstone + ~84 walls x 2880 RF. Make one small first (Q46). Look for the best pickaxe for uranium and stronger power for the compactor (thermoelectric generator, several uranium blocks around one generator).

- BEST PICKS (one sure drop per hit on the wall): thermalfoundation:tool.pickaxe_constantan -> iron grit; nuclearcraft:pickaxe_tough -> uranium grit; thermalfoundation:tool.pickaxe_electrum -> redstone. Constantan grit x2 = copper grit + nickel grit (shapeless), smelt, 3 ingots + 2 sticks = pick. Tough alloy needs the NC alloy furnace (lithium dust 6 + ferroboron = steel + boron dust 5).

- MEASURED: constantan pick = 275 hits = 275 iron grit in ~2750 ticks (costs ~7 food). 290 iron grit + 3 constantan ingots (one more pick) in the inventory.
- PLAN: build the NC chain first (needed for Q97 anyway): manufactory (4 lead, redstone, 2 flint, piston, copper solenoid) -> graphite dust from charcoal -> basic plating (graphite + lead) -> alloy furnace (4 basic plating, redstone, 2 brick, furnace, solenoid) -> ferroboron -> tough alloy -> tough pick (uranium grit).

- ORDER CORRECTED: oak sapling = bonsai oak sapling dropped in water, but a tree does not fit in a 5-high room, so log/charcoal/graphite and the whole NC chain (tough pick too) come AFTER Q57 (normal machine 7x7x7). Uranium grit for now: iron pickaxes (~25 needed), try the 2 auto clickers from OUT2 with them.
- Second chest of the small room: h.C2 = (3077,43,3), on top of the crusher corner. OUT2 is being emptied into it.

- OUT2 is gone; its goods are in h.C2 (2 auto clickers in the inventory). A few cheap drops (7 gold ingots, grits, glass panes, a chest) lie out of reach in the shaft: ignore them.

- AUTO CLICKERS WORK (h.ACS, small room): put a pickaxe in slot 0, setting click=left, speed 0 needs no power: 1 wall hit per 100 ticks, no food cost, drops fall at the west wall. h.clickers(tool,ticks) runs them. Speed 1: 75 ticks/3 RF, 2: 50/5, 4: 15/25, 8: 1/500.

- Small room farm: 3 wheat + 2 bonsai plots, tended by h.clickers() (79 wheat in 21000 ticks). h.purge() trashes surplus gold/silver grit, flint, seeds, dusts; clickers() calls it when fewer than 6 slots are free. Do h.purge() BEFORE crafting when the inventory is full.
- Yield of 2 clickers with iron picks: ~100 uranium grit per 21000 ticks. Need ~1500 in total, so more clickers are worth it (7 stone + redstone + casing each).

- BUG FIXED: ws_punch trashed ALL pickaxes of a kind when one wore out (lost 4 new iron picks); it now trashes only the worn one (by damage value). h.ws_wear(tool,n) uses up n picks by hand: iron pick = ~69 uranium grit in ~2800 ticks, ~5 food.

- Tick ~726000: 72 modularium + 904 uranium grit in the inventory, 52 blends in the workshop furnace without fuel. Blend (contenttweaker:modulariumblend) must be crafted at a station (3x3). Goal ~380 modularium in total for Q46 + Q57.

- h.free_hand() now never keeps the PSD in hand (a click with it had thrown me out of the room). Uranium grit is stored in h.C1/h.C2 (small room), iron grit is in the inventory.

- Tick ~744500: second furnace h.SF (3076,44,5) in the small room. Blends: 52+ in the workshop furnace (10 poopfuel), 31 in SF, 145 in the inventory; 72 modularium in hand. NEXT: 3 uranium blocks (27 uranium ingots) around the home generator (2,41,3): (2,42,3), (1,41,3), (3,41,3), then press ~80 walls.

- Tick ~767500: 200 modularium, 3 uranium blocks, 36 blends, 98 uranium grit, 211 iron grit in the inventory; 64 blends in SF, 64 iron grit in the workshop furnace. NOW: home, uranium on (2,42,3) and (1,41,3), h.compact(n).

- Home compactor runs at 8 RF/t (uranium on (2,42,3) and (1,41,3), placed tick ~768000, good until ~792000). h.compact(n) now handles the hidden generator: ~395 ticks per wall. TOTAL for Q46+Q57: 84 walls (336 modularium) + 21 casings (11 crafts = 44 modularium + 11 redstone blocks) + 64 planks.

- Tick ~793000: 8 tiny machines, 2 casings, 13 walls, 64 modularium in the inventory. Blast room: new decay generator at (2050,43,2), uranium placed against the side walls (click (2052,43,2) west face and (2048,43,2) east face). To feed the press from on top of BC, generator and west uranium must be removed again.

- 75 quests (Q46 done, tick ~795000). Tick ~801800: 2 of 4 smallsmashedmachine are in the inventory (counted). crusher_feed aim fixed to [3074.5,45.0,2.5]; the old lower aim hit the hopper wall and the machine came back whole. h.crusher_feed(item,meta,n) feeds the crusher. Still needed for Q57: 2 more small machines (40 walls, 10 casings, 32 planks) + 4 walls + 1 casing.

- Tick ~814800: 12 casings crafted, 7 tiny machines + 5 casings + 2 smashed small machines in the inventory; decay generator (2050,43,2) and uranium (2049,43,2),(2051,43,2) are placed in the blast room and charge the press (8 IF/t). Remove generator and west uranium again before press_feed. Home has fresh uranium at (1,41,3) since tick ~802050 (good until ~826000). bus_load now tops up from several stacks. NEXT: 14 walls at home, 8th tiny machine, smash 8 tiny, 2 small machines, crusher_feed them, normal machine (Q57).

- Tick ~822600: all 4 smallsmashedmachine made, normal machine (compactmachines3:machine:2) crafted in the small room for Q57 (check the inventory). press_feed and crusher_feed both worked for every item. NEXT: place the normal machine (7-high room for trees), then Q64 sapling, Q63 log.

- Tick ~822700: normal machine placed in the shaft at dim 0 [771,125,259] (h.NM, h.enter_normal()); its room is in dim 144, arrival [4100,41,4]. NEXT: bonsai sapling thrown into water (small room water (3077,41,5)) = oak sapling (Q64), grow it in the normal room (Q63 log).

- Tick ~829600: Q57 and Q64 completed (77 quests). Jungle sapling (stage 1) on dirt at [4100,41,6]/[4100,42,6] in the normal room, torch at [4101,41,5]; only a 4-high trunk fits, so growth needs many attempts (check h.enter_normal()). Bone meal is used up. Bonsai sapling -> oak sapling needs a full water source and consumes it. 4 bonsai oak saplings in the inventory.

- Tick ~904200: RULE: a tree needs 2 clear blocks around the crown, so in the normal room the sapling must stand at x4099-4101, z3-5 (z=6 never grew). Jungle sapling moved to dirt [4100,41,5], h.TREE=[4100,42,5]. Saplings only get growth ticks while I am in the room. Normal room: chests h.CN [4100,41,2] and h.CN2 [4102,41,2], crafting table h.CTN [4098,41,2]; h.nr_wear(tool,n) wears picks on the floor there. CN2 holds ~1470 uranium grit (21 iron picks gave that in ~59000 ticks). Large machine (Q90) needs about 6000 iron + 6000 uranium grit in total.

- Tick ~958000: normal room has 4 more chests (h.NR_CH). Iron + uranium grit is turned into modularium blend there (h.nr_blend(), 8 grit -> 1 item, saves space). h.go_room('small'|'ws'|'blast'|'normal') enters a room and checks the arrival. h.chest_counts(pos) lists a chest. Mining with iron picks next to the tree: h.nr_wear(tool,n). The furnaces SF and WF hold iron (64 each, ~32 done when last seen) and need poopfuel; poop is used up.

- Tick ~1039200: both farms have their water back: (3077,41,5) and (1027,41,3). Pouring water: click a WALL face behind the cell with hit (0..1), e.g. right_click([1027,41,4],face='north',hit=[0.5,0.5,0]), and check that the source is in the right cell; clicking the floor through crops floods the wrong cell.

- Tick ~1080400: Q63 done (4 oak logs in hand, 6 oak saplings; oak replanted at h.TREE). Oak grew after ~40000 ticks in the room. Stock in the normal room: CN2 ~700 uranium + ~1040 iron grit, NR_CH[1] 224 blends + 1344 iron grit + 128 uranium, NR_CH[0] 80 blends + 393 uranium, NR_CH[2] ~957 uranium + 287 redstone, NR_CH[3] 955 uranium + 99 iron ingots + poop + buckets. 64 constantan ingots are smelting in SF. NEXT: charcoal -> graphite dust -> basic plating -> alloy furnace -> tough alloy -> melter (Q97).

- Tick ~1081000: BLAST ROOM MACHINE MOVED: it now stands inside the normal room at [4103,41,3] (it was hidden behind the normal machine in the shaft). h.enter_blast()/go_room('blast') handle it. RULE: compact machines can be mined with a pickaxe and placed again, the item keeps its room (nbt coords:N). Rooms: 0 home, 1 workshop, 2 blast, 3 small, 4 normal. Shaft cell [771,126,259] is empty now but hidden; the normal machine is placed by clicking [771,125,260] north.
- NEXT for Q97: manufactory (4 lead ingots, redstone, 2 flint, piston, copper solenoid); charcoal -> manufactory (dustCharcoal 200 ticks) -> manufactory (graphite dust 100 ticks). Copper is short: stone picks give copper.

- Tick ~1113000: normal room has 3 furnaces (h.NF, h.load_furnace(pos,item,meta,n,fuel)), manufactory at [4103,41,5] with decay generator [4103,42,5] and uranium beside it (stand [4102,41,5] to place things). h.nr_chop() cuts and replants the oak. NEXT: charcoal -> dustCharcoal -> graphite dust in the manufactory (run it through twice), basic plating (2 graphite + 2 lead -> 2), alloy furnace.

- Tick ~1123700: alloy furnace at [4103,42,4] (h.AF), generator [4103,42,5] (h.GEN) with uranium on 2 sides; 2 bricks were made from clay (dust into the water barrel (1027,42,2) in the workshop). No steel left: 9 steel blocks plan = TNT (5 gunpowder + 4 sand) + 9 iron blocks (96 iron ingots in stock) in an EMPTY spare tiny machine (needs 4 walls, casing, 4 planks). Gunpowder x3 = 4 niter + sulfur + sawdust; niter = dust in sewage, sulfur = 7% from sieving dust (h.sift, sieve above W1). Stock: 1 gunpowder, 22 sawdust, 14 boron dust, 22 lithium dust. Melter needs 20 tough alloy.

- Tick ~1139400: for the TNT I have 4 sand + 1 gunpowder + 22 sawdust in W2 and 3 sulfur, 5 dust, 5 bone meal in the inventory. MISSING: poop, 1 per sewage source (4 needed: 4 dust -> 8 niter -> 2 crafts of gunpowder). No poop anywhere; get it with h.wheatfarm in the workshop. Alternative pulped bioblend in sewage -> 3 poop needs biomass (no source yet).

- Tick ~1151700: TNT x1 is in the inventory (plus 2 gunpowder, 1 sulfur, 1 poop). Poop rate with h.wheatfarm in the workshop: 5 in ~11500 ticks. h.make_sewage() + h.toss(dust) = 2 niter per poop. NEXT: 16 blends -> modularium (furnace in the normal room), 4 walls at home (compactor, needs fresh uranium blocks, 2 in CN), casing in CN, 4 planks -> tiny machine; 9 iron blocks; blast -> steel.

- Tick ~1165100: home generator has fresh uranium at (1,41,3) and (2,42,3) (good for ~24000 ticks). 4 spare walls + a new tiny machine in the inventory; it goes to [4103,41,2] in the normal room as BLAST SITE (TNT + 9 iron blocks are in the inventory, flint and steel comes from W1).

- Tick ~1165500: BLAST SITE works: tiny machine #5 at [4103,41,2] in the normal room (enter from [4102,41,3], arrival [5122,41,2]); TNT at (5122,41,1), iron at x5121/5123 z1-2 y41-42 and (5122,42,1). 9 blocks gave 30 steel grit (metal:17). NEXT: alloy furnace h.AF: steel grit + boron dust -> 2 ferroboron, ferroboron + lithium dust -> 2 tough; need 25 tough in total (melter 20, ingot former 5).

- Tick ~1167700: h.alloy(a,b) loads the alloy furnace (a,b = (item,meta,n); output slot 2 is taken). Ferroboron run (8 steel + 8 boron -> 16) works, ~400 ticks each. Then 13 ferroboron + 13 lithium dust -> 26 tough alloy (nuclearcraft:alloy:1).

- Tick ~1178200: 26 tough alloy (alloy:1) + 1 ferroboron + 2 basic plating + 22 steel grit in the inventory. Melter still needs 2 basic plating (2 charcoal -> manufactory twice), 4 steel ingots, bronze, 3 nether brick, servo. NR_CH[1] and CN2 are FULL; spare iron grit is in NR_CH[0] and NR_CH[2].

- Tick ~1181000: LAVA ROUTE (stone crucible needs an ender pearl, so not yet): 2 steel ingots -> 4 steel rods -> burn in fire (60 ticks) = blaze rods (Q41) -> manufactory gives 4 blaze powder each -> squeezer (jump on it, lever resets it) next to a stone barrel (Q86): 4 powder = 1000 lava, + redstone = netherrack (Q59) -> smelt = nether brick (3 for the melter; Q58 needs Q83 first). Squeezer must be crafted again (old one is gone). 4 advanced plating + servo + 4 steel ingots + 10 tough alloy are in the inventory.

- Tick ~1184250: Q86 and Q41 done. BLAZE RODS: fire at (5121,41,1) in the blast site, throw steel rods one at a time from the OPPOSITE corner [5123,41,3] (closer = picked up again), wait 80 ticks, pick_up. 4 blaze rods + chassis (part:12) + 4 advanced plating + servo in the inventory; only 3 nether brick missing for the melter (Q97).

- Tick ~1188000: Q59 done; squeezer h.SQ [4100,41,3], stone barrel h.SBA [4101,41,3], lever h.SQL [4099,41,3] in the normal room. h.squeeze() = one blaze powder -> 250 mB lava (h.barrel_mb()); at 1000 right-click redstone on the barrel -> netherrack. Melter (Q97) crafted from 3 nether brick, see quest state.

- CORRECTION (tick ~1188000): NC "chassis" = nuclearcraft:part:10 (4 lead + 4 steel ingots + 1 tough), NC "servo" = part:7 (2 ferroboron, 2 redstone, 3 steel, 1 copper ingot). part:12 is only a Steel Frame (one was made by mistake) and material:512 is the THERMAL servo. Melter NOT crafted yet: missing part:10 and part:7. Ingot former = 4 basic plating, hopper, 2 ferroboron, part:10, 1 tough. Steel budget: 17 grit = 11 ingots + 2 ferroboron runs + 4 spare.

- Tick ~1189600: Q97 DONE (81 quests by count; melter in the inventory). h.nf_fuel(pos,item,meta,n) fuels a normal-room furnace; 4 bonsai cuttings = 4 planks. NEXT Q45: ingot former = 4 basic plating (have 2, 2 more need 2 charcoal -> graphite), hopper, 2 ferroboron (have 3), part:10 chassis, 1 tough.

- Tick ~1194100: Q45 DONE (82 quests by count). Melter + ingot former are in the inventory. NR_CH[2] is now a DOUBLE chest (54 slots, second half at [4097,41,4]). nr_wear punches floor cell [4101,40,4]. NEXT Q44: fresh normal machine -> melter -> compactfluid -> ingot former = normalsmashedmachine; Q90 needs 4 of them + 4 walls + casing.

- PLAN Q44/Q90 (tick ~1194100): one normal machine = 378 modularium (84 walls), 21 casings (10.5 redstone blocks), 64 planks, 16 press smashes, 4 crusher runs; Q90 needs 4 of them + 4 walls + casing (~1530 modularium, 85 casings). Melter: 320000 RF per normal machine (400 RF/t), ingot former 10000 ticks without power. Stock then: 417 blend, 3147 iron grit, 2503 uranium grit, 136 redstone + 34 redstone blocks (BC2). Fuel is short: poopfuel (poop + wheat) = 32 smelts, planks 1.5.

- Tick ~1225100: furnaces in the normal room KEEP RUNNING while I am in the workshop. 112 modularium made, 8 poopfuel; h.wheatfarm gives ~8 poop per 25000 ticks. Uranium grit is smelted to ingots for generator blocks (9 ingots = 1 block, 4 RF/t each side for ~24500 ticks).

- Tick ~1240300: 240 modularium + 8 poopfuel in the inventory. A furnace whose fuel slot still holds planks refuses poopfuel (empty the slot first). After storing saplings nr_chop cannot replant: keep 1 sapling in the inventory.

- Tick ~1249900: 18 new walls pressed at home (4 more walls lie in NR_CH[0]); target 84 for one normal machine. Home uranium (1,41,3),(2,42,3) was still good at tick 1240400 (~525 ticks per wall). 1 spare uranium block in the inventory.

- Tick ~1265100: 48 walls + 176 modularium + 7 uranium blocks in the inventory (4 walls in NR_CH[0], 32 blends left in NR_CH[1]). NOW: 22 casings (11 redstone blocks from BC2), 33 more walls at home, melter with its own decay generator in the normal room at z=7.

- Tick ~1265200: squeezer, stone barrel and lever TAKEN DOWN again (the barrel at [4101,41,3] blocked the way to the blast machine; keep cells x4100-4102, z3 free). h.squeeze() only works after placing them at h.SQ / h.SBA / h.SQL again. Decay generator recipe: 4 lead ingots, 4 cobblestone, redstone.

- Tick ~1268400: MELTER at [4102,41,7] in the normal room (buffer 2880000 RF), decay generator on top (4102,42,7) with uranium at (4101,42,7) and (4102,43,7) = 8 RF/t; stand [4101,41,6]. 22 casings, 48 walls, 132 modularium, 5 uranium blocks and the ingot former (not placed) are in the inventory. NOW: 33 walls at home, then 16 tiny machines -> press -> 4 small -> crusher -> 1 normal machine -> melter.

- Tick ~1285200: all 81 walls (+4 in NR_CH[0]) and 22 casings are in the inventory. NOW: 64 planks for 16 tiny machines (bonsai cuttings / logs).

- Tick ~1292800: small-room bonsai farm (grow(25) + h.harvest() from [3075,41,4]) gives ~5 cuttings per 1000 ticks (1 cutting = 1 plank) plus some poop and wheat. 85 walls, 22 casings, 8 logs, 32 cuttings in the inventory -> 16 tiny machines -> press (blast room).

- Tick ~1300000: 16 tinysmashedmachine made (h.press_charge() then h.press_feed('compactmachines3:machine',0,'contenttweaker:tinysmashedmachine',8), twice). NOW: 4 small machines -> h.crusher_feed('compactmachines3:machine',1,4) in the small room -> normal machine -> melter.

- Tick ~1300600: 1 of 4 small machines crushed; the 2nd throw came back whole and health fell 20 -> 10 (probably the crusher hopper hurts when I stand/slip into it). Check position + health around each h.crusher_feed throw; eat bread first (regeneration needs food >= 18).

- Tick ~1301800: all 4 small machines crushed (4 smallsmashedmachine in the inventory). Standing on chest C1 next to the running crusher costs ~2 health per throw: go in with 20 health, at most 5 throws, then eat. NOW: normal machine -> melter [4102,41,7] slot 0.

- Tick ~1302000: FIRST NORMAL MACHINE IS IN THE MELTER (slot 0). The melter seems to start only with 320000 RF stored (had 269120, +8 RF/t). Ingot former goes to [4101,41,7] (west side of the melter, all melter tank sides are 'out'); casting takes 10000 ticks.

- Tick ~1308600: melter works (starts at 320000 RF stored, 800 ticks per machine). Ingot former stands at [4101,41,7]. While it casts (10000 ticks): farm cuttings/poop/wheat in the small room for the next 3 normal machines (192 planks, ~1130 modularium, 63 casings, 252 walls).

- Tick ~1321000: RULE: the melter does NOT push its fluid. Carry it by hand from [4101,41,6]: empty bucket on the melter [4102,41,7] takes 1000 mB compactfluid, then right-click the ingot former [4101,41,7] with the filled bucket. inspect() shows 'tanks'. First casting started (10000 ticks), result is in slot 0 of the former.

- Tick ~1332200: Q44 DONE (83 quests by count), Q90 unlocked. 1 of 4 normalsmashedmachine is in the inventory. One round for each of the other 3 = 378 modularium: 84 walls (home, ~525 ticks each), 21 casings, 64 planks, press_charge + press_feed 8 twice, 4 small machines in the crusher, melter (320000 RF at 8 RF/t = 40000 ticks: add uranium sides), bucket to the former, 10000 ticks. Final: 4 walls + 4 normalsmashed + casing = large machine.

- Tick ~1343000: PICK FACTS: tough pick (3 tough alloy + 2 sticks) = 929 uranium grit in ~10000 ticks. Electrum pick (3 electrum ingots + 2 sticks) = 100 uses = 100 redstone. Electrum grit metal:16 x2 = gold grit metal:19 + silver grit metal:12 (stock: W1, W2, BC2, ~185 gold grit). Needed for Q90: ~1016 more blend + 32 redstone blocks = ~1300 redstone = 13 electrum picks. Q157 has electrum, constantan, tough done; bronze, aluminium, nickel, boron, lead, tin, silver picks are still open.

- Tick ~1350600: MISTAKE FIXED: h.purge() threw away redstone above 320 (lost ~400); the limit is now 100000. Keep >=4 free slots when punching. Stock: 201 redstone in the inventory, 9 electrum picks (6 in CN2, 3 in the inventory) + 3 electrum ingots = 1000 more redstone. Uranium grit 929 new (704+ in CN, 225 in the inventory).

- Tick ~1361838: all 13 electrum picks used. Redstone is packed into 64 redstone blocks (32 are for the 63 casings, the rest = 9 redstone each for blend). 333 modularium blend in the inventory, 25 in CN2, 62 modularium in CN2, 64 in NR_CH[2], 32 in NR_CH[1]; 5 uranium blocks in CN2. NEXT: smelt the blend (needs poop -> poopfuel, h.wheatfarm in the workshop), then walls.

- Tick ~1364398: LAVA IS THE FUEL (replaces poopfuel): 2 steel ingots -> 4 steel rods -> h.burn_rods(n) at the blast site -> blaze rods -> h.manufactory('minecraft:blaze_rod',0,n) = 4 powder each -> h.squeeze() x4 = 1000 mB in the barrel h.SBA -> bucket -> h.nf_fuel(furnace,'minecraft:lava_bucket',0,1) = 100 smelts; the empty bucket stays in fuel slot 1, take it back. Squeezer/barrel/lever stand at h.SQ/SBA/SQL again (they block z3: take the way x4102). g.turn needs pos=.

- Tick ~1382863: home generator has fresh uranium at (1,41,3) and (2,42,3) since tick 1367000 (~24000 ticks); manufactory generator got a fresh block at (4103,42,6) at tick 1366900 (place it from [4101,41,6]); melter generator (4102,42,7): side (4101,42,7) is decayed, (4102,43,7) still good, 356700 RF stored = enough for one machine. 2 spare uranium blocks in the inventory. 39 walls in the inventory. All uranium GRIT is used up: ~255 blend short of the 1150 for Q90 -> next tough pick (3 tough alloy) for uranium, constantan pick for iron. The 3 normal-room furnaces smelt 64 blend each on lava.

- Tick ~1404282: 87 walls in the inventory (87 are enough for one normal machine: 84 + spare). Oak cut and replanted at tick 1383000; when it is grown its leaves block the squeezer (h.nr_chop(0) first). All 3 furnaces reloaded with 64 blend each at tick 1385000, 328 blend + 12 blaze powder left in the inventory, 2 furnaces hold a full lava bucket in reserve. NEXT: 21 casings (redstone blocks in CN2/BC2), 64 planks, 16 tiny machines -> press -> 4 small -> crusher -> normal #2.

- Tick ~1415040: NORMAL MACHINE #2: 16 tiny machines smashed, small machines held: 4. NEXT: h.crusher_feed('compactmachines3:machine',1,4) in the small room (health 20 first), then 4 smallsmashed + 4 walls + casing = normal machine -> melter -> bucket -> ingot former. Helper fixes: enter_blast now walks to [4102,41,3] (the lava barrel stands on [4101,41,3]); harvest() empties the hand first (PSD in hand leaves the room).

- Tick ~1417273: LAVA FUEL burns 20000 ticks by the clock, also while the furnace is empty: refill the input within ~12800 ticks (64 items) or the rest is wasted. Normal machine #2 went to the melter [4102,41,7] now (bucket its fluid to the ingot former [4101,41,7] ~800 ticks later).

- Tick ~1417329: normal machine #2 melted; former [4101,41,7] state: ['1000 mB fluid.compactfluid of 16000 mB']. Casting takes 10000 ticks, then take slot 0 = normalsmashedmachine #2 (#1 lies in CN2).

- Tick ~1431879: normalsmashedmachine: 1 in the inventory + 1 in CN2 (4 needed for Q90). 39 walls in the inventory for machine #3 (84 needed), 215 modularium, 0 blend left unsmelted outside the furnaces. h.go_home() and h.home_uranium() are new helpers.

- Tick ~1449165: 2 normalsmashedmachine lie in CN2. Machine #3: 82 walls + 21 casings in the inventory; missing 64 planks (small-room bonsai farm). Machine #4 needs ~257 more blend: uranium grit from iron picks (69 U + 104 redstone per pick) or a tough pick (needs steel: TNT = 5 gunpowder + 4 sand, 9 iron blocks). FUEL is out after tick 1436500: farm poop + wheat (poopfuel) and cuttings in the small room.

- Tick ~1475522: machine #3: 4 small machines, 2 walls, 1 casings in the inventory. NEXT: crusher (h.crusher_feed('compactmachines3:machine',1,4), hp 18+), then normal machine -> melter (469945 RF at tick 1468400) -> former. Farm rate in the small room: 68 cuttings + 5 poop + 66 wheat per 18500 ticks. 23 iron ingots for iron picks (uranium + redstone for machine #4).

- Tick ~1478412: crusher: feed ONE small machine per call and check the count; a throw can come back whole and cost ~3 health each. Machine #3 in the melter: True.

- Tick ~1493321: normalsmashedmachine in CN2: 3 of 4. For machine #4: iron picks give ~117 redstone + ~80 uranium grit each (4 picks); 3 iron picks left. Redstone is packed in blocks.

- Tick ~1529689: blend for machine #4 made (229 held + 25 in CN2, 114 modularium in CN2). ~170 redstone blocks spare (CN2 + inventory). Missing: ~250 smelts of fuel (poopfuel / charcoal / lava) and 64 planks -> farm in the small room.

- Tick ~1550247: small-room farm run for machine #4: poop 7, cuttings 80, wheat 66 in the inventory. NEXT: poopfuel -> smelt 229 blend + 25 in CN2, 22 casings, 88 walls, 16 tiny.

- Tick ~1579887: machine #4: 73 walls (88 needed incl. 4 for the large machine), 22 casings, 81 planks in the inventory; the last 62 modularium are in furnaces NF[0] and NF[1] of the normal room.

- Tick ~1587561: machine #4: 16 tinysmashed, 9 walls, 6 casings, 57 modularium in the inventory. NEXT: 15 more walls at home, 4 small machines, crusher one by one, normal machine, melter, former (10000 ticks), then large machine (4 walls + 4 normalsmashed + casing) = Q90.

- Tick ~1595165: machine #4: 4 small machines, 8 walls, 2 casings in the inventory. NEXT: crusher one at a time (hp 18+), normal machine, melter, former.

- Tick ~1597558: normal machine #4 melted and poured into the former (check its tank); ready ~10000 ticks later. Then Q90: 4 normalsmashed (3 in CN2) + 4 walls + 1 casing = large machine (machine:3).

- Tick ~1607812: large machine (machine:3) crafted: 1; Q90 state unlocked, Q108 state locked. NEXT: Q105 field projectors x4, Q102 ender pearl, Q101 giant machine.

- Tick ~1607972: Q90 DONE (84 quests by count). Q108 state unlocked. Q105 needs 4 field projectors = PSD + redstone torch + 2 diamond nuggets (thermalfoundation:material:16) + wall; nuggets come from exploding HOP graphite ingots (IE material:19) lying on the ground, 20% each.

- Tick ~1608040: Q108 DONE (85 quests by count; retrieval quests may need g.quest_check(id)). Q105 unlocked. CHAIN: 27 coke bricks (9 crafts of 4 clay balls + 4 bricks + sandstone) = coke oven (Q83) -> charcoal to coke (2000 ticks) -> IE crusher = coke dust -> IE squeezer 8:1 = HOP dust (Q81) -> smelt -> explode = 20% diamond nugget. The large machine (machine:3) is in the inventory, not placed yet.

- Tick ~1613366: large machine lies in CN2. Coke bricks need 54 cobble (18 -> dust -> clay in the stone barrel with 1000 water each; 36 -> sand -> 9 sandstone); cobble in the inventory: 55, iron hammer in the inventory.

- Tick ~1615603: crushed for the coke bricks: 36 sand, 15 dust in the inventory. NEXT: normal room: water bucket into the stone barrel h.SBA + 1 dust = clay (18x), 72 clay balls, smelt 36 to bricks, 36 sand -> 9 sandstone, 27 coke bricks.

- Tick ~1617400: WATER in the normal room: stand ON the dirt [4099,42,6], hold an empty bucket, right_click([4098,40,7],face="up",hit=[.5,1,.5]) (the floor through the water; clicking the water itself is refused); the pool refills. h.scoop_nr(n), h.clay_batch(n) (bucket + dust in SBA = clay block, taken with an empty hand).

- Tick ~1623639: coke bricks in the inventory: 27 (27 needed for the 3x3x3 coke oven, Q83). NEXT: choose a 3x3x3 spot, form with the IE hammer, coke charcoal, Q83 needs 27 bricks + 1 coal coke held at once.

- Tick ~1623850: LARGE MACHINE placed in the normal room at [4099,42,2] (on top of furnace NF[0]); its room is empty 9x9x9 at x~6145-6153, y41-49, z1-9, arrival [6149,41,5] (dim 144); h.enter_large(), h.leave(). Plan: coke oven, IE crusher, IE squeezer go in there. 2 logs smelting to charcoal in NF[1].

- Tick ~1627665: IE hammer made (keep it). COKE OVEN works in the large room at x6146-6148,y41-43,z1-3 (h.build_oven(), h.OVEN, stand [6147,41,5], input slot 0, 2000 ticks per charcoal, 500 mB creosote each = treated wood). First coke made; oven dismantled to hold 27 bricks + coke for Q83, rebuild it with h.build_oven(). NEXT: ~80 charcoal for coke dust; steel ~34 for crusher (10 scaffold, 8 fence, 9 hoppers, 10 light eng) + squeezer.

- Tick ~1627980: Q83 DONE, 90 quests completed (counted with g.quest). Coke oven rebuilt in the large room. Open: Q58 nether brick, Q81 HOP dust.

- Tick ~1651976: iron ingots in the inventory: 136, poop 3. PLAN STEEL: 2 dust in sewage (1 poop each) = 4 niter, + sulfur + sawdust = 3 gunpowder (2 more in NR_CH[0]), TNT = 5 gunpowder + 4 sand, 9 iron blocks (81 ingots) at the blast site = 30 steel grit. Needed: lava for Q58 (1000 lava + redstone in the barrel = netherrack, smelt), crusher + squeezer for Q81 (~34 steel).

- Tick ~1654673: steel blast #3 done at the site (dim 144 x5121-5123, enter from the normal room [4102,41,3] with the PSD on [4103,41,2]); the grit is smelting in NF[0] and NF[1]. Fire keeps burning at the site after burn_rods: put an iron block on it BEFORE placing TNT. Crushing works in the normal room: place on [4101,40,4], mine with the iron hammer. NEXT: 2 steel -> 4 rods -> blaze rods -> lava (Q58 netherrack), rest of the steel for crusher + squeezer (Q81).

- Tick ~1661421: Q58 state completed. Steel ingots in the inventory: 34; spare blaze powder 12 (4 = 1 bucket of lava).

- Tick ~1661643: the IE CRUSHER already stands in the small room (Q47), so only the SQUEEZER is needed for Q81. Its metal parts are crafted (inventory); still missing: 4 treated wood barrels (26 treated wood = 8 planks + 1000 mB creosote or sewage per 8) and a piston (3 planks, 4 cobble, iron, redstone). Coke: 8 coke dust per HOP dust, needs charcoal from logs.

- Tick ~1661978: LARGE ROOM: chest LC [6151,41,3] (stand [6150,41,4]) holds the squeezer metal parts, steel, iron, redstone etc.; oak saplings on dirt at [6151,42,7] and [6147,42,7] (stand [6149,41,6]), torches at [6149,41,8],[6149,41,3]. The coke oven also takes LOGS: 1 log = 1 charcoal + 250 creosote in 900 ticks. Growth test with h.grow: 163 ticks -> ['Oak Sapling', 'Oak Wood'].

- Tick ~1677543: SNEAKING GROWS TREES (h.grow, ~100 ticks for an oak). h.tree_farm(want_logs, rounds) in the large room = grow, cut, replant; ~10 logs per 1700 ticks; saplings come back only when the leaves decay (wait and pick up, more in CN/NR_CH[0]/W2). Oven started with charcoal, results in slot 1, 2000 ticks each, 500 creosote each. 8 coke needed for Q81, ~80 more for the diamond nuggets of Q105.

- Tick ~1681277: STEEL AXE (thermalfoundation:tool.axe_steel, 3 steel + 2 sticks) fells a whole trunk while sneaking (h.lr_cut3, used by h.tree_farm): ~38 logs per 2600 ticks, saplings increase. Never use the PSD hand near machines while sneaking.

- Tick ~1694999: creosote is taken in the coke oven WINDOW: empty bucket to slot 2, full one comes out in slot 3. Squeezer parts in the inventory: 4 barrels (wooden_device0:1), piston 1; the metal parts are in chest LC of the large room. ~250 logs in the inventory.

- Tick ~1695793: SQUEEZER placed in the large room at x6150-6152,y41-43,z1-3 (front = south, layer rows z3,z2,z1), piston state extended=false,facing=down, formed: True. Piston faces down only if I stand on the floor (y 41.0; steel scaffolding is climbable, do not press against it) with z<4.5. Storage double chest LC2 [6153,41,5]+[6153,41,6], stand [6152,41,5] (logs, saplings, treated wood); the old chest LC is gone, its contents are in the inventory.

- DEATH RECOVERY: g.respawn() lands in a glass lobby (dim 0, y6, adventure mode) -> g.chat('/teamislands myisland') = back in the shaft, survival. New PSD: g.quest_check(142) then g.quest_claim(142) (repeatable, every 3 minutes). All items are in a "Corpse" entity where I died: g.interact(entity) opens it, transfer everything. Died once at tick 1696901: pick_up() walked onto the running crusher; crusher_feed now uses safe_pick(). I carry 2 PSDs.

- Tick ~1699215: SQUEEZER WORKS (large room). Power goes in ONLY from the top of the light engineering block (6150,42,3): decay generator at (6150,43,3), uranium blocks at (6151,43,3) and (6150,43,4) = 8 RF/t; the redstone block is just the on/off control. h.squeezer(n) unloads HOP dust and loads n coke dust; 19200 RF = ~2400 ticks per HOP dust. A plank at (6153,43,3) is left over.

- Tick ~1707119: Q81 DONE (92 quests). h.oven_io(n) empties the coke oven and adds n charcoal. NOW: collect ~80 coke (2000 ticks each) -> crusher (one at a time) -> h.squeezer(8) -> smelt -> explode the HOP ingots on the floor with TNT = 20% diamond nugget each; 2 nuggets + PSD (I have a spare) + redstone torch + wall = 4 field projectors (Q105). In hand: 7 coke, 21 charcoal, 1 HOP ingots.

- Tick ~1713496: Q55, Q217, Q226, Q151, Q223 DONE (97 quests, 93 + 4). Q157 lacks only the ALUMINIUM pick (3 ingots = 12 aluminium pieces, sieve sand: iron mesh 7.5%, flint mesh 5%). Finished quest items (picks, meter, IE axe, augment) are in NR_CH[0]/[1]. /work/stock.json = chest survey at tick 1707531.
  h.netherrack(n) = 4 blaze powder + 1 redstone each. If the squeezer jump is refused ("cannot stand at 4100 42 3") the tree has grown leaves at y43/44 above it: cut them. Coke oven was loaded with 64 charcoal at tick ~1707100 (2000 ticks each).
  PLAN Q87: 27 blast bricks = 9x (4 nether brick + 4 brick + 1 blaze powder, makes 3) = 36 netherrack + 36 clay balls + 153 blaze powder = 39 blaze rods. The blast furnace then makes steel from iron + coke/charcoal. After that Q212 melter (3 nether brick), Q209 electrolyser, Q210 nitrogen collector.

- Tick ~1751226: Q87 parts in the inventory: brick 36, nether brick 27, netherrack 0, blaze powder 12 (need 36 / 36 / 0 / 9). h.nr_crush(item,n,steps), h.clear_leaves() (tree leaves block the squeezer jump, the way to the blast site and the pool). NR_CH[0] holds 17 dust + 4 sand for the next TNT (still need sulfur by sifting dust, niter from dust in sewage).

- Tick ~1789052: Q87 DONE (98 quests). 45 steel in the inventory. BLAST FURNACE goes on top of the coke oven in the large room (h.build_bf(), h.BF x6146-6148,y44-46,z1-3): iron ingot -> steel in 150 ticks, 1 coke = 8 ingots, 1 charcoal = 2. No more TNT needed for steel. h.steel_blast() = the old TNT way (36 grit from 9 iron blocks). h.nf_fuel() with logs puts the WHOLE stack in one furnace.

- Tick ~1794490: Q79 DONE (99 quests). BLAST FURNACE formed in the large room; window from the floor: stand h.BF_STAND, right_click(h.BF_LOW), slots 0 iron, 1 fuel, 2 steel, 3 slag. ~190 iron grit smelting in the NF furnaces. NOW: punching with the steel pick in the workshop for boron dust:5, lithium dust:6, lapis dye:4 (Q212 melter, Q209 electrolyser: 4 advanced plating + chassis each = 34 tough; Q138: 256 lapis + 256 redstone + 128 iron). Q210 needs beryllium (only from a rock crusher).

- Tick ~1821000: Q212 DONE (100 quests). Melter etc. stored in NR_CH[2] with 40 speed upgrades, lapis, NC parts. Q209 electrolyser: motor, 4 solenoids, 4 basic plating, graphite dust 1 (smelt it) are in NR_CH[2]; needs 17 tough (alloy furnace: ferroboron + lithium dust, 600 ticks per 2). Q138: 40/64 upgrades made, 24 more need 48 iron (lapis + redstone are there).
  COKE OVEN STOPS when its creosote tank (12000 mB) is full: h.creosote(n) fills n buckets, then 8 treated wood per bucket at the crafting table h.CTL=[6145,41,3] in the large room (treated planks are NOT accepted as furnace fuel; use logs). Drain 5 buckets per 10 coke.
  Saplings are furnace fuel (0.5 item each) but keep 20+ for tree_farm. h.fuel_n(pos,n,item,meta) = exact fuel in one furnace. h.bf_io(iron,coke,fuel,fmeta) = blast furnace. ws_punch takes the most worn tool first.

- Tick ~1839000: Q209, Q138, Q185 DONE (103 quests). COBBLESTONE GENERATOR in the large room: cell h.CG=[6147,42,9], stand [6147,41,8]; h.cobble(n,tool) (stone pick = cobble, iron hammer = gravel directly), ~45 ticks each. Walls/roof are redstone blocks (roof keeps the lava from lighting the trees), water source (6145,42,9), lava source (6148,42,9). Only ONE tree place is left: TREES=[[6151,42,7]].
  Black dye = pulverized charcoal thrown into the pool from [4099,42,6]. Yellow pigment = sulfur the same way.
  Q213 chemical reactor (also Q214, Q208 later): servo, motor, 4 basic plating are in NR_CH[2]; needs 17 tough. THEN: sand from the generator -> sift for cocoa (3%, Q99) and aluminium (7.5%, 12 pieces, Q157), dust -> sulfur (Q218).

- Tick ~1882300: Q213, Q214, Q99, Q161, Q157 DONE (108 quests). Iron mesh is in the workshop sieve (string mesh in W1: use it for sand -> cocoa and dust -> sulfur). tree_farm now fetches saplings itself but needs thermalfoundation:tool.axe_steel. Coke oven is empty (needs charcoal). NEXT: ~10 HOP ingots -> TNT -> diamond nuggets (Q54, then Q105 projectors, Q74, Q153, Q165).

- Tick ~1893400: CRUSHER POWER: its generator (3073,43,2) had a decayed uranium block on top; replaced (3073,44,2) with a fresh immersiveengineering:storage:5 at tick ~1892000 (lasts ~24000 ticks, ~4 RF/t = ~600 ticks per coke dust). Coke queues INSIDE the crusher while power is low, it is not lost. Mine/replace the block from [3073,43,4]. h.crusher_feed throws from [3073,43,3] at [3075.5,44.2,2.4]. Finished dust lies on the floor near [3075,41,4]: collect at least every ~5000 ticks (items despawn after 6000).
  Biomass (Q36) in the TE sawmill also comes from 4 saplings, 8 reeds or 8 beetroot.

- Tick ~1917900: 1 TNT + 5 HOP ingots (IE material:19) + 2 gunpowder. WAIT for ~10 ingots, then blast them on the floor of the blast site (20% diamond nugget each). String mesh is in the sieve now, iron mesh in W1. Niter: corner water stays after dust -> 2 niter, so 1 poop + 1 dust = 2 niter, repeatable at once. Gunpowder needs a 3x3 table (CTN). 36 dust gave 0 sulfur, 48 gave 2.
  Coke chain: logs -> NF charcoal -> h.oven_io(n) (2000 ticks each) -> h.crusher_feed (600 ticks each at 4 RF/t) -> h.squeezer(8k) (2400 each) -> NF.
  Normal room -> large room: g.move([4100,41,4]); h.enter_large(). CTL (treated wood from creosote) is reached from about [6147,41,5], not from LC2.

- Tick ~1933200: Q36, Q132 DONE (110 quests). Workshop plot (1025,41,3) grows hemp again (cut only the top, y43). 4 bioblend and 1 redstone block are in W1; the 2 elevators go to NR_CH[2]. TNT + 5 HOP ingots are in NR_CH[1].

- Tick ~1950400: first HOP blast: 8 ingots -> 1 diamond nugget (Q54, 111 quests if completed). h.hop_blast() does it all (needs TNT, ingots, 1 gravel, PSD, flint and steel). fire_on() is unreliable, look with h.blk(). Q105 needs 2 nuggets. Remaining iron hammer: 1 (62 worn).

- Tick ~1954600: Q54, Q218 DONE (112 quests). A second TNT is in NR_CH[1], 1 diamond nugget in NR_CH[3], 2 sulfur + yellow pigment in the inventory. 29 charcoal in the coke oven (drain creosote 5 buckets per 10 coke). NEXT: ~5-8 more HOP ingots -> h.hop_blast() -> Q105 (2 nuggets).

- Tick ~1961600: ALLOY KILN formed in the large room: x6145-6146, y41-42, z5-6, front (window) at h.KILN=[6146,41,6], opened from [6147,41,6]. 2 iron + 1 nickel (ingot or grit) = 3 invar; 3 copper + 1 tin = 4 bronze; gold + silver = 2 electrum. PLAN: Q120 (6 invar, frame, 2 copper gears, coil, piston), Q175 (4 invar, bronze gear, 4 electrum, silver gear, 2 hardened glass = obsidian dust + pyrotheum or TE smelter). Q225 needs real minecraft:dye:2 (cactus / dandelion), pigments are refused.

- Tick ~1963400: Q120 DONE (113 quests). h.kiln(a,b,coal,wait) runs the alloy kiln. In h.CN: thermalfoundation:upgrade:0 (half of Q175), silver gear, 4 electrum, TE machine:14, tough alloy, yellow pigment. Q175 still needs 2 hardened glass, Q82 one more: 1 lead grit + 2 obsidian dust + 1 pyrotheum each (pyrotheum x2 = 2 blaze powder + redstone + sulfur; obsidian crushed = 4 dust). OBSIDIAN: 1000 mB lava in a stone barrel with a water block above it. NOW burning 36 steel rods -> blaze rods -> lava (need ~36 obsidian: 26 for Q102, 4 Q179, 4 Q153, 2 for glass).

- Tick ~1972800: 36 blaze rods are in the manufactory (-> 144 blaze powder). CTL is now used from [6146,41,4] (the kiln blocks the view from [6147,41,5]). Burning rods: a miss just comes back, nothing is lost.

- Tick ~1983400: iron pick = ~62 uranium grit + ~100 redstone + silver/gold grit; uranium smelting in NF[0..2]. Fresh uranium at (4102,42,5) feeds the manufactory/alloy generator (4103,42,5). Blaze powder: 1 powder = 250 mB lava (h.squeeze). OBSIDIAN STATION PLAN in the large room: stone barrel at (6153,41,9) with a water source at (6153,42,9), closed in by blocks at (6152,42,9) and (6153,42,8); lava bucket into the barrel -> obsidian, click it out from about [6153,41,6].

- Tick ~1987450: OBSIDIAN STATION WORKS (large room): h.obsidian() pours all lava buckets into h.OBB from h.OBS_STAND [6152,41,7] and takes the obsidian (1 per bucket). Lava bucket = 4 h.squeeze() + scoop from h.SBA in the normal room. A lava bucket in a furnace (h.nf_fuel(p,'minecraft:lava_bucket',0,1)) = 100 smelts, take the empty bucket back from slot 1. 24 blaze rods were still in the manufactory.

- Tick 1989548: Q175 DONE (114 by my tally). Both upgrade kits stored in CN. 1 hardened glass left for Q82. Next: squeeze blaze powder -> lava -> obsidian; coke dust -> HOP -> nugget for Q105.

- Tick 2001840: 15 obsidian, hardened glass 1, obsidian dust 2, pyrotheum 1, uranium block 1, poop 1 are in LC2 (large room). Coke oven has 24 charcoal. Creosote bucket (item forge:bucketfilled) = 4 smelts in a furnace: h.creosote(n) in the large room, h.nf_fuel(p,'forge:bucketfilled',0,1). 12 empty buckets carried. 3 HOP ingots carried (want 5-8 for h.hop_blast(); TNT x1 in NR_CH[1]).
- Loop now: tree_farm -> charcoal in NF -> oven -> coke -> crusher -> 8 coke dust per HOP dust -> ingot -> hop_blast. Beside it: manufactory powder -> squeeze -> lava -> obsidian (need 26 Q102, 4 Q179, 4 Q153).

- Tick 2021312: Q82 DONE (magma crucible machine:6 carried, then stored in CN). 115 by my tally. 4 HOP ingots carried, 27 obsidian in LC2, 36 charcoal in the coke oven, NF[0] has 64 logs on lava heat. Creosote buckets heat NF[1]/NF[2].

- Tick 2022829: Q155 DONE (boron spaxelhoe, carried as weapon/tool). 116 by my tally. Next: Q40 = trapped chest (chest from LC2 + tripwire hook, carried) placed, right-click with blaze powder, kill the mimic -> shulker shell.

- Tick ~2023900: DIED to the second mimic (levitation + fall). Corpse with everything (79 iron, 10 buckets, spaxelhoe, 4 HOP ingots, PSD...) lies in the LARGE room near [6149,41,6]; another Animated Chest (shulker) may still be alive there. Recover: respawn, /teamislands myisland, new PSD by Q142, go in through the normal room, g.interact(corpse), transfer all.

- Tick 2024454: Q40 DONE (117 by my tally). Corpse is at [6145.3,48,7.5] in the large room (floating high); climb with treated wood from LC2, g.interact(corpse), transfer all.

- Tick ~2025000: corpse emptied, all items recovered, staircase removed. Shulker shell in LC2, 27 obsidian in LC2. Do not repeat h.mimic(). Carried: 4 HOP ingots, 8 coke, 3 coke dust, 6 blaze powder, 79 iron, 10 buckets, 3 creosote buckets, IE steel axe, spaxelhoe, 3 PSD.

- Tick 2088590: hop_blast with 6 ingots gave 3 nuggets (4 in total with the one in NR_CH[3]). Use: 2 for Q105 projectors, 2 for Q153 enchanting table. 33 obsidian + creosote buckets + IE steel axe in LC2. h.hop_cycle(wait,logs) runs the coke/crusher/squeezer loop from the large room.

- Tick 2088767: Q105 DONE (118 by my tally); 4 field projectors carried, 1 diamond nugget left. Q102 = 26 obsidian 3x3x3 around a redstone block, throw 1 redstone in. ALSO: iron block on top layer? + redstone wire (layout 1x2x1: layer A=iron block, layer B=redstone wire, see recipes kind miniaturization), catalyst redstone -> 16 WALLS. Giant = compactmachines3:giantcompact.

- Tick 2091400 FIELD PROJECTOR RULE: 4 projectors at the same height, each exactly 4 from the centre, each FACING THE CENTRE (3x3x3 field). A projector faces the way I look when placing it. Right-click tells what is missing. In the large room the only fitting centre is x6149,z5: W [6145,45,5], E [6153,45,5], N [6149,45,1], S [6149,45,9] on treated wood supports (y44). Never put a solid block on top of the chest LC2 (y42).

- Tick 2092454: distance-4 projectors make a 5x5x5 field (x6147-6151, z3-7, centred on the projector height). It collides with the crude blast furnace (on top of the coke oven), so: dismantle the blast furnace (keep the 27 blast bricks, rebuild elsewhere later) and raise the 4 projectors from y45 to y46 (field y44-48).

- Tick ~2095500: 4 projectors now at y46: W [6145,46,5], E [6153,46,5], N [6149,46,1], S [6149,46,9], all facing the centre [6149,46,5]; 5x5x5 field = x6147-6151, y44-48, z3-7 (keep it empty except for recipes). Deck climbs: W via [6145,43,7],[6145,44,6],[6145,46,4]; S via [6147,44,8],[6148,46,9]; E via [6150,42,7],[6151,43,7],[6152,44,7],[6153,45,7]; N via [6150,45,1]. 27 blast bricks (stone_decoration:1) carried: rebuild the blast furnace elsewhere when steel is needed. h.putat(cell) places treated wood.

- Tick 2099601: CORRECTION: the 4 projectors are at y45 again (W [6145,45,5], E [6153,45,5], N [6149,45,1], S [6149,45,9]). The 5x5x5 field starts ONE BLOCK BELOW the projectors (y44-48), x6147-6151, z3-7. Bottom layer of a 3x3x3 goes at y44 (first block on top of the uranium block [6150,43,4], placed from [6150,44,3]). Clicking a projector says "Recipe for: ..." when the build is right; then throw the catalyst into the field.

- Tick 2100079: Q102 DONE (119 by my tally), ender pearl carried (it is the catalyst for Q101 giant). Next: walls in the field (iron block at y44, redstone wire on it, catalyst redstone -> 16 walls).

- Tick 2100517: WALLS WORK: iron block at [6150,44,4], redstone wire on top, 1 redstone thrown in from [6150,45,1] -> 16 walls on the floor at [6149,41,5]. Q101 routes: giantcompact = 20 walls + 6 glitched3 + casing, or machine-giant = 98 walls + diamond block (5x5x5 hollow), catalyst ender pearl.

- PLAN Q101 (giant): giantcompact = 20 walls + 6 glitched3 + 1 casing, catalyst ender pearl. glitched3 = LARGE machine + 32000 mB sewage in the pressure poop injector (180 ticks, 256 RF/t). LARGE = 98 walls hollow 5x5x5 in the field + ender pearl as catalyst (98 walls = 55 iron + 13 redstone). In total ~610 walls (~345 iron), 7 pearls (182 obsidian), 192 poop. Diamond block route is circular (diamond needs Q116, which needs the giant).
- NOW: Q91 = tiny machine (4 walls + 4 planks + casing from NR_CH[2]) dropped in a sewage source -> glitched0, then Q143 (dim 10).

- Tick 2100935: Q91 DONE (120 by my tally), glitched0 carried (made in the workshop corner sewage). 12 walls, 1 ender pearl, 113 iron carried. Next: Q143 = enter dim 10 with glitched0 (put valuables away first).

- Tick 2102258: glitched0 is a BLOCK, placed in the shaft at [771,125,258] (above my head at the stand [771,123,258]; it hides normal and workshop machines). Trying corruptpsd (carried, was in W2) on it for Q143. Valuables (49 iron, ender pearl, 2 blaze powder) are in W2, 64 iron in W1. W2 is opened from the free cell [1026,41,2]. Movement call is g.move(pos).

- Tick 2102303: Q143 DONE (121 by my tally). HOW: right-click corruptpsd on the PLACED glitched0 block ([771,125,258] in the shaft) -> dim 10, arrival [324.5,148,410.5], ADVENTURE mode (cannot break/place). Home portal block contenttweaker:homeportal at [323,148,409]. Targets (within 1 block): Q144 324 149 407; Q145 393 157 395; Q146 302 170 428; Q147 386 152 400 (near a way to return). Marker blocks = chisel:futura:5. Claim rewards after each.

- Tick ~2102900: Q144 DONE (122 by my tally), 8 modularium claimed. Location quests need ~100 ticks standing on the spot. Route: [324,149,412] -> jump_to [322,150,412] -> move [322,151,410] -> [324,151,408] -> [324,149,407]. Next: Q147/Q145 to the east, then Q146 (island at y~173 to the west). Floating islands: use g.move, then g.jump_to; never fall.

- Dim 10 route EAST from marker [324,149,407] (all worked, no damage): jump [323,150,408], move [324,151,408],[326,151,409],[326,150,410], jump [328,148,414], move [329,148,415], jump [334,148,415], move [336,148,415],[336,147,414], jump [336,148,411], move [337,148,409],[337,146,407],[338,145,405], jump [342,143,403] (stairs under the blaze platform), move [344,143,402], jump [348,143,401], move [350,144,401],[351,145,401], jump [352,145,404], move [351,146,404],[351,147,403],[350,148,403]. Blaze at [343.5,148,403.5] shoots: keep moving.

- Dim 10 east, continued: [353,147,399], jump [354,148,401], move [355,148,402], jump [357,148,402], then the snowy hill (on snow the standing height is the y of the snow layer itself). Last position [364.48, 149.0, 403.51]

- Dim 10 hill: jump [359,148,402], jump [360,148,404], jump [364,149,403], jump [362,150,404], then g.move([368,154,400]) walks to the hilltop. 2 Trumpet Skeletons on the platform (y152) near the Q147 marker, about x387-392 z397-402.

- Q147 DONE (123 by my tally), tiny machine claimed. Marker [386,152,400]: from hilltop move [374,152,399],[382,152,400],[383,152,399],[386,152,400]. Second home portal at [386,154,402]. Next Q145 [393,157,395], then Q146.

- Q145 DONE (124 by my tally), took the satchel. Route (OUTSIDE of the east tower, window awnings): [387,152,402] -> move [384,152,404], jump [388,152,404], jump [391,153,402], [392,153,401], [393,154,400], [394,155,399], [392,156,400], [393,157,399], [393,157,395] = marker. Tower upper floor/roof is one platform at y161, x377-392 (ladder [379,156-158,397] has no lower rungs). Next Q146 [302,170,428] on the high west island (ground y170-173, x300-316 z399-428).

- PLAN Q146: leave by the home portal [386,154,402], re-enter with corruptpsd on glitched0 (shaft [771,125,258]), then swim UP the waterfall next to the arrival hut (water x321-322 z407-408) to the high west island (y170-173).

- The home portals of dim 10 lead to world spawn [0,6,0] (adventure mode); /teamislands myisland + advance 80 brings me back to the shaft [771,123,258].

- Q146 lift: waterfall x313-314 z413-414 runs from below y129 up to y169 under the high west island. Plan: sprint-jump from the hut roof west edge [322,151,409] into it (~8 blocks, void below), hold jump to swim up. FIRST store valuables in the workshop; carry only corruptpsd, 1 psd, bread. Home portal by the hut: [323,148,409].

- Tick ~2105600: before the Q146 jump I put my carried things (tools, IE hammer, 12 walls, 42 treated wood, tiny machine, satchel, modularium, buckets) into the SMALL room chests (C1 [3073,42,4], C2 [3077,43,3] or others there); check there. The placed glitched0 hides the normal and workshop machines: only home and small can be entered from the stand.

- Q146 lift WORKED: from the hut roof [323,151,409] g.jump_to([314,140,414]) lands in the waterfall; then g.walk(5,yaw,forward=0,jump=True) repeatedly rises to y168.5. Next: out of the water to [302,170,428].

- Q146: the waterfall alone does NOT work: at the top (y169.7) the nearest ledges are at y171 (e.g. [314,171,416],[315,171,417]) and cannot be climbed from water. NEW PLAN: throw the ender pearl (in W2, workshop) from the hut roof [323,151,409] steeply up onto the island top (y174, about x308-316 z416-425), then walk to [302,170,428]; blaze near [305,171,427]. To enter the workshop, first mine the glitched0 block in the shaft and put it back afterwards.

- Tick ~2106800: MINED the placed glitched0 with a stone pickaxe and it did not come into the inventory (looked for it on the shaft floor). If it is gone: make a new one = tiny machine (the Q147 reward, in the small room chests) dropped into a sewage source in the workshop corner (h.make_sewage()). Next time do NOT mine it; place it where it hides nothing.
- Ender pearl now carried. Throw from the hut roof [322.5,151,409.5]: yaw 39.8, pitch 76.5 up -> island top about [312,174,421].

- glitched0 does NOT drop when mined. Remaking it: tiny machine carried; needs 1000 mB water in h.WCR (seeds, 250 mB each), 1 empty bucket, 1 poop (h.wsfarm), then make_sewage() + toss('compactmachines3:machine',0,1) in the workshop.

- NEW glitched0 made and placed at [771, 123, 259] (on top of the home machine). NEVER mine it (no drop). Use corruptpsd on it for dim 10.

- Tick ~2125330: Q146 POSTPONED: the ender pearl needs game stage "freedom" (probably from the escape). After the escape: hut roof [322.5,151,409.65], yaw 40.2, pitch 76.75 up -> island top, then walk to [302,170,428] (blaze near). /teamislands myisland works from dim 10 too (back to the shaft, survival). Done so far in dim 10: Q143, Q144, Q145, Q147.

## NOTES tick ~2125525 (after Q147/Q145)
- PLAN NOW: Pressure Poop Injector (Q221) -> glitched1 = small machine + 4000 sewage (180 ticks,16RF/t) -> place in shaft where it hides no machine, click with corruptpsd -> dim 11 Stoneage (~18 quests: 186..204).
- CONFLICTS in large room: treated wood step at (6151,42,7) sits on TREES cell; step at (6152,41,7) sits on OBS_STAND. Remove before tree_farm / obsidian.
- Injector layers bottom->top (multiblocks.json modularmachinery:pressure_poop_injector, any horizontal rotation):
  [".ABC.","DEEEF",".EEE."] [".GGG.","HGGGI",".GGG."] [".JJJ.","HJKLM",".JJJ."] [".NNN.","HNON.",".NNN."] [".....","HHH..","....."]
  A outputbus B controller C energyinputhatch D fluidinputhatch E blockcasing:4(6) F inputbus G sheetmetal:9(9) H metal_device1:6(6, have in LC2) I hopper J TF glass any(7) K glitched0 L sheetmetal:8 M uppers:upper:4 N sheetmetal_slab:9(8) O metal_device0:4
- Q167 crucible = 7 item_material:1 porcelain + ender pearl + glitched0 [[c,p,c],[c,g,c],[c,c,c]] (needs another glitched0).
- blockcasing:4 x4 = 4 obsidian(corners) + 4 casing. metal_device0:4 = 3 slab:9 + 5 sheetmetal:9.

- LAVA: barrel SBA caps at 1000 mB: scoop a bucket after EVERY 4 squeezes (lost 12 powder once).
- Fire site for burn_rods = normal room [4102,41,3] + PSD on [4103,41,2] (x5120..), NOT go_room('blast').
- Blaze rods through the small-room crusher (crusher_feed) = 4 powder + 50% sulfur (IE material:25).
- Injector fluid hatch must be blockfluidinputhatch:4 (4500 mB): hatch:0 + 4 upgrades (each 1 hopper, 3 modularium, 2 buckets).
- pickaxe_tough = 1 uranium grit per hit, interval 11 ok. Poop came at ~1 per 2000 ticks with wsfarm.

- Q66 DONE tick 2153400 in the field: 3x3 treated-wood platform now at y43 (x6148-6150,z4-6) under the field; centre wall (6149,44,5), hopper (or redstone block) on top (6149,45,5), 8 redstone wires around at y44, catalyst redstone -> 2 tunneltool (or 2 redstonetunneltool).
- Tiny machine without pearl: 4 walls+4 planks+casing (treated wood is NOT a plank). Pearl is in W2.
- Obsidian: pour from [6151,41,8] (OBS_STAND is blocked by a step).

- Wooden crucible WCR also melts SAPLINGS (4 saplings = 1000 mB, ~0.4 mB/tick); no need for wheat seeds. Second glitched0 made (tick 2165000) for injector slot K.

- Tick 2182524: INJECTOR BUILT and recognised, in the large room on the platform (origin x6147,y44,z4; /work/injector.py cells(), put3(), SPOTS). Controller (6149,44,4), output bus (6148,44,4), energy hatch (6150,44,4), fluid hatch (6147,44,5), input bus (6151,44,5). It stands INSIDE the miniaturization field: take it down before using the field again (never mine the glitched0 at (6149,46,5): it does not drop).
- E side of the large room is reached over the step (6151,42,7) again (tree cell covered).
- Tunnel tools and spare sheets, casings are in LC2.

- Tick ~2185000: injector ran (small machine + 4000 sewage). Fluid hatch:4 holds 32000 mB. Decay generator (6151,44,4) with uranium at (6151,45,4),(6151,44,3) feeds the energy hatch.

- Tick ~2184800: Q221 DONE (126 by my tally). glitched1 goes to (771,125,258) in the shaft (hides normal + workshop). When dim 11 (Stoneage) is finished: /teamislands myisland, then mine glitched1 with the stone pickaxe to free the entrances. Valuables are in NR_CH[0]/[2], nothing important carried.

- Tick 2184778 IN DIM 11, arrival [-143.5,65,-39.5], SURVIVAL. Entry CLEARS the inventory (lost 2 PSD, corruptpsd, bread, tools): new PSD from Q142 claim; new corruptpsd = PSD dropped in sewage.

- DIM 11 RULES (learned tick 2186451): a visit lasts only ~1600 ticks, then the dimension collapses and I DIE (respawn in the lobby [0,6,0], then /teamislands myisland). The inventory carried at entry is taken and GIVEN BACK after the respawn (corruptpsd, PSDs too); quest progress stays. Q186, Q189 DONE there.
  Trees: walk from arrival [-143.5,65,-39.5] to near [-136,69,-72]; punching leaves by hand = sticks (13 hits = 10). Ores: copper [-137,62,-54]; logs [-135,67,-74]. Gravel [-132,61,-36], [-171,63,-35].
  Chain: stick, flint (stick on gravel), cutting tool = flint+stick, fiber (tool on grass), wirecoil:3 x2 = stick+3 fiber, axe = grid [[stick,flint],[stick,wirecoil:3]] (stage stoneage), planks, table, heavy pick = 3 flint / coil,stick,coil / stick, 3 cobble, stone pickaxe, ores by right click, ingots by throwing ore in lava.

- CORRECTION dim 11: there is NO 1600-tick limit (alive at age 1937). The first death was from LEFT-clicking/mining gravel with bare hand or stick: every hit costs 0.5-2 health. RIGHT-click gravel with a stick = flint (no damage, uses up sticks). RIGHT-click tall grass with the cutting tool = fiber. /work/stone.py has enter(), resume(), goto(), sticks(n), fiber(n), states(). Q188, Q187, Q196 DONE.

### Dim 11 update (tick ~2191600)
- Q193, Q195 done. AXE (galacticraftcore:steel_axe, right-click, 1 click then wait 20 ticks, 10 wear each): log -> chisel:planks-birch -> fence -> air + 1 minecraft:planks:0. ~3 clicks per log = 1 oak plank. Never left-click logs (1 health each, do not break). Planks blocks can be hand-mined -> chisel:planks-birch:9 (any plankWood makes a crafting table).
- Chickens about [-170,65,-39], [-174,66,-55], [-172,65,-112]. Valuables are in the normal room chests NR_CH (see stock).

- (tick ~2193035) Q194, Q200, Q192, Q191, Q190 done. Q197 gold / Q198 iron / Q199 redstone unlocked. Crafting table placed at [-135,68,-75]. Raw porkchop: hold + g.use(ticks=40).
- Ores dim 11: iron [-137,60,-64],[-137,60,-63],[-138,61,-62],[-140,60,-89]; gold [-128..-126,11,-76/-77],[-133,10,-73]; redstone [-137,12,-73],[-138,12,-72],[-130,11,-75]. Lava [-152,37,-91] area (y37-41).
- Retrieval tasks only re-check when the inventory changes: drop and pick up the item.

- (tick ~2193460) Got iron ore chunk (item_ore_iron:1) by 1 right-click with stone pickaxe. A normal FURNACE (8 cobble) smelts item_ore_iron:1 / item_ore_gold:1 -> ingots: lava not needed. Only right-click tools work; left-clicking stone costs 1 health even with the pickaxe. Heavy pick: ~4 clicks (10 wear each, 20 ticks apart) per stone block. Quest tasks look simultaneous: hand in while in dim 11. Pigs at [-95,65,-75],[-92,64,-79],[-88,66,-85]. Coal [-133,54,-65].

- (tick ~2193700) DIED in the cave at [-134.6,60,-65.5] while breaking stone (6 health, mobs within 14 blocks; cause see next note). Quests up to Q190 stay done. Next entry: eat to full health/food first outside, then stick -> flint -> cutting tool -> fiber -> coils -> axe -> planks -> table -> heavy pick -> cobble -> stone pickaxe + furnace; mine ores by right-click.

- Re-entered dim 11 (tick 2193946). After a death there a CORPSE entity holds the lost items: g.interact(entity), g.window(), g.transfer(slot) takes them back (needs clear view, about 1 block away). All tools recovered.
- Heavy pick on stone: 5-6 clicks per block -> 1-3 exnihilocreatio:item_pebble:0 (4 pebbles = 1 cobblestone). Cave at [-135,60,-65] is full of zombies: work near the surface, health > 12, stone.defend() helper added.

- (tick ~2198700) DIED again breaking stone at [-137,59,-130] (health 19 -> 0 in ~150 ticks, ranged or fast attacker; the loop only checked mobs within 5). Corpse near [-138,60,-131] holds tools + 15 pebbles. In loops: check health after EVERY click and flee when it drops. stone.py has feed(), rest(), defend(), rclick(), ents(), items().

- (tick ~2211800) DIED a third and fourth time near [-138,60,-128] in dim 11. Running through dim 11 with goto()/g.move at default max_drop lost 6-16 health per leg. Corpses (tools, 15 pebbles, 6 raw chicken) at [-136.5,59,-129]. Do NOT re-enter without a plan: go slowly with max_drop=2, heal near arrival first, avoid that cave.

- CORRECTION: the deaths near [-137,59,-130] were DROWNING (death message 'Player drowned'), not mobs. The area z -100..-130 around x -144..-136 is a lake; g.move swims under water without watching air. ALWAYS check g.status()['air'] (300 = full) and surface below 150. Corpse with tools lies under water at [-136.5,59,-129]: dive with full health and air.
- Dim 11 HAS A TIME LIMIT: '5 minutes remaining' came 7998 ticks after entry, '2 minutes' at 11598, so it ends about 14000 ticks after entry. Read g.messages() regularly; the death message tells the cause.

- Tools recovered from the lake corpse (tick ~2213570). Now 19 pebbles (need 32 = 8 cobble = furnace), heavy pick at 710 wear (nearly gone), item_ore_iron:1 carried. Lake pit at [-137,60,-130]: leave it with g.walk(yaw=90,forward=1,jump=True), g.move cannot climb out. A corpse keeps the items between visits.

- Lake pit exit: swim WEST along z=-127 (g.walk yaw 0 then 90, jump=True), then g.move([-143,62,-129]). Dirt cannot be broken in dim 11 (hand or picks). Second heavy pick needed: 3 flint, 2 coils, 2 sticks at the table [-135,68,-75].

- TIME LIMIT CONFIRMED: at 14000 ticks after entry 'dimension collapsing', wither damage kills in ~400 ticks (no other harm: items stay in a corpse, entry inventory comes back). Plan each visit for < 13500 ticks and end it on DRY land.
- (tick ~2227800) corpse on dry land at [-142.4,62,-128.5]: axe 516, heavy pick 710, stone pickaxe, iron ore chunk, 19 pebbles, 4 planks, coil, 3 sticks, 6 raw chicken. Next visit: gather 3 flint + 8 sticks + 3 fiber near arrival, loot the corpse, table [-135,68,-75] -> second heavy pick -> 13 more pebbles from DRY stone -> 8 cobble -> furnace -> coal -> iron ingot (Q198).

- (tick ~2234470) 32 pebbles collected, second heavy pick at 350 wear, all tools carried. Next: 8 cobble -> table + furnace on the west bank [-143,62,-129] -> iron ingot (Q198). Dry stone for pebbles: x -144..-136, y 63, z -124..-122.

- (tick ~2235861) Q198 IRON DONE (furnace works). Table [-142,63,-128], furnace [-145,62,-129] on the west lake bank. Q201 unlocked (be in dim 144, choose tiny machine). Left: Q197 gold, Q199 redstone, both about y 10-12: gold [-133,10,-73],[-134,10,-72],[-128..-126,11,-76]; redstone [-137,12,-73],[-138,12,-72],[-130,11,-75]. stone.py has put(item) and smelt(F,item,n).

- Leaving the west lake bank: stand on sand [-147,62,-128], g.jump_to([-149,63,-128]), then safe_go works. Deep cave spot [-145,32,-106] is walkable from there (~1300 ticks). Near it: redstone [-155,15,-107],[-155,14,-107]; gold [-157,12,-103],[-157,11,-103],[-145,9,-93].

- (tick ~2239326) Shaft dug from [-158,31,-107] straight down to y 17 (both heavy picks used up). Redstone [-155,15,-107],[-156,14,-107],[-155,14,-107] and gold [-157,12,-103] are a few blocks away behind stone; lava at [-154,10,-103]. Heavy pick = about 18-20 stone blocks. If this visit fails: come back with a new heavy pick + stone pickaxe, the shaft stays.

- (tick ~2242290) third visit ended by the time limit at the BOTTOM OF THE SHAFT [-157.5,17,-106.4]: corpse there holds stone pickaxe, axe, coil, 3 sticks, 13 pebbles. Shaft top [-158,31,-107], a 14 block fall = ~11 damage: go down only with health >= 20 (g.move max_drop=14). Q204 checkbox ticked, reward NOT claimed (it sends me home). Next visit: heavy pick only (3 flint, 2 coils, 2 sticks at table [-135,68,-75]), then shaft, loot, dig to redstone and gold, 8 cobble + table for a furnace (gold).

- Fourth visit (entered tick 2242300): two new heavy picks made by age 2613 (get_sticks(18), get_flint, fiber(6), 4 coils). Pigs eaten near [-64,64,-102]. Heading to the shaft top [-158,31,-107].

- (tick ~2250479) Way down without fall damage: from [-158,31,-105] stairs to [-159,29,-107], then a second shaft in column x=-159,z=-107 dug straight down (one block at a time). Never drop the 14 blocks with health < 20.

- (tick ~2252070) Q199 REDSTONE DONE. HAND-IN QUESTS: call g.quest_check(id) while carrying the item, it hands it in at once (no waiting). Left in dim 11: Q197 gold: ore [-157,12,-103],[-157,11,-103],[-157,12,-102] beside a small cave (x -157..-154, z -106..-102, y 11-15) with LAVA on its floor at y 10.

- SDK: g.drop(slot=None,count=None): the FIRST argument is the slot. Use g.drop(count=1) to drop one of the held item.

- (tick ~2252950) Q197 GOLD DONE (threw item_ore_gold:1 in lava, ingot floats out). DIM 11 IS FINISHED. By tally 142 quests done (133 + 194,200,192,191,190,198,204,199,197). Next: Q201/202/203 = be in dim 144, claim tiny/small/tiny machine; then mine glitched1 at (771,125,258) with the stone pickaxe to reach normal room + workshop again.

- (tick ~2253400) Q201, Q202, Q203 DONE and claimed -> 145 completed. glitched1 in the shaft was mined; normal room + workshop reachable again. Carrying 2 spare tiny machines + 1 small machine (rewards). NEXT: Q101 giant (large machines, pearls, sewage), then 111 -> 116 -> 113 -> 115 -> 104 -> 5 -> 93 -> 92.

- (tick ~2255000) WATER SOLVED: IE squeezer (large room, IESQ, stand [6151,41,5]) makes 5000 mB water + green pigment per SAPLING (80 ticks, 1000 IF). Output slot 8 must be empty or of the same item. h.sq_water(n,saplings) fills n buckets from its window.
- POOP PLAN: 8 reeds (or 4 saplings, 8 beetroot) -> TE sawmill h.SAW -> 1 biomass (thermalfoundation:material:816). 3 biomass + 1 sawdust (material:800) -> 4x material:818. One 818 thrown into a SEWAGE source -> 3 poop (uses the source), so each costs 1 poop + 1 water bucket = net +2 poop.
- MAXIMUM (Q111) CHEAP ROUTE: 98 walls hollow 5x5x5 + ONE glitched4 in the centre (pearl, 600 ticks): only 1 giant + 64000 sewage. Giant: 6 larges (588 walls) + 192000 sewage + 20 walls + casing. No diamond route (diamonds need Q116).

- (tick ~2263600) Workshop sawmill power rebuilt: uranium block (1027,42,1) + decay generator (1027,43,1) = ~2 RF/t (1000 ticks per biomass); 60 reeds loaded. 7 biomass carried. 550 iron grit punched: 3x64 smelting in NF[0..2] (charcoal), 358 carried. Constantan pick: exactly 275 iron grit per pick.
- IDEA: move the injector out of the field for good, into the spare SMALL machine (5x5x5 inside).

- (tick ~2268400) INJECTOR DISMANTLED, all parts carried except the 7 thermalfoundation:glass (glass drops NOTHING when mined) and the glitched0 (none). To rebuild: 7 TF glass (any meta) + new glitched0 (spare tiny machine from W1 + 1 sewage source). Planned place: inside the spare SMALL machine (carried), rows against one wall, so the field stays free.
- Way up to the platform now: g.move([6151,43,7]) then g.jump_to([6150,44,6]). Dropped items: g.look(12,kind='items')['items'] (pick_up does not climb).

- PEARL PLAN (7 pearls = 182 obsidian): stone crucible (Q167: 7 porcelain + 1 pearl + glitched0, smelt it) melts 4 cobble -> 1000 lava. Heat under it: fire 4, lava 3, depleted uranium 2, DEPLETED THORIUM 61. A depleted uranium block touching a decay generator becomes depleted thorium after ~47500 ticks. Only the FIRST pearl needs blaze lava (26 obsidian + 4 for the 7 glass). Thorium blocks (9 thorium ingots) also feed generators, ~75000 ticks.

- CORRECTION: glitched0 mined with nuclearcraft:pickaxe_tough DID come back into the inventory (tick 2268400). The rule 'glitched blocks never drop' is wrong at least for the tough pick.
- Blast furnace: build from the platform (stand [6148,44,4]), not by h.build_bf()'s old route. It blocks the field: take the 27 bricks down when the steel is done.

- Tick ~2269500: BLAST FURNACE formed again on the coke oven (x6146-6148,y44-46,z1-3). Hammer: stand [6148,45,4] (log step at (6148,44,4)), g.right_click(h.BF) WITHOUT face/hit; with face='south' it returned used False. g.look leaves out fully enclosed blocks. Use h.bf_io(iron,coke) from h.BF_STAND. Take it down (27 bricks) before using the field.

- Tick ~2275911: burning 29 steel rods to blaze rods (blaze rods in the inventory: 8) for 26 obsidian (first ender pearl) + 4 obsidian (7 TF glass). 18 steel carried, 2 coke left in the blast furnace. Injector parts (controller, buses, upper, metal_device0:4, sheetmetal:8) are in NR_CH[3]; fluid/energy hatch, hopper, glitched0 carried; the rest in LC2. NEXT: small room crusher_feed('minecraft:blaze_rod',0,n), squeeze x4 per lava bucket, obsidian().

- Tick ~2296992: small-room crusher generator got a fresh uranium block at tick ~2284000 (swap again at ~2308000; symptom: 0 RF, crusher_feed returns nothing, rods wait inside). ~700 ticks per blaze rod. Blaze powder carried 108 (+21 in NR_CH[3]), sulfur (IE material:25) 15, blaze rods 2.
- 6 coke once vanished into the player's own 2x2 grid: when a click on a machine is refused, g.window() is the own inventory; check before g.transfer.

- Tick ~2314204: h.make_obsidian(want,keep_powder) turns blaze powder into obsidian (4 powder each, ~550 ticks); h.OBS_STAND is now [6151,41,8]; h.eat() also eats apples. Carried: 30 obsidian (26 = first ender pearl, 4 = 7 TF glass), 11 blaze powder, 14 sulfur, 2 blaze rods, 18 steel.

- Tick ~2315749: blast furnace taken down (bricks carried: 27), generator + 2 uranium blocks out of the field, 30 obsidian carried. Way up to the platform: floor [6149,41,7] -> [6150,42,7] -> [6151,43,7] -> jump_to [6150,44,6]. The pocket [6149,41,3] is open to the south now. NEXT: first ender pearl (26 obsidian around a redstone block, catalyst redstone).

- Tick ~2317449: STONE CRUCIBLE crafted (first pearl + glitched0 used) for Q167. Clay: 1000 mB water + 1 block_dust in h.SBA. The injector still needs a glitched0: throw a tiny machine (2 in W1) into a sewage source. NEXT: place the crucible over heat (depleted uranium 2, lava 3, fire 4), 4 cobble -> 1000 lava -> obsidian -> pearls.

- Tick ~2325995: crucible stands at [6152,42,5] on depleted uranium [6152,41,5] (heat 2: 5000 ticks per bucket; click with cobble from [6151,41,5]); depleted uranium at (6149,43,3) and (6150,43,4) next to the generator should become depleted thorium (heat 61). h.climb(), h.make_walls(n) (1 iron block + 2 redstone -> 16 walls). Walls carried: 336 (need 726 in all). Hatches, hopper, steel, flint&steel are in LC2.

- Tick ~2327546: coke oven stops when its creosote tank is full (12000 mB): drain it with h.creosote(n). Treated wood is NOT furnace fuel; charcoal/coke is. 192 iron grit smelting in the three NF furnaces. Obsidian loop in the large room: crucible [6152,42,5] (scoop from [6151,41,5] with a bucket) -> walk [6149,41,7],[6150,41,8],[6151,41,8] -> h.obsidian().

- Tick ~2327950: new chest h.LC3=[6147, 41, 4] (stand [6147,41,5]): compact machine walls (208 there, 128 more in LC2, 28 in NR_CH[0]), sulfur, creosote buckets. LC2 is FULL. Furnaces NF: 64 iron grit + 8 charcoal each.

- Tick ~2330873: glitched0 for the injector carried; 7 TF glass in h.LC3. WCR takes no water from buckets: h.bucket_sewage() / h.poop_rounds(n) pour buckets straight into the corner. Water comes from h.sq_water(n,saplings). Poop now 16 (need ~256 poop-equivalents), bioblend 5.

- Tick ~2334434: sawmill (window slots: 36 input, 37 biomass, 38 second output) loaded with 64 saplings = 16 biomass (~1000 ticks each). 38 poop carried. Injector controller, buses, upper, metal_device0:4, sheetmetal:8 are in NR_CH[3]; pipes, slabs, sheets, casings, hatches, hopper in LC2; glass + small machine in LC3; glitched0 carried.

- Tick ~2336433: small machine at [6152,41,4] in the large room (enter from [6151,41,5] with the PSD); its room is x7169-7173,y41-45,z1-5 (dim 144), entry point [7171,41,1]. INJECTOR is being built there: injector.X0,Y0,Z0=7169,41,3 (rows z3-5, front z3, work from z1-2). Set an entry point: stand there, hold the PSD, g.sneak(True); g.use(); g.sneak(False) -> 'Entry point set!'.

- Tick ~2337640: INJECTOR FORMED (controller [7171,41,3], energy hatch [7172,41,3], output bus [7170,41,3], fluid hatch [7169,41,4], input bus [7173,41,4]). Generator (7172,41,2) with uranium blocks at (7173,41,2) and (7172,42,2). NEXT: glitched3 = large machine (98 walls + pearl) + 32000 sewage, six of them; then the giant machine (Q101). Stone pickaxe is used up (make a new one for cobble).

## Tick ~2393500 update
- Injector room: depleted uranium also at (7172,41,1) beside generator (7172,41,2): check for depleted thorium there too.
- 588 walls exist in total (LC3 432, LC2 128, NR0 28); need 726.
- h.crucible_cycle(): lava>=1000 -> obsidian, refills cobble. Aim: depleted thorium (heat 61) under crucible at (6152,41,5) (remove crucible first).
- Routine: furnaces NF -> iron -> walls; sawmill SAW saplings -> biomass; 3 biomass+1 sawdust -> 4 bioblend; sq_water + poop_rounds.

## Tick ~2398500
- WALLS DONE: 732 exist (LC3 432, LC2 128, NR0 28, + 144 just made, stored in LC2/LC3). No more needed (726).
- 64 poop in LC3; 11 bioblend + 11 water buckets carried. Crafting table CTL is reached from [6146,41,4].
- Now looping crucible_cycle for obsidian (208 needed) and waiting for depleted thorium.

## Tick ~2501700 PROBLEM: 5x5x5 build is NOT recognised
- Built the full hollow 5x5x5 of 98 walls (checked cell by cell) with pearl thrown on top and also inside: nothing; projector says "Invalid block in field area @ 6147,44,3".
- Likely: projectors 4 from the centre = only a 3x3x3 field (x6148-6150, y44-46, z4-6) and x6147/6151, z3/7 must stay EMPTY. The "5x5x5 field" in older notes was a guess. TO CONFIRM with iron+redstone in the centre and one wall at the rim.
- One pearl + 1 wall lie INSIDE the box: get them back when dismantling.
- machine:3 also has a crafting table recipe: 4 walls + 4 contenttweaker:normalsmashedmachine + casing.

## Tick ~2507500 CONFIRMED: FIELD IN THE LARGE ROOM IS ONLY 3x3x3
- Test: iron+redstone in the centre -> "Recipe for: Compact Machine Wall"; the same build at the rim (6147,44,3) -> "Invalid block in field area". So 4 projectors 4 from the centre = 3x3x3 field (x6148-6150,y44-46,z4-6); the rim must stay empty.
- 5x5x5 needs projectors further out (my guess: 6 from the centre = 13 wide; not tested). Look for a place with room: dims behind the glitched machines, or giant/maximum rooms.
- Box dismantled: 104 walls + 1 pearl carried (732 walls in all still exist). Stone pickaxes are used up. h.pw(cell,item) places by any neighbour face.
- Fallback without 5x5x5: large = crafting table (4 walls + 4 normalsmashed + casing); normalsmashed = normal machine melted (320000 RF) and formed (10000 ticks); normal = 26 walls + gold block + pearl in the 3x3x3 field.

- PROJECTOR SPACING TEST (N-S pair): spacing 2,3,4,5,6,7 give no field, 8 gives 3x3x3. 5x5x5 needs more than 8 = a bigger room than the large one (untested whether 11 wide giant is enough). Projector metas: 2 N, 3 S, 4 W, 5 E = facing the centre; it faces my look direction when placed.
- PLAN NOW: giant = 6 glitched3 = 6 larges, each large = 4 walls + 4 normalsmashed + casing; 24 normal machines (26 walls + gold block + pearl each in the 3x3x3 field) -> melter 320000 RF each -> ingot former 10000 ticks. 1 pearl + 104 walls carried.

## Tick ~2511500 PLAN (crafted route to the giant)
- Need 24 normal machines (compactmachines3:machine:2): 26 walls + gold block + pearl each, 3x3x3 field. Walls: 624 + 24 (6 larges) + 20 (giant) = 668 of 732. Gold: 565 gold grit (IE metal:19) in stock, 216 needed. Casings: 7 (2 blockcasing:4 are another type; 8 modularium in stock).
- BOTTLENECK obsidian: ~624 more. Get depleted thorium (heat 61) under the crucible.
- /work/stock_all.json = content of all chests at this tick (LC3, LC2, NR0-3, CN, CN2, W1, W2).

## Tick ~2512000 THORIUM FOUND
- Depleted thorium (grown in the NORMAL room at (4102,42,5) beside generator (4103,42,5)) now sits under the crucible (6152,41,5): 61x, 1 cobble melts in <200 ticks. New depleted uranium put at (4102,42,5) to grow the next one; more DU at (4103,42,6), (4101,42,7), (4102,43,7).
- Melter (4102,41,7) and ingot former (4101,41,7) stand in the normal room.
- Limit is now COBBLE: 4 per obsidian (~2500 for 24 pearls) and stone pickaxes.
- 64 gold grit + 4 coke smelting in NF[0]; 65 gold grit carried.

## Tick ~2518100 AUTOMATIC LAVA
- nuclearcraft:cobblestone_generator (4 basic plating + 2 tin ingots + lava + water bucket, table) stands at (6152,42,4) next to the crucible and feeds it by itself: ~600 mB lava per 100 ticks at 61x. No cobble mining needed.
- Graphite dust: charcoal -> manufactory (h.manufactory) -> TF material:769 -> manufactory -> nuclearcraft:dust:8. Tin dust smelts to thermalfoundation:material:129.
- h.obs_run(want): carries several lava buckets per trip to OBB until `want` obsidian are carried.
- LC3 also holds 1 ender pearl, 11 bioblend, 1 depleted uranium.

## tick 2632076
Pearl mass production works: h.obs_run(312) then 12x h.make_pearl(). Pearls carried now: 24. Need 25 total for 24 normal machines + giant (+1 in LC3).

## tick ~2645300: MELTER POWER = THERMOELECTRIC GENERATOR
- Normal room: TEG (IE metal_device1:3) on top of the melter at (4102,42,7), uranium block W (4101,42,7), water source E (4103,42,7) on cobble (4103,41,7), closed by cobble (4103,42,6). Steady 20 RF/t, uranium does NOT decay beside a TEG (only beside decay generators). TEG = 3 steel, 5 constantan plates, copper coil block (8 copper). Reach the corner by moving to [4102,42,6] (on the chest).
- 7 normal machines made with h.make_normal() (26 walls + gold block + pearl, ~600 ticks each); all 7 went into the melter (3 melted, 4 left in slot 0). 17 more needed: 153 gold ingots (gold grit is in NF0/NF1 with lava-bucket fuel), 17 pearls carried + 1.
- Lava bucket in a furnace = 100 smelts, take it at the crucible [6151,41,5].
- Decay generator removed from the melter was not picked up; 6 uranium blocks carried.
- The melter does not push fluid: h.melt_service() carries it by bucket to the ingot former and takes finished normalsmashedmachines (call it every ~10000-16000 ticks, needs 1 empty bucket).

## tick 2663221: normal machines this batch 7 (24 made in total if 7); all go into the melter slot 0. ~80 walls left in LC2 + 28 in NR0, 1 pearl left in LC3 is for the giant.

## tick 2672279: poop 134 carried (need 256 for 6x32000 + 64000 sewage)
- ENDLESS WATER: h.spring(n) in the normal room (middle source (4098,41,7)); no saplings needed for water any more, use them for biomass.
- Casings: need 8 more modularium = 32 uranium grit + 32 iron grit + 8 redstone (1 blend each); uranium ingots are in the manufactory. 8 modularium carried.

## tick 2729598: 222 poop carried (192 needed for the giant, 64 more for glitched4 later). 8 casings:0 in CN, finished normalsmashedmachines in CN2 (24 needed).
- h.poop_cycle() = full tour workshop <-> normal room; wheat is used up, needs new feed (saplings 4:1, reeds 8:1, beetroot) and sawdust.
- Waiting for the melter (~16000 ticks per machine at 20 RF/t); call h.melt_service() every ~12000 ticks.

## tick 2988547: 6 LARGE machines crafted and carried (6 needed). NEXT: 32 sewage buckets + 1 large each in the injector -> 6 glitched3 -> giant (20 walls, casing, pearl in LC3).

## RULE: g.mine uses the held item. Without a pickaxe in hand the block is DESTROYED, no drop (lost: energy hatch, 2 decay generators, 3 uranium blocks, DU). Use h.hmine(p).
- Injector needs 256 RF/t for 180 ticks (46080 RF); a tiny energy hatch cannot do it ("Not enough energy!", 0 %). New layout in the injector room: LV capacitor (7172,41,2) (hammer: south side = output) -> SMALL energy hatch:1 (7172,41,3); decay generator on the capacitor (7172,42,2) with uranium blocks around it. The capacitor is carried.
- Leaving/entering the injector room costs ~1 health per passage: keep food >= 18.
- Fluid hatch is full (32000 sewage); 1 large machine is in the input bus, 5 are carried. 11 sewage buckets are in NR_CH[1], 11 carried; poop in CN2.
- SEWAGE: h.pool_sewage(n) in the normal room, ~35 ticks per bucket.

## tick 3045422: INJECTOR WORKS AGAIN, first glitched3 made
- h.inj_enter() (from the large room), h.inj_fill() (sewage buckets into the hatch), h.inj_run() (waits for 47000 RF in the capacitor, inserts ONE large, takes the glitched3). Uranium at (7171,42,2) and (7172,43,2) = 8 RF/t.
- JAM: a run started without enough charge keeps the controller on 'Not enough energy!' for ever and eats all power. Fix: h.hmine([7173,41,4]) (input bus), wait for the charge, put the bus back.

## Tick ~3074300: GIANT MACHINE MADE (Q101 done)
- 6 glitched3 done, giant built with h.make_pattern(h.compact_cells(shell,face,core),cat,wait,result,rmeta) (general 27-cell 3x3x3 field build, tested OK). Giant machine (compactmachines3:machine:4) carried.
- pool_sewage bug fixed: single empty buckets fill in place, no free slot needed. Loop order: pool_sewage -> leave -> enter_large -> inj_enter -> inj_fill -> inj_run -> leave.
- inj_fill returns TEXT like '32000 mB fluid.sewagefluid of 32000 mB'. Parse with regex.
- Next: maximum machine (Q111): needs glitched4 = giant + 64000 mB sewage + 512 RF/t x180.

## Tick ~3075030: 5x5x5 FIELD TEST IN THE GIANT ROOM = NO FIELD
- Giant machine placed in the large room at [6151,41,4] (enter with PSD from [6151,41,5]); inside x8193-8203, z1-11, y41-51, centre (8198,6), empty.
- N-S projector pair on the floor at (8198,41,1) and (8198,41,11), facing correctly (meta 3 and 2): "Missing opposite field projector!". So spacing 10 gives NO field. My guess: 12 is needed = 13 wide (not tested).
- Projector next to a wall: stand in the neighbour cell pressed against the wall with g.walk, x offset < .36, click the floor block hit [.95,1,.95] (north wall) / [.95,1,.05] (south wall).
- The 2 projectors must go BACK to the large room: N [6149,45,1] (facing south, meta 3), S [6149,45,9] (facing north, meta 2).

- Spacing 9 in the giant room: also NO field. Both projectors taken out again. Giant room is ruled out for 5x5x5.
- Maximum by 3x3x3 needs 6 glitched4 = 5 more giants = 30 larges = ~120 normal machines (very expensive). Looking first for a 13-wide place: test glitched2 (normal machine + 16000 sewage) with the corruptpsd; no quest mentions where it leads. Put valuables away first.

- All 4 projectors are back in the large room (N meta 3, S meta 2, W 5, E 4). EASY PLACING: with sneak=True the projector faces ME, so stand on the centre side and place it sneaking.

- Tick ~3086200: 2 pearls made (1 used), spare ender pearl for the maximum machine is in LC3. Normal machine -> glitched2 (16000 sewage) for the dimension test. 34 walls left in LC2.

- Giant machine must NOT stand at [6151,41,4]: it hides the injector machine [6152,41,4]. Taken out again with hmine (item keeps its room); keep it in the inventory or a chest.

## Tick ~3089450: glitched2 LEADS NOWHERE
- glitched2 placed in the large room at [6151,41,4]: corruptpsd does nothing (also sneaking). Control: a glitched0 placed in the normal room at [4101,41,4] sent me to dim 10 with the same click, so clicking works inside dim 144. glitched2 there hides the injector machine: hmine it (it does not drop).
- glitched0 easy way: 1 poop + tiny machine thrown into the normal room pool (stand [4097,42,6], middle cell).
- Stored in LC2: giant machine, tough pick, IE hammer, uranium ingot, poop, buckets. Spare pearl in LC3.
- 5x5x5 field: no 13-wide place known. Remaining route for Q111 = 6 glitched4 in the 3x3x3 field.

## DECISION (tick ~3089550): Q111 by 6 glitched4 in the 3x3x3 field
- Have 1 giant (LC2). Need 5 more giants = 30 glitched3 = 30 larges = 120 normal machines. Totals: ~3360 walls (210 iron blocks + 210 redstone), 1080 gold ingots, 126 pearls (3276 obsidian), 36 casings, 38.4M RF melting (more TEGs/melters wanted), 1344 buckets sewage. First 24 normals took ~520k ticks, so ~2.6M ticks: affordable (budget 97M left).

- GOLD: thermalfoundation:tool.pickaxe_platinum gives 1 gold INGOT per wall hit (99.7%, scavenge rule Pick_platinum). Iron pick only 13.9% gold grit. Find a platinum source.

- PLATINUM PLAN: sieve gravel with the IRON mesh (item_mesh:3 is in W1; sieve at workshop (1025,42,2)): 4% platinum piece (exnihilocreatio:item_ore_platinum:0), also 7.5% gold, 15% iron, 7.5% nickel pieces. 4 pieces -> item_ore_platinum:1 -> IE crusher 2 dust (thermalfoundation:material:70) -> furnace ingot (material:134). 3 ingots + 2 sticks = platinum pick (1400 uses) = ~1 gold ingot per hit. Need ~8 pieces = ~200 gravel (gravel = cobble broken with the iron hammer).
- LATER: diamond pick on walls gives 0.069% bedrock chunk (Q104, ~1450 hits, one pick = 1561), 8.7% platinum, 1% diamond nugget. Diamond itself needs the High Impact Compactor (9 nuggets, Q116).

- (tick ~3119039) Iron mesh is IN the workshop sieve, string mesh in W1. h.cobble(n,'exnihilocreatio:hammer_iron') -> gravel, h.sift('minecraft:gravel',0) in the workshop. Rate: 130 gravel = 4 platinum pieces, ~14000 ticks with gathering. Platinum pieces carried: 11.

- (tick ~3131276) PLATINUM PICK MADE (carried). h.ws_punch('thermalfoundation:tool.pickaxe_platinum',100,11) in the workshop = gold ingots. 1 platinum ingot + 3 platinum pieces spare. Gold ingots carried: 443 (need 1080 for 120 normal machines).

## Tick ~3177664: PARALLEL PRODUCTION IN THE SMALL ROOM
- h.clickers(tool,ticks,4000) from the small room: both auto clickers punch (1 hit/100 ticks each, no food cost) while it tends wheat (~25 wheat/6000 ticks) and bonsai. Platinum pick in one clicker (gold ingots), constantan picks (3 IE metal:6 + 2 sticks, 275 iron grit each; 51 ingots were in CN) in the other. A finished pick is replaced by the next one of the tool given.
- Gold blocks: 64 in CN, 18 in NR_CH[0], loose gold ingots in NR_CH[0]. Bread = 3 wheat at CTN.

- GOLD DONE (tick ~3177800): 119 gold blocks (64 CN, 55 NR_CH[0]) + 96 ingots. Now iron: h.iron_cycle('thermalfoundation:tool.pickaxe_constantan',12000) = clickers + farm, then furnaces (lava bucket fuel, 100 smelts each), bread, iron ingots to NR_CH[0]. Need ~1890 iron for walls (3360 walls), plus iron grit for 72 modularium.

- IRON DONE (tick ~3281400): 108 iron blocks in NR_CH[0], ~910 iron grit spread over CN2/NR_CH[0]/NR_CH[2]/CN + carried, 192 in furnaces. Smelt with h.refuel_furnaces() (3 lava buckets) + h.furnace_swap(). Next: pearls (126 = 3276 obsidian, 126 redstone blocks + 126 redstone), then walls (h.make_walls), normals, etc. Redstone needed ~1700 (electrum pick = 1 redstone per wall hit).

- TICK COUNTER RESET: the server restarted at about old tick 3429500; status()['tick'] began again at 0 (nothing was lost). Real ticks used = 3429500 + tick.
- 32 ender pearls in LC3 (1 of them spare). Pearls: h.pearl_run(want) in the large room, ~4500 ticks per pearl, limited by crucible lava; each needs 1 redstone block + 1 redstone. 142 iron blocks in NR_CH[0]. Making ~15 electrum picks (100 redstone each) for the ~1400 redstone still needed.

- (new tick ~27400) 1301 redstone punched. 95 redstone blocks carried for the last 95 pearls (h.pearl_run in the large room; 32 pearls already in LC3), ~640 redstone in NR_CH[2] for walls + casings, 150 iron blocks in NR_CH[0], ~120 bread carried.

- (new tick ~454000) PEARLS DONE: 127 (LC3, any rest carried). Now walls: h.make_walls(n) in the large room, 1 iron block + 2 redstone -> 16 walls; 210 iron blocks needed in total.

- (new tick ~506500) NORMAL MACHINES: h.normal_run(want) in the large room makes walls + normals (keep >=4 free slots, else products lie on the floor). First 30 go into the melter (4102,41,7); 120 needed in total + ~1360 walls for larges/giants etc. ~350 walls in LC2, spare wheat/poop there too. The tough pickaxe is needed for h.hmine: keep it carried. The glitched0 at [4101,41,4] was mined away (it blocked the way to the melter).

- (new tick ~590000) BIG WIN: the ingot former (4101,41,7) holds 64 nuclearcraft:upgrade:0 (speed) in slot 1 -> 65x speed, still 0 RF/t: one normalsmashedmachine per ~154 ticks. Slot 2 = energy upgrade (nuclearcraft:upgrade:1 = 4 obsidian dust + 4 quartz dust + gold pressure plate). The melter (4102,41,7) is power limited (400 RF/t x 800 ticks, TEG gives 20 RF/t); try energy upgrades in its slot 2. 90 of 120 normals built, 14 melted, 64 in the melter, 12 carried.

- (new tick ~610500) ENERGY UPGRADES for the melter: 1 obsidian (crusher -> 4 dust) + 4 quartz (crusher -> 1 dust each) + pressure plate (2 gold ingots) = 1 upgrade, 30000 RF of crusher power. Crusher generator (3073,44,2) got a fresh uranium block at tick ~603400 (lasts ~24000); 3 spare uranium blocks carried. NF furnaces need h.refuel_furnaces() when the fuel slot shows only an empty bucket and nothing smelts.

- (new tick ~611000) RESULT: energy upgrades do NOT lower the melter's 400 RF/t at normal speed (2 are in its slot 2, useless; do not make more). Melter is limited by the TEG's 20 RF/t = 16000 ticks per normal machine. To go faster: more TEGs touching the melter (3 steel + 5 constantan plates + copper coil block each, uranium block and water on opposite sides). 14 smashed machines carried, 63 normals in the melter, 12 normals carried, 30 more to build.

- (new tick ~651100) ALL 120 NORMALS BUILT: 64 in the melter, 39 carried, rest melted (14 smashed in LC2, 1 carried, 2000 mB in the former). Reload the melter from [4101,41,6] whenever it has room, then h.melt_service(). 248 walls carried. NEXT: 36 casings (modularmachinery:blockcasing:0) for 30 larges + 5 glitched/giant steps + maximum; then larges at the table.

- (new tick ~660000) Casings: 72 modularium blend made (288 uranium grit + 288 iron grit + 72 redstone), smelted in NF -> 36 casings:0 (carried). 39 normals, 15 smashed and ~250 walls are in LC2; pickaxe_tough at 699 of 929 uses.

- (new tick ~678300) pool_sewage with a FULL inventory drops the filled buckets into the pool (pick them up from [4097,42,6]); keep >=2 free slots and buckets in ONE stack. Injector capacitor was 100000 RF (2 runs of 46080). 4 larges made, first glitched3 run done if glitched3 is counted below. 30 casings, 48 walls, 6 iron blocks, 62 wheat are in NR_CH[0]; ~200 walls, 37 normals in LC2. Sawmill got 61 wheat for biomass.

- (new tick ~697100) SAWMILL POWER: 0 RF was caused by the decayed uranium block (1027,42,1) under the generator (1027,43,1); replaced with a fresh immersiveengineering:storage:5 (lasts ~24000 ticks; swap again when g.inspect(SAW) shows 0 RF). h.saw_batch(item,meta,n,per) saws and collects; it returns the input unsawn when there is no power.

- POOP ROUTINE that works (tick ~704000): h.saw_batch cuttings (1 per op, 270 ticks) for sawdust, saplings (4 per op, 530) or wheat (8 per op, 530) for biomass; craft bioblend (3 biomass + 1 sawdust -> 4) in the workshop; h.spring(n) water in the normal room; h.poop_rounds in the workshop = +2 poop per bioblend. Merge single buckets through a chest first, and keep >=3 free slots.

- SECOND SERVER RESTART: status()['tick'] began again at 0 when the overall game tick was ~4135068 (nothing lost). Overall tick = 4135068 + tick.
- New helpers in h.py: merge_buckets(n), make_larges(), inj_tank(), glitch3_run() (fills the injector from carried poop, makes one glitched3; needs a large machine carried), saw_batch(). glitched3 made so far: 2 (1 in LC2, 1 in NR_CH[0]); larges: 2 in LC2, 1 in NR_CH[0]. 29 casings in NR_CH[0]. Loop: small-room farm with clickers -> sawmill -> bioblend -> poop_rounds -> glitch3_run.

- NEW CHEST h.LC4=[6145,41,4] in the large room (stand [6146,41,4]): spare uranium blocks, cuttings, saplings, pearls, sawdust, biomass. Use it for overflow.

## Injector power + jam (after 2nd restart)
- Decay generator (7172,42,2): neighbours decay (uranium -> ... -> silver/lead). Replaced (7171,42,2) [place from (7171,41,1) on west face of generator] and (7172,43,2) [place from (7173,41,1)] at tick ~16500: 0.75 -> 8 RF/t.
- Status 'Missing fluid input!' = fluid hatch (7169,41,4) really empty; the large stays in input bus (7173,41,4). Fill 32 sewage buckets, it then runs. ALWAYS check hatch tank by g.inspect before inserting the large.

- FIXED h.inj_tank(): it read 'empty of 32000 mB' as 32000 (cause of the failed third run).

## /work/loop.py (automatic poop/glitched3 loop)
`from loop import *; cycle(8000)`: farm -> sawmill (runs in background) -> bioblend -> poop_rounds -> melt_service -> make_larges -> glitch3_run when 33+ poop and a large are carried; glitched3 stored in LC2. Farm yield ~46 wheat + 4 poop + 36 cuttings per 13000 ticks. 3rd glitched3 made; need 30.

- `long_run(secs)` repeats cycle() and prints one line per cycle; `offload()` puts iron grit/planks/seeds into LC4 (W1 is full).

- URANIUM BLOCKS decay in ~24000 ticks at sawmill (1027,42,1) and injector (7171,42,2),(7172,43,2). saw_power()/inj_power() in loop.py swap them automatically when `immersiveengineering:storage:5` is carried. More blocks: ws_punch tough pick (uranium grit, 11 ticks each) -> furnace_io(UF,IE,14,IE,5) (lava bucket from refuel_furnaces) -> 9 ingots per block at the table.

- 14+ glitched3 in LC2 (count with chest_counts(LC2)); all normals now in the melter (load_normals()). bake() makes bread when <40.

- Walls for larges: 64 moved from LC2 to NR_CH[0]. Surplus oak cuttings are trashed by offload().

- CN2 holds spare poop (poop_stock() keeps 64-128 carried), hammers, constantan picks, wheat.

- Tick ~1362000 (this boot): 25 glitched3 in LC2 + 1 in NR_CH[0]; melter has 13 normals + 2 smashed carried -> last 4 larges = 30 total. 380 poop carried + 192 in CN2 = enough for 4 glitched3 + 6 glitched4: farming no longer needed.
- Side quests open and near: Q121 tome (book, 2 lapis, 2 pearls), Q153 (book, 2 diamond nugget, 4 obsidian), Q74 (quartz->silicon, 2 string = 6 hemp fibre, bonemeal+clay, diamond nugget, redstone, then smelt), Q165 (3 hard carbon = 6 nuclearcraft:dust:8 + 3 diamond nugget).
  book = 3 paper + leather; leather = 3 prestoff; prestoff = paper thrown into a fluid.

- DONE: Q121 (tome), Q74 (processor). Tick ~1365000: the 3 NF furnaces have lava; 83 iron ingots taken from them into the inventory. Next: Q163 cloche, hatches for glitched4.

- glitched4 needs 64000 mB: injector fluid hatch is meta 4 (big, 32000 mB); upgrade to meta 5 = hopper + 3 modularium + hatch:4 + 2 buckets. Energy hatch is meta 1 (small); LV capacitor (7172,41,2) gives only 256 RF/t, need 512 RF/t x180 -> MV capacitor (metal_device0:1) or a second capacitor at the hatch's free east face (7173,41,3).

- INJECTOR UPGRADED (tick ~1367500): fluid hatch is now meta 5 (64000 mB), MV capacitor (1M RF) at (7172,41,2), south side set to Output with the hammer. Charge starts near 0; the generator gives ~8 RF/t. glitched4 costs 92160 RF, glitched3 46080 RF.
- Blocks mined at (7169,41,4) can drop behind the gap: stand at [7169.4,41,3.5], turn to +z, g.walk(ticks=8,forward=1) picks them up.
- h.inj_run/glitch3_run take need=47000; for glitched4: fill 64 poop buckets, inj_run(item=MA,meta=4,need=93000).
- NEXT: 4 giants from 26 glitched3 (LC2 25, NR_CH[0] 1) = make_pattern(compact_cells((WA,0),(G3,0),(CA,0)),(EP,0),1040,MA,4); 20 walls + casing + pearl each.

- Giants made in this step: 4 (carried; plus 1 giant in LC2). Injector needs 6 giants -> 6 glitched4.

- loop.py: inject(3|4) = one injector run with tank/charge checks; tank_fill(mB); finish_run(secs) = melter + larges + injector until everything is used.

- Tick ~1594000: melter EMPTY, all larges used. Carried: 4 glitched4, 4 glitched3 (+2 in LC2). Plan: 2 pearls (pearl_run(2)) -> 6th giant -> inject(4) twice (LC2 giant + new one) -> 6 glitched4 -> maximum: make_pattern(compact_cells((WA,0),(G4,0),(CA,0)),(EP,0),1040,MA,5).

- MAXIMUM MACHINE made and carried (tick ~1626241). Q111 done if the quest says completed. Next: Q116 High Impact Compactor.

## PLAN TO THE ESCAPE (tick ~1626300 of this boot; official count 149 completed incl. Q121, Q74, Q111)
- To leave the pattern platform (y=44) in the large room: g.move(stand) WITHOUT near.
- Q116 raw totals: 224 elite plating (part:3), 224 MgB2 solenoids (part:5), 332 basic plating (part:0), 224 advanced (part:1), 224 DU plating (part:2).
  = ~1480 boron, ~600 magnesium, ~1150 tough alloy (574 ferroboron + 574 lithium), ~900 U238 (isotope separator, uranium ingot/grit -> U238 + U235 nugget, 8000 RF),
  ~900 redstone, ~900 sulfur, 448 each rhodochrosite / calcium sulfate / obsidian dust (crystal binder compound:1), ~332 lead + graphite dust.
  rhodochrosite + sulfur: NC rock crusher on granite (stone:1); fluorite: on diorite (stone:3). CaSO4: dissolver(fluorite+water)->fluorite_water + sulfuric_acid in chemical reactor -> crystallizer.
- 8 tritium lamps = 8000 mB tritium: fusion (D+D: 500 tritium) or irradiator (lithium6 + neutron); neutrons only from fusion. So Q103 fusion comes before Q116's lamps.
- HIC needs 56*1000 + 10000 RF/t while running: needs big storage/generation.
- ORDER: Q56 fission reactor -> Q76 LEU-235 fuel (power) -> mass plating -> Q103 fusion (+32 magnets reward) -> Q96 -> Q116 -> Q113 -> Q115 -> Q104 -> Q5 -> Q93 -> Q92.

- (tick ~1648700) h.take takes TUPLES + pos: h.take(('item',meta,n),pos=chest); h.store(('item',meta),pos=chest).
- loop.nr_tree(want,rounds): oak in the normal room by sneaking + steel axe (~10 logs per 2400 ticks). The large-room tree spot is covered with treated wood: do not use h.tree_farm.
- Made for Q56: 16 ferroboron, 67 charcoal (64 in the manufactory). Tough alloy cooking in the alloy furnace [4103,42,4].
- Uranium at [4102,42,5] (feeds decay generator [4103,42,5]) replaced at tick 1648450: one block = only 4 RF/t. PLAN: fluxducts from TEG [4102,42,7] via [4103,42,7]/[4103,42,6]/[4103,43,6]/[4103,43,5]/[4103,43,4] to manufactory + alloy furnace (+20 RF/t).

- (tick ~1649600) NORMAL ROOM POWER LINE: TEG [4102,42,7] -> fluxducts [4102,42,6],[4102,42,5],[4102,42,4],[4102,41,5] -> alloy furnace + manufactory: together ~12.5 RF/t.
  The MELTER was mined out of [4102,41,7] (it took all TEG power) and is carried / stored with 2 energy upgrades; put it back there only when needed.
  Decay generator [4103,42,5] has no uranium beside it now (its top [4103,43,5] is free but its up face could not be reached).
- Running: 13 ferroboron+lithium -> tough in the alloy furnace; 64 charcoal in the manufactory (charcoal -> material:769 -> put in again -> nuclearcraft:dust:8 graphite).

- (tick ~1675000) Q56 parts: 24 basic plating made, 6 MgB2, ~40 tough, furnaces/glass in progress. NC cobblestone generator (6152,42,4) has NO window: its cobble cannot be taken by hand; use h.cobble(n,tool) at h.CG (iron hammer = gravel). Both steel axes used up (new one = 3 steel + 2 sticks).

- (tick ~1677300) Q56 parts all crafted, task done, reward choice 2 = fission_port claimed (check g.quest(56) state). KEEP the parts: controller, 8 fission blocks, 4 transparent casings, cell block, 2 coolers -> reactor.
  NEXT Q76: isotope separator (4 basic plating, 2 motors, 2 redstone, chassis) needs 12 STEEL (none left): blast iron blocks with TNT or use the IE blast furnace route.

- (tick ~1677800) Q56 COMPLETED (150 quests). BLAST FURNACE formed on the coke oven in the large room (x6146-6148,y44-46,z1-3); may stay, it does not touch the 3x3x3 field. BUT a treated wood step at (6148,44,4) is INSIDE the field: mine it before the next make_pattern.
  Use h.bf_io(iron,n,fuel='minecraft:coal',fmeta=1): 1 charcoal = 2 steel, 150 ticks each. A new steel axe = 3 steel + 2 sticks.

- (tick ~1690100) Q178 claimed. ISOTOPE SEPARATOR placed at [4102,41,7] (normal room, on the TEG; stand [4101,41,6]; slot 0 in, 1-2 out, 800 t and 8000 RF per grit), loaded with uranium grit for Q76: need 9 U235 nuggets + 8 U238 -> fuel_uranium:4.
  Tin pick punch = 1 lead grit each; bronze pick punch = 1 copper grit each. New steel axe made; 1 golden_apple:0 in NR2 (for Q139). Blast furnace still holds ~24 steel to collect.

- (tick ~1698000) Q76 COMPLETED (152 done). Carried: 1 LEU-235 fuel (fuel_uranium:4), 37 steel, lead and copper ingots. Separator [4102,41,7] still running on 35 uranium grit (U238 output in slot 1, needed for DU plating; U235 nuggets in slot 2). Blast furnace still held 12 iron ingots, out of fuel (add charcoal with h.bf_io(0,n,fuel='minecraft:coal',fmeta=1)). 10 logs smelting to charcoal in UF [4098,41,3].
  NEXT: small fission reactor for power, then Q103 fusion.

- (tick ~1702400) DIED in the normal room: a carried LAVA BUCKET was emptied at (4102,42,3) while placing a duct there. RULE: never carry a lava bucket while placing blocks. Corpse emptied, everything is back.
  Lava damage goes on after leaving (~10-15 health of burning): eat to 20 first. Small-room beetroot is used up; bread x20 carried.
  REACTOR being built in the normal room: interior cell (4102,44,2) + redstone cooler (4101,44,2); shell x4100-4103,y43-45,z1-3 without edges; controller on the edge (4102,43,3) (face positions gave 'Casing Incomplete' too). loop.place(item,meta,target,against,stand,sneak) places a block. Duct wanted at (4102,42,3) -> line (4102,42,4).

- (tick ~1703700) FISSION REACTOR WORKS in the normal room: 120 RF/t, -40 H/t net, LEU-235 loaded (72000 ticks of running). Controller [4102,43,3], lever [4102,43,4] in front of it (right-click from [4101,41,4]; powered=true = running). Power leaves through duct (4102,42,3) into the line -> alloy furnace, manufactory, separator.
  'Casing Incomplete' was only a stale state: OPEN the controller's screen once after building, then it checks the structure. Switched OFF while nothing needs power.

- (tick ~1705500) SPEED UPGRADES: speed = 1+n, power = (1+n)^2 / (1+energy upgrades). Alloy furnace [4103,42,4] has 4 speed (slot 3) + 2 energy (slot 4) = 5x speed at 125 RF/t = what the reactor gives. 28 speed upgrades carried, 32 left in the ingot former [4101,41,7] slot 1.
  Q103 NEEDS: 64 magnets = 256 advanced plating + 256 copper solenoids; plus core (4 elite, 2 MgB2 solenoid, 2 chemical reactors [1 in NR2], chassis). Raw: ~1050 tough (525 ferroboron + 525 lithium; 263 steel + 263 boron), ~1050 redstone, ~520 copper, ~260 lead, ~260 graphite, ~260 iron for solenoids + 263 iron for steel.
  Picks (1 grit per punch): tin = lead (150 uses), bronze = copper (325), constantan = iron (275). Iron pick (250) = 42% redstone. Steel pick (400) = 16% lithium, 16% boron.

- (tick ~1755800) loop.py new helpers: quiet(f,...), smelt([(item,meta),..],max_ticks) = keeps 3 NF furnaces going, lava_stock(n) = fills buckets at the crucible into CN2, fuel_nf(), reactor(True/False) = lever (switch OFF when idle: fuel burns even when full). Reactor fuel 50 % left.
  Tough alloy and copper solenoids for Q103 are collected in NR3 [4098,41,6]. Workshop chests are FULL (146 lead grit in W1). PLAN: electrum picks (100 redstone each) from gold+silver grit, bronze pick for copper, steel picks for lithium/boron.

- (tick ~1764200) New chests in the normal room on top of NR2/NR3: (4098,42,4) and (4098,42,6): [] hold electrum picks and redstone blocks. loop.nr_punch(tool,times,step,compact) punches the FLOOR of the normal room (all compact machine walls count), so no workshop trips are needed.

- CORRECTION: the two chests first failed to place; now standing: [[4098, 42, 4], [4098, 42, 6]] (usable [[4098, 42, 4], [4098, 42, 6]]). [4098, 42, 4] holds picks + redstone blocks.

- (tick 1766100) ALMOST DIED: a worn-out pick (damage = durability) stays as an item and punches like a bare hand, 0.5+ health each. nr_punch now only holds picks with uses left; never loop left_click on a wall without checking the damage value.

- (tick ~1789949) 159 redstone blocks (1431 redstone) in chest [4098,42,4]: enough for the Q103 plating. Chest [4098,42,6] gets lead/copper grit. nr_punch now also picks its drops up from the floor. Bread is low (~5): bake more before long work.

- (tick ~1805900) COKE: charcoal -> coke in the coke oven (2000 t) gives 8 steel per coke against 2 per charcoal: h.oven_io(n) loads charcoal, h.bf_io(iron,n) burns coke by default. Drain creosote with h.creosote(n) when 12000 mB.
  Stock for Q103: 128 lead + 64 copper ingots in [4098,42,6]; 263 iron ingots in NR1/NR3/[4098,42,6]; furnaces hold 128 lead grit + 64 copper grit. BOTTLENECK = steel (~230 for tough + picks): fell oaks (nr_tree) -> charcoal -> coke.

- (tick ~1840100) Large room via h.enter_large() (go_room('blast') is another room). LC2 [6153,41,5] is seen from [6152,41,6] (the crucible hides it from [6151,41,5]). Coke oven loaded with 46 charcoal; it had stopped on a full creosote tank, 7 buckets drained; filled creosote buckets are in LC3 (furnace fuel, 4 smelts each). 12 steel carried, 28 charcoal carried. Axe tool.axe_steel 75 used, saplings in NR2 [4098,41,4].

- (tick ~1892109) 1200 steel-pick punches done: totals boron 287, lithium 237, Mg 107, quartz 323, lapis 479 in the normal-room chests. 3 worn-out steel picks (meta 400) carried: throw them away, never punch with them. Blast furnace holds ~64 iron + ~10 coke (collect steel with h.bf_io(0,0)); coke oven stops each time its tank hits 12000 mB (500 mB per coke); I own 6 creosote-filled buckets more in LC3. Now: ferroboron (steel+boron) in the alloy furnace.

- (tick ~1904145) CREOSOTE LOOP: burn filled creosote buckets (forge:bucketfilled) in the NF furnaces (800 ticks each, slot 1), then use the empties to drain the coke oven (h.creosote(12)), so the oven keeps running. Steel is stored in [4098,42,6]. 128 tough being made in the alloy furnace. Separator holds 36 U235 nuggets + 36 U238 = 4 more LEU-235 fuels (9 nuggets -> ingot; 1 ingot + 8 U238). Reactor fuel ~31%.

- (tick ~1912800) Reactor: 4 spare LEU-235 loaded in the controller (slot 0), 72000 ticks each. Separator emptied (load more uranium grit for later fuel). ~203 tough stored (NR3 / [4098,42,4]), 128 ferroboron cooking. Steel picks give ~16-18% lithium per punch; lithium is the scarce part of tough (about 270 more needed).

- (tick ~1940938) Q103 tough alloy: ~520 made/in progress; lithium 265 and boron 450 in stock are ENOUGH for the ~1050 needed, so no more steel picks for them. Still short: steel (~130), iron for 128 more copper solenoids (128 iron), graphite (38 of 256). Iron grit is in LC4 (large room, stand [6146,41,4]).

- (tick ~2029763) NEW MODULE /work/q.py (from q import *): fetch, bank, totals, slots, af_wait, craft + item constants. Q103: 256/256 copper solenoids DONE (NR3 and others); ~780 tough stored + last batches cooking; graphite ~200 of 256, rest from charcoal in the manufactory (charcoal -> 769 -> dust:8). NEXT: basic plating (2 graphite + 2 lead -> 2), advanced plating (4 redstone + 4 tough + basic), electromagnets (4 copper solenoid + 4 advanced), then fusion core parts.

- (tick ~2055575) Q103: 64 fusion electromagnets (nuclearcraft:fusion_electromagnet_idle, NOT accelerator_electromagnet_idle) crafted, carried. Remaining: fusion_core = 4 elite plating + 2 MgB2 solenoid + 2 chemical reactors (1 in NR2) + chassis. Reactor switched OFF.

- (tick ~2059299) FUSION CORE CHAIN (Q103): 16 boron ingots made (furnace on dust:5). Crystal binder x16 = 8x (rhodochrosite dust + CaSO4 + obsidian dust + Mg dust). Machines still to build: rock crusher (4 adv, motor, 2 actuator, chassis, tough), dissolver (4 adv, hopper, 2 lapis, chassis, motor), crystallizer (4 adv, 3 copper solenoid, chassis, cauldron), 2nd chemical reactor. Have: chemical reactor, 2 melters, electrolyser (NR2).
  Chemistry per CaSO4: sulfur dust -melter-> 666 sulfur; +1000 O2 -> 1000 SO2; +500 O2 -> 1000 SO3; +1000 water -> 1000 H2SO4; fluorite dust + 1000 water -dissolver-> 666 fluorite_water; +1000 H2SO4 -> 666 calcium_sulfate_solution -crystallizer-> CaSO4. Gems -> dust in the manufactory.
  DU plating: 16 U238 + 16 sulfur + 4 advanced. Separator [4102,41,7] running on 13 uranium grit; 16 uranium ingots + 3 uranium dust carried for it.

- (tick ~2124614) Core parts in the normal-room chests: 2 MgB2 solenoids, 2 DU plating (+14 U238, 3 sulfur), 18 advanced, 20 boron ingots, 2 chassis, ~37 tough, 64 electromagnets. Constantan pick (3 constantan + 2 sticks) = 275 iron grit, best iron source. Next: 10 copper solenoids, 3 motors, 1 servo, 2 actuators (piston), 3 chassis, cauldron, hopper -> rock crusher, dissolver, crystallizer, 2nd chemical reactor.

- (tick ~2134153) In the normal-room chests: 3 motors, 1 servo, cauldron, hopper, 12 copper solenoids, 8 gold ingots. Reactor OFF (33% of the current fuel, spares inside). Carried: ~40 cobblestone, 70 steel, 207 iron. Next: 2 pistons -> 2 actuators, 3 chassis, then rock crusher, dissolver, crystallizer, 2nd chemical reactor; diorite = 2 cobble + 2 quartz -> 2, granite = diorite + quartz.

- (tick ~2140608) ROCK CRUSHER at [4102,43,5] and DISSOLVER at [4102,43,6] on top of the ducts (open from [4100,41,4]; crusher slot 0 in, 1-3 out, 4 speed, 5 energy). To place on a thin duct aim at hitp=[.5,.7,.5] with sneak from [4103,43,5]. Granite -> rhodochrosite + sulfur, diorite -> fluorite. Crystallizer carried; 2 chemical reactors, 2 melters, electrolyser in the chests, not placed yet.

- (tick ~2143594) 4/4 DU plating done, 17 rhodochrosite + 9 fluorite dust carried. Acid chain placement (normal room), result {"reactor": true, "crystallizer": true, "melter": true, "electrolyser": false}: chemical reactor (4101,42,6), crystallizer (4101,42,5), melter (4101,42,3), electrolyser (4103,42,3). They may hide the separator/manufactory from [4100,41,4]; mine them with a pickaxe (h.hmine) after the crystal binder is made; both chemical reactors go into the fusion core.

- (tick ~2145745) ELECTROLYSER placed at [4103,42,3] (slot 0 speed, 1 energy upgrades; fill by right-clicking with water buckets, h.scoop_nr(n)). The ALLOY FURNACE HAS NO UPGRADES NOW (its 4 speed + 2 energy were taken out; never put 4 speed in without the 2 energy: 25x power). Melter mined out and carried: its 2.88M RF buffer swallowed all power; place it only when sulfur is to be melted. Chest [4102,41,6] is hidden while the crystallizer stands at (4101,42,5). Oxygen needed: 1500 mB per CaSO4 = 12000 mB = 24 runs.

- (tick ~2154395) Crystal binder parts in stock: rhodochrosite 32, obsidian dust 8, sulfur 15 (3 IE + 12 TF), Mg plenty; only CaSO4 x8 missing. Squeezer [4100,41,3] works with a lever at [4099,41,3] (h.squeeze(item)). Dissolver holds the fluorite and 12 buckets of water; electrolyser makes O2 (500 mB per run). NEXT: when O2 is ~4500 mB place the melter for the sulfur, then SO2 -> SO3 -> H2SO4 -> CaSO4 solution in the chemical reactor [4101,42,6] (move fluids with buckets), crystallizer [4101,42,5].

- (tick ~2163530) After loop.farm_run I am in the SMALL room: h.go_room('normal') before crafting. Reactor controller: slot 0 spare fuel (1 left), slot 1 depleted fuel, slot 2 = fuel in use; make more LEU-235 soon (separator [4102,41,7] had 16 uranium ingots loaded).

- (tick ~2179788) NEW MODULE /work/fluid.py (from fluid import *): draw(machine,'Oxygen',n), pour(machine,name,n), tanks, conf(pos,setting,value). Electrolyser tanks 1+2 (hydrogen, deuterium) have all sides 'none' so buckets draw only OXYGEN; hydrogen voids its excess; deuterium is KEPT in tank 2 for fusion. Melter mined out again (carried). Chemical reactor [4101,42,6] makes SO2 from molten sulfur + oxygen.

- (tick ~2199438) Chemical reactor rule: it stalls when an OUTPUT tank still holds the previous product; draw it off completely before the next step (conf(CR,'empty_tank',N) destroys a leftover). SO2 step done, SO3 step running/done; next 8 water buckets -> H2SO4, then fluorite water (5994 mB in the dissolver) -> CaSO4 solution.

## (tick ~2249389) Q103 fusion DONE
- Acid chain finished: 9 CaSO4 -> 16 crystal binder -> 4 elite plating -> fusion core. Q103 complete, claimed (+32 fusion electromagnets).
- Chemical reactor #1 was mined out of [4101,42,6] and used in the core; its fluids are gone. For more CaSO4 a new chemical reactor is needed.
- Chemical reactor tank rule: SO2/SO3/acid AND HF all leave via output tank 2, CaSO4 solution via tank 3. Bucket draw takes tank 2 only if tank_2_<all six sides> = 'out'. Open them for SO2/SO3/acid; set them to 'none' only just before drawing the solution, then open again.
- Machine stalls while an output tank holds another old product.
- Fission reactor slot 0 (spare fuel) is EMPTY: make more LEU-235.
- Alloy furnace has no upgrades now (its 2 speed + 2 energy sit in the electrolyser). Never 4 speed without 2 energy.
- Fusion core + 64 magnets are carried/stored, not built yet. Smallest reactor fits in 9x9x9.
- NEXT: Q96 irradiator, then Q116.

- CORRECTION (tick ~2257900): the crude blast furnace on the coke oven DOES block the 3x3x3 field: its bricks (6147,44-46,3) and (6148,44-46,3) are in the rim that must stay empty ("Invalid block in field area"). The wood step (6148,44,4) is also inside the field. Mine these 6 bricks before every field recipe. Always RIGHT-CLICK a projector to see the fault: its probe shows "Recipe for" even when the rim is blocked.

- (tick ~2259228) 1 ender pearl made, irradiator crafted: 1 carried (Q96). Crude blast furnace now lacks 6 bricks (x6147-6148, y44-46, z3), rebuild only if steel is needed.

- (tick ~2261988) Q96 and Q122 DONE (155 completed). Fluid transposer (thermalexpansion:machine:8) carried. Irradiator, fusion core and 6 blast bricks are in the normal-room chests. NEXT: Q126 glowstone bucket, then Q116 parts (duct_32:2 = duct_32:0 + 200 glowstone, duct_0:5 = duct_0:9 + 500 cryotheum, both in the transposer).

- (tick ~2262455) Crystallizer mined out and stored in the normal room; chest NR1 [4102,41,6] and the isotope separator [4102,41,7] are reachable again from [4100,41,4]. 3 LEU-235 made for the fission reactor (72000 ticks each, 120 RF/t).
- FUSION POWER: each fusion magnet needs 200 RF/t, 64 = 12,800 RF/t. Neutrons come ONLY from fusion (D+D: 5 mB per 1000+1000). Needed for Q126/Q116: about 80 mB neutron for 8000 tritium, ~60 mB for 3000 glowstone. So PLAN: bigger LEU-235 fission reactor (config: capacity 64000 per block of volume, coolers in RF table order water,redstone,quartz,gold,glowstone,lapis,...) in the giant room, then the fusion reactor there (needs fusion_connector = 4 tough + 4 basic plating + copper).

- (tick ~2262503) DESIGN BIG FISSION REACTOR (from /work/fission_opt.py, calculated, not yet built): interior 3x3x3, LEU-235, 2760 RF/t, heat 1850 vs cooling 1860, 1 fuel load per ~6545 ticks. Layers y0..y2, rows z0..z2, letters x0..x2 (C cell, L lapis cooler, T tin cooler, W water cooler): y0 LCC/LLL/CLC, y1 CLL/CTW/LCC, y2 LCC/CLL/LLL. Shell 54 casings (no edges). Parts: {'tough': 90, 'steel': 32, 'glass': 44, 'lapis blocks': 28, 'tin': 8, 'casing': 54}.

- (tick ~2303545) For the big fission reactor: tough 93 (NR chests), lead ~84, glass 35 carried. Alloy furnace has 2 speed + 2 energy again. q.totals() fixed (takes full (item,meta) pairs). STILL NEEDED: 54 graphite dust (charcoal -> manufactory twice), then 54 casings, 11 cells, 16 coolers.

- (tick ~2352827) Big fission reactor parts crafted: {'casing': 56, 'lapis': 14, 'tin': 1, 'water': 1, 'cells': 10, 'glass left': 2, 'tough': 4, 'steel': 0} (casings in NR chests, coolers and cells carried). Needs 2 more glass for the 11th cell; the controller comes from the small reactor [4102,43,3]. Place: giant room, together with the fusion ring.

- (tick ~2353701) MAXIMUM MACHINE placed in the normal room at [4101, 42, 3] (on the stone barrel); enter from [4100,41,4]: hold PSD, right-click it. Arrival inside: [9223.5, 41.0, 7.5], walls [{'id': 'compactmachines3:wall', 'count': 1014, 'from': [9216, 40, 0], 'to': [9230, 54, 14]}]. It is for the big fission reactor + fusion ring; Q116 needs the machine back as an item later.

- (tick ~2356535) BIG FISSION REACTOR BUILT in the maximum room (module /work/fis.py: enter_max(), build(), put(), CTRL): outer x9217-9221, y41-45, z1-5, controller (9221, 42, 3), lever (9222, 42, 3). Structure complete, 11 cells, 2760 RF/t, -10 H/t. Steps of 6 walls at (9222-9224,41-43,2). 1 LEU-235 load = ~6545 ticks: SWITCH OFF when idle, more fuel needed (9 uranium -> 9 U235 nuggets + 9 U238 in the separator).
- The small reactor in the normal room has NO controller now, so the normal-room power line is DEAD until power comes from here (compact machine tunnels: 4 tunneltool in LC2) or a new controller is made.
- Free space for the fusion ring: x9221-9229, z5-13 (9x9), may use the empty edge column (9221,y,5).

- (tick ~2357000) FUSION FUEL PLAN (replaces D+D; from recipes.jsonl, not yet run): H 1000 + Li6 144 -> 1000 TRITIUM (350 ticks, no neutron needed). T 1000 + Li7 144 -> 20 mB neutron (500 ticks). H+H -> 1000 D. Irradiator Li6 144 + 10 neutron -> 1000 T. Need: 8000 T for tritium lamps, ~60 mB neutron for ~3000 glowstone => 11 runs H+Li6 + 3 runs T+Li7. Electrolyser [4103,42,3] holds 16000 H2, 2100 D2, 4000 O2.
- Ring size 1 as I understand it (to verify by right-click on the core): core 3x3x3 (+-1), plasma tube at distance 3 height y1; magnets: y0 and y2 at distance 3 (24 each), y1 at distance 4 (32) and distance 2 (12 + 4 connectors) = 92 magnets x 200 RF/t = 18400 RF/t (96 owned). Duct at (dist 4,y2) touches 2 magnets, so does (dist 2,y0).
- Neutron amounts are < 1 bucket: must go by pipe/adjacent machine to the irradiator.

- (tick ~2361513) POWER LINE FROM THE BIG REACTOR WORKS: fission port (9221,42,4) in the east wall, fluxducts (9222,42,4)+(9222,41,4), tunnel in the floor (9222,40,4) set to east = normal-room duct [4102,42,3]. Tunnel: hold tunneltool, right-click a wall block; right-click again with an empty hand cycles the side. Leadstone duct = max 1000 RF/t. The ring's space must leave these blocks alone or use another height.
- Separator [4102,41,7] loaded with 30 uranium dust (800 ticks each). 11 leadstone fluxducts and ~11 glass carried. Thin ducts: place against a full block face, not against another duct.
- FUEL FOR FUSION, better: B11+B11 or Li7+Li7 -> 20 mB neutron per 288 mB, no tritium needed. Isotopes only from a CENTRIFUGE (144 boron -> 144 B11 + 48 B10; same for lithium): 4 advanced plating + ferroboron + 2 motors + chassis + servo. B10 144 + 10 neutron -> 1000 T in the irradiator. 351 boron dust in stock.

- (tick ~2395943) Blast furnace is COMPLETE again (stands in the field's rim: mine bricks (6147-6148,44-46,3) before any field recipe). To form it: IE hammer from the FLOOR at [6147,41,6], right_click(h.BF) without face. Way up to (6149,44,4): the ledge route [6149,41,7]..[6150,44,3], then [6149,44,4].
- Making 30 tough (carried) for: centrifuge (4 advanced, 2 motors, chassis, servo, ferroboron) + 4 fusion connectors. 18 graphite carried -> basic plating (2 graphite + 2 lead -> 2).

- (tick ~2419494) CENTRIFUGE at [4101,42,5] (4 speed; slot 0 speed) holds the fusion fuel: tank 1 = molten B11, tank 2 = molten B10. Machines do NOT push fluids to neighbours by themselves in the default setting: carry buckets (draw/pour in fluid.py). Melter takes boron ingot/dust (144 mB each); mined out after use, it swallows up to 8.6M RF.
- 4 fusion connectors CRAFTED (carried). Reactor buffer 1.72M RF lasts ~1700 ticks at the 1000 RF/t line; refill = lever on for ~1000 ticks (15 % of a fuel load), then off.
- Next: ~60 ducts for the ring (6 redstone + 2 lead + glass -> 6), LEU-235 spares, energy storage for 18400 RF/t (Li-ion battery or bursts), build the ring in the maximum room.

- (tick ~2422140) MAGNET TEST: a fusion electromagnet holds 256000 RF, draws ~200 RF/t while active, switches on at a low charge (seen active at 44750) and was idle again at 7000. So the ring cannot save up power itself: 92 magnets = 18400 RF/t must come from STORAGE that is cut off from the ring (one duct missing) until full.
- PLAN STORAGE: ~12 basic voltaic piles (each 4 basic plating + 4 Cu solenoids + Mg block) in the maximum room; capacity to be measured after the first one. Need: 48 graphite, ~70 lead, ~100 copper, 48 iron, 108 Mg + 60 ducts. Li-ion needs 12 diamond dusts: no.
- Controller holds 3 spare LEU-235 (slot 0) + 64 % of the one in use. Separator [4102,41,7] can be used from [4100,41,6] when nothing stands at (4101,42,6). 11 ducts, melter, 4 connectors, 720 mB B10 / 2160 mB B11 (centrifuge).

- (tick ~2474218) 325 copper + ~150 lead smelted for the voltaic piles and ducts (normal-room chests). While the centrifuge stands at (4101,42,5), chest [4102,41,6] is hidden from [4100,41,4]: stand at [4100,41,6]. Next: logs -> charcoal -> 48 graphite -> 48 basic plating.

- (tick ~2516993) 12 BASIC VOLTAIC PILES crafted (1 placed for a test at (9223, 41, 4), rest carried). 11 ducts + 4 fusion connectors + 96 magnets in stock for the ring. All boron is centrifuged: 2880 mB B11, 960 mB B10 in the centrifuge [4101,42,5].

- (tick ~2517305) VOLTAIC PILE: 1.6M RF, all sides start as "in"; sneak + right-click with an empty hand on a side toggles it to "out" (state shows it); an out side fills a touching block almost at once; a leadstone duct contact passes 1000 RF/t.
- RING DESIGN in /work/ring.py (NOT BUILT YET): core centre x9225 z9, ring y44-46 above the floor; piles chained at y42 from the port (9221,42,4) along x9222; collector ducts below/beside them; two GATE ducts [(9223, 43, 8), (9219, 43, 13)] stay out until the piles are full. auto([(item,target)..]) places blocks by itself. need(): {'magnets': 92, 'connectors': 4, 'piles': 12, 'ducts': 78}.

- (tick ~2526661) PILE CHAIN BUILT (12 piles, see ring.py PILES): each passes power to the next, all bottoms and the east sides feed LOWNET ducts (built). Mined piles KEEP charge and side settings (item nbt). Side clicks: sneak + empty hand, the face must be visible. Temporary blocks to remove at the end: magnet step (9224,41,8), wood (9222,43,6),(9223,43,6), wood step (9221,41,7) (way over the row: [9225,41,8],[9224,42,8],[9222,43,8],[9221,42,7],[9220,41,8]). NEXT: core on a column at (9225,44,9), then MAGS/CONN/INNER/OUTER with ring.auto, GATES last.

- (tick ~2538362) FUSION RING COMPLETE, core says "E-magnets not Powered" (size 1). IMPORTANT: size 1 has NO connectors; those 4 cells hold magnets (96 in all). Connectors make the core size 2. 4 connectors were lost/dropped in the ring (not needed). All 12 piles full (~19.2M RF = ~1000 ticks of 19200 RF/t), fission reactor switched OFF (lever (9222,42,3), 97.7 % of a load + 2 spares).
- Core stand: [9225,47,9] (top of the core). ring.py: go(UP) from the east floor to the core top, go(DOWN) back to the lever; core_state() = inspect of the core. auto/build take region=lambda cell: ... to limit where to stand; known()/forget(p) keep /work/occ.json.
- STILL OPEN: riser duct (9219,45,13) (reach it from the west pocket: drop in from above, way out = wood steps (9221,41,6),(9221,41,7), mine magnet (9222,44,6), replace it from [9222,43,5]). Then fuel into the core, then GATES [(9223,43,8),(9219,43,13)] last (they switch the magnets on).

- (tick ~2592062) FIRST RING TEST: ring powered with 12 piles -> core reached only 52 kK (needs 8000). MEASURED: core heats ~0.035 K per RF, cools ~4.4e-5 of its heat per tick, takes every RF it gets, also while the magnets are off. => ignition needs ~230-320 MRF in one go (within a few 1000 ticks), THEN magnets 19200 RF/t while a run lasts. Reaction time does not depend on temperature.
- Core holds 2856 mB B11 (tank 0) + 1856 mB Li7 (tank 1) + one loaded charge: Li7+B11 -> 20 mB neutron, 900 ticks. Same fuel cannot fill both tanks by bucket.
- Irradiator (9225,47,8) on the core with 2000 mB molten redstone; fluiduct (9225,47,9) + servo pulls from the core; power duct (9225,47,5-7) from the OUTER ring.
- BOTH gates must be open to charge the bank: gate 2 = (9223,43,8) (east floor), outer riser cut at (9220,46,13) (from [9222,47,12] on top). Mistake made once: only one was open, 1.4 fuel loads lost. Check after ~600 ticks that a pile fills.
- FUEL: TBU = 9 thorium ingots (furnace: nc dust:3 -> thorium:4), 1380 RF/t, ~13090 ticks, ~18 MRF per load; 297 thorium dust = 33 loads. No uranium needed for power.
- PLAN STORAGE: upgrade piles: advanced = 3 basic + 4 advanced plating + Mg + Cu; DU = 3 advanced + 4 DU plating + Mg + Cu; elite = 3 DU + 4 elite plating + Mg + Cu (capacity to be measured, expected x4 each). The compactor (Q116) needs big storage too.
- LC normal room: centrifuge [4101,42,5] holds 120 Li + 880 mB Li7 + 960 mB Li6; melter [4101,42,6] 700 mB molten redstone; carried: B10 bucket.

- (tick ~2620000) SEPARATOR [4102,41,7] now fed by a duct at (4102,42,7) (was a thermoelectric generator giving only 20 RF/t; generator kept in a chest). 4 speed upgrades: 160 ticks and 40000 RF per item. Use sep.py: feed(item,meta), sep_state(). The melter must NOT stand at (4101,42,6) while the separator is used (blocks the view).
- Thorium: separator turns nc dust:3 or ingot:3 into thorium:4 (Th-232) + a Th-230 nugget; 9 thorium:4 -> fuel_thorium:0 (TBU). Never let the reactor run dry: keep 9 U235 nuggets or a spare fuel.

- (tick ~2638000) Reactor OFF with 6 TBU loads inside (reserve), bank full. GATHERING CAMPAIGN for storage (3 elite piles need about: 81 basic piles, 480 basic / 156 advanced / 48 DU / 12 elite plating, 324 Cu solenoids, ~770 Mg, ~630 tough) and Q116. Steel pick punching gives Mg 5 %, lithium/boron ~17 %: ~30000 hits = ~75 steel picks. nr_tree: ~930 ticks and ~4 logs per oak, 1 axe use per log; charcoal = smelted logs; 1 charcoal = 2 steel in bf_io(iron,n,fuel='minecraft:coal',fmeta=1). First test ONE advanced pile to measure the capacity.
- h.store takes (item,meta) PAIRS; h.take takes (item,meta,count).

- (tick ~2710100) STUCK SPOT normal room: on top of (4103,41,2) at [4103.5,42,2.7] after picking up logs. Way out: mine shell block (4103,44,2) (now removed, keep it open), then [4103,43,3],[4103,43,4],[4102,42,4],[4101,41,4]. loop.home() does this route; nr_tree uses it.

- (tick ~2801000) gather.py: gather(rounds,hits) punches with steel picks, banks and trashes; purge() clears junk from chests. 3300 hits = 175 Mg, 518 Li, 518 B, 479 quartz, 244 Th dust, 46750 ticks. Chests full again: chest space is the limit, build more chests. Blast furnace (large room) had 34 iron + 16 charcoal, coke oven 17 charcoal. 40 steel in the normal chests. NEXT: craft one advanced voltaic pile and measure it. Bread is used up, 28 apples carried.

- (tick ~2826120) MEASURED: advanced voltaic pile = 6.4M RF (x4), crafting keeps the charge. It stands at (9222,42,13) in place of basic piles (9222,42,13),(9221,42,13),(9220,42,13); all its sides are still "in" (set east/down to out before using the bank).
- IDEA under study: core loss at 8000 kK = 8e6*4.4e-5/0.035 = ~10,000 RF/t, time constant ~22,700 ticks. A steady supply of 15,000+ RF/t would ignite it in ~25,000 ticks without huge storage -> denser fission reactor (adjacent cells) instead of 3 elite piles.

- (tick ~2826200) REACTOR OPTIMISER /work/fopt.py solve(H,power,heat,seed) (cooling W60 R90 L120 T120, power=base*(neighbours+1), heat=base*(n+1)(n+2)/2; matches the game for the present core). 3x3xH interior, best found: H7 LEU 6240 / TBU 5700 RF/t; H11 (to the ceiling) LEU 9720 (2057 ticks per fuel, 20 MRF) / TBU 8940 RF/t (2939 ticks per fuel, 26 MRF), 150 casings, ~310-330 tough in all. Present 3x3x3: 1380 with TBU. Lapis coolers need 18 lapis each: DO NOT trash lapis any more if this is built. FIRST re-measure core heating/cooling with the full bank.

- (tick ~2832900) SECOND CORE TEST (20.8M RF, core curve in coretest.json): core 0.0342 K per RF, loss 4.6e-5 of the heat per tick (=> ~10,800 RF/t at 8000 kK) CONFIRMED. But the core got only ~1M RF: the 96 MAGNETS EAT 200 RF/t EACH (19,200 RF/t) as soon as they are connected, and INNER ducts touch core AND magnets. => HEAT THE CORE ALONE: keep both magnet feeds cut ((9223,43,8) and (9220,46,13) removed) and feed the core from below by voltaic piles: chain (9222,42,8) -> (9223,42,8) -> (9224,42,8) -> (9224,43,8) with up=out touching the core bottom (9224,44,8). Side settings of a pile stay in the item, so set hidden sides before placing. Magnets go on only after ignition temperature is reached.

- (tick ~2835650) CORE-ONLY FEED BUILT AND WORKING: piles (9223,42,8) basic, (9224,42,8) basic (up=out), (9224,43,8) advanced (up=out) touch the core bottom (9224,44,8). 1.08M RF gave +40 kK (as predicted), magnets take nothing. Loss measured 4.9e-5 per tick. Both magnet feeds are cut (3+ ducts carried). Row piles left: (9222,42,4..10); gaps at (9222,42,11..13) and ducts (9223,42,12),(9223,42,8) removed. Core can be read from [9226,41,8] via g.inspect([9226,44,8]). WEST POCKET TRAP: pick_up near the row can walk me in; way out = gap [9223,41,12]. Reactor lever: from [9223,41,3].

- (tick ~2836000) Reactor OFF again (~82 % of a TBU load left inside + 5 TBU). Piles (9222,42,9) and (9222,42,10) are dead ends behind the bridge and only swallow power: move them upstream or remove them. DECISION: extend the fission core to 3x11x3 (layouts in /work/fission_tall.json, string order x, then y, then z). KEEP LAPIS from now on (gather.JUNK trashes above 128: raise it).

- (tick ~2843000) Bulk stock (quartz, thorium/boron/lithium dust, cuttings) moved to LC3 [6147,41,4] (stand [6147,41,5]) and LC2 [6153,41,5] in the large room. Constantan pick = 275 iron grit; 6 constantan ingots left. Coke oven needs creosote drained (12000 mB limit).

- (tick ~2896500) STEEL: 215 carried, blast furnace still holds 64 iron + ~59 charcoal. Making ~246 tough alloy for the tall TBU core (needs also 70 steel for coolers, 450 lapis, 96 graphite + 96 lead for casings, 152 glass). Food: only ~26 apples, no bread: run the farm soon.

- ALLOY FURNACE: output slot holds 64, so load at most 32 pairs at once: gather.alloy_run(a,b,out,n) does it.

- (tick ~2999300) 36 empty coolers + 174 tough + 81 steel made for the tall core. MISSING: 66 lapis, 27 lead, 96 graphite (charcoal), 148 glass; tin dust (46) smelting; redstone from 17 blocks.

- (tick ~3111200) Tall core parts so far: 101 casings, 36 empty coolers, ~143 tough, 46 tin, ~122 lead, all in the normal chests. STILL: lapis to 450, 148 glass (gravel -> sand -> glass), then cells (4 tough + 4 glass), lapis/tin/redstone coolers.

- (tick ~3147500) ALL PARTS for the tall core are in the normal chests: 38 cells, 25 lapis (cooler:6), 5 tin (cooler:14), 5 redstone (cooler:2), 101 casings. LAYOUT TO BUILD = /work/fission_tall.json key "0" (keeps the standing layers y42-44; 8880 RF/t, net heat 0, 3000 ticks per TBU). String index = (x*11+y)*3+z with x,z 0..2 -> 9218+x, 2+z and y 0..10 -> 42+y. Walls to y52, lid y53; the old lid y45 (3x3) must be mined first. Reactor must be OFF while open.

- (tick ~3149600) TALL CORE IN PROGRESS (tall.py: build_to(a,b), check(y), finish): layers 45-49 done, 50-51 being built from on top. Layer 52 + lid y53 must be placed from OUTSIDE (no headroom on top of y52): stand on a scaffold east of the core at y50/51. ring.stands now searches up to y53.

- (tick ~3150850) TALL CORE CLOSED: last wall (9221,52,3) placed. New climb on the east side of the core: treated wood steps (9222,44,3),(9222,45,2),(9222,46,3),(9222,47,2),(9222,48,3),(9222,49,2) on top of the old steps (9222-9224,41-43,2); zigzag z3/z2 with jump_to, one block up each. From y47/48 this is the way to the ring top. NEXT: check controller, make TBU, remove dead-end piles, heat the core alone.

- (tick ~3151400) TALL REACTOR WORKS: 3*11*3, 48 cells, 8880 RF/t, net heat 0 (size only updates when the lever is switched on). Equilibrium of the core ~6390 kK, so the last ~1700 kK must come from a PRECHARGED BANK: plan 8 advanced piles (~51M RF), charged early (while the core is cold), then dumped at the end by placing them against the core. Dead-end basics (9222,42,9),(9222,42,10) = first 2 of 24 basics. Needs ~120 graphite, 120 lead, 184 copper, 88 iron, 206 Mg, 128 redstone, 128 tough. FUEL: 128 Th232 + 256 thorium dust = ~42 TBU, enough for 5 time constants. (TBU oxide would need 3600 mB O2 per fuel: rejected.) Tree leaves at y43 can block [4100,41,6]: mine them.

- (tick ~3153650) CORE HEATING since tick 3152085 (20 TBU loaded = ~60,000 ticks, about +280 K per tick at first; 380 kK reached). Core-only feed confirmed. Dead-end piles (9222,42,9),(9222,42,10) mined FULL (1.6M each) and carried/banked as start of the bank; drops fall in the west pocket: pick_up from [9223,41,12], leave the same way. In scripts: `from tall import *` hides the module gather, use `import gather as GA` AFTER it. Separator: 64 thorium dust loaded at ~3151880.

- (tick ~3213150) CORE LOSS CORRECTED (old 4.6-4.9e-5 was only true when cold): loss in K/tick = T*(0.0279+0.00456*ln T), T in kK. 8880 RF/t (= 286 K/tick, 0.0322 K per RF) levels off at ~4330 kK (measured 4233 after 60,000 ticks). Holding 8000 kK needs ~17,100 RF/t. From 4330 to 8000 = ~114M RF in one dump.
  NEW PLAN: bank = 9 advanced piles -> 3 DU piles -> 1 ELITE pile (NuclearCraft sizes: DU 25.6M, elite 102.4M expected, UNVERIFIED) + ~3 more advanced + the existing ones. Charge the bank FIRST (13,500 ticks), then reheat the core (~57,000 ticks = 19 TBU), then place the bank against the core with up/side = out.
  Needs for elite: 25 more basics (100 basic plating, 100 Cu solenoid, 25 Mg blocks), 36 adv plating for the advanced ones, 12 DU + 4 elite plating (64 sulfur, 64 U238, 64 redstone, 64 tough, 16 crystal binder, 16 boron ingot).
  Reactor OFF now with ~7 TBU inside, 64 thorium dust in the separator, 128 more in stock.

- !! POWER OF THE NORMAL ROOM = the big reactor (port (9221,42,4) -> ducts (9222,42,4)/(9222,41,4) -> tunnel (9222,40,4) -> duct [4102,42,3]). Lever (9222,42,3) off = ALL normal-room machines stop. Run machines in batches with the reactor on: /work/sched.py run(AQ,MQ,punch) serves alloy furnace + manufactory while punching. A buffer pile does not work simply: it would drain through the tunnel into the core.

- (tick ~3262950) BANK: 3 advanced piles placed at (9222,42,9),(9222,42,10),(9222,42,11) and CHARGING (they take all 8880 RF/t before the core does). Place row piles from [9223,41,12] against the SOUTH FACE of the previous pile (loop.place), not on the ducts. 24 adv plating + ~4 basic plating + 13 Mg blocks in the normal chests. Still for 9 advanced: 18 basics (72 basic plating, 72 solenoids, 18 Mg blocks), + 16 basic plating for DU/elite.

- (tick ~3290470) The 3 advanced piles in the row are FULL (6.4M each = 19.2M). 7 TBU loaded at 3290450 (~21,000 ticks); last 64 thorium dust is in the separator, no more in stock: punch more with steel picks (8 % per hit).

- (tick ~3308900) Bank piles 4 and 5: advanced at (9222,42,12) and (9223, 41, 5), charging. Placing against a pile needs SNEAK (a plain click only shows its energy). (9222,42,13) cannot be reached. Normal chests: 9 basic piles, 16 adv plating, 48 basic plating, 21 solenoids; 3 more advanced only need 3 magnesium ingots (dust smelting in the NF furnaces). sched.refuel_nf() puts lava into unlit furnaces.

- (tick ~3309800) Bank status: row (9222,42,9),(9222,42,10) FULL advanced; (9222,42,11),(9222,42,12) and floor (9223,41,4),(9223,41,5) charging; 2 FULL advanced carried. 8 advanced in total. sched.put_pile(target,against,full=) places the emptiest/fullest carried pile, sched.piles() lists the charge. Separator: 64 uranium grit (U238 for DU plating). SULFUR for DU plating: granite in the rock crusher.

- (tick ~3329300) BANK FULL: 8 advanced piles = 51.2M RF: (9222,42,9..12), (9223,41,4), (9223,41,5) and 2 carried. 11 DU plating, 9 adv plating, ~32 basic plating, 21 solenoids in the normal chests. Core 3970 kK. Reactor switched OFF with 1 TBU left: NO THORIUM. NOW: punch ~180 thorium dust with steel picks (8 % per hit), separate it with the reactor ON (this heats the core at the same time). Then: 9th advanced pile, 3 DU piles (each 3 advanced + 4 DU plating + Mg + Cu), 5 more DU plating (20 sulfur), elite. sched.rc_io(('minecraft:stone',1)) runs granite through the rock crusher (~0.48 sulfur + 0.48 rhodochrosite each).

- (tick ~3366950) 3 DU PILES MADE (25.6M each, CONFIRMED; crafting keeps the charge: 51.2M of 76.8M in them). They go into the row (9222,42,9..11) to fill up. 4 DU plating left in the normal chests for the ELITE plating (still needs 16 crystal binder = 8 crafts, 16 boron ingot). Then elite pile = 3 DU + 4 elite plating + Mg + Cu. sched.refuel() makes TBU from the separator output and loads it (call every ~5000 ticks while thorium dust is in the separator).

- (tick ~3368050) NEW CHEMICAL REACTOR at [4102,43,4] (on the duct, placed against the rock crusher's north face; use from [4100,41,4]). Purpose: 7 more CaSO4 for 16 crystal binder -> 4 elite plating -> ELITE PILE. Electrolyser holds 4000 O2 (needs ~10,500), dissolver 322 mB fluorite water, 18 sulfur + 2 fluorite dust in stock.

## (tick ~3373900) CaSO4 supply running
- Electrolyser [4103,42,3]: 4 speed upgrades, all 13 water buckets in, H2 tank set to void_excess (it had filled up). D2 kept.
- Water spill came from pour_water clicking away from the working spot; pour_water now refuses unless I stand low at [4100,41,4]. Use sched.water/pour_water only.
- Melter placed at (4102,43,3) (sneak-click the DOWN face of (4102,44,3)), 7 sulfur loaded. Swap for the crystallizer (chest [4098,41,4]) after the sulfur is used.
- Rock crusher: 10 diorite -> fluorite. Manufactory: 1 obsidian -> 4 obsidian dust (770), 2 loaded. NF furnaces: 16 boron dust -> boron ingots (for elite plating).
- Next: fluorite+water in dissolver [4102,43,6]; SO2->SO3->H2SO4->CaSO4 solution in [4102,43,4]; crystallizer; binder; 4 elite plating; elite pile. sched.refuel() before ~3381500.

## (tick ~3381500) acid chain
- /work/acid.py: amounts/amt(machine,name), ferry(src,dst,name,n buckets), so2(goal). Chemical reactor [4102,43,4] has 4 speed upgrades.
- 7 CaSO4 wanted: 7000 SO2 -> SO3 (+3500 O2) -> H2SO4 (+7000 water) -> with fluorite water (4984 mB ready in the dissolver) -> CaSO4 solution -> crystallizer. Electrolyser had 8 water left at 3380047 = 4000 O2.
- Refuelled 3380316: 7 spare TBU + 42.8 %. Separator got the last 20 thorium dust; more needs steel-pick wall punching.
- Carried: 16 boron ingots, 8 obsidian dust, 12+ rhodochrosite.

## acid chain rule
- The chemical reactor stalls while output tank 2 still holds the PREVIOUS product. Before each next stage move ALL of it back to the input by bucket (this cost 5000 ticks at 3382237).
- Melter removed (carried), crystallizer now at (4102,43,3).

## (tick ~3401400) 4 ELITE PLATINGS DONE (carried)
- 8 CaSO4 -> 16 binder -> 4 elite plating. Next: 3 DU piles + 4 elite plating + Mg ingot + Cu ingot -> elite pile (102.4M RF).
- Fluid ducts (4101,43,4)+(4101,43,3) carry solution from the chemical reactor to the crystallizer: servo on the reactor side (placed from [4101,41,4] on face down, hit (0.9,0.3,0.5)), needs redstone: lever (4101,43,5) from [4100,41,4]. Keep it OFF except to move the solution (tank 3), with HF tank 2 cleared first (conf empty_tank 2).
- Crystallizer (4102,43,3) has 4 speed upgrades. 4 speed upgrades in the chemical reactor, 4 in the electrolyser.

## (tick ~3401800) ELITE PILE placed at (9222,42,9) (76.8M of 102.4M at placement; sides default in). Bank = 1 elite so far. DU piles are used up.

## (tick ~3409500) FOURTH DU-SIZED PILE for margin (bank then ~145M)
- Core was 3915 kK at 3401869 and cools ~0.26 kK/tick while piles take the power. Feed row basics + advanced hold ~17M besides the elite pile.
- Needs: 9 basic piles (36 basic plating, 36 Cu solenoid, 9 Mg block), 12+4 advanced plating, 4 DU plating, Mg + Cu ingots. In all 52 basic plating (had 28), 64 tough (had 31), 36 solenoids (had 7), 64 redstone.
- Smelting for it: 17 boron, 17 lithium, 69 copper, 24 lead, 52 Mg. 27 charcoal is in the blast furnace (for graphite, manufactory twice).
- Alloy furnace/manufactory are only visible from [4100,41,4] now (h.py + sched.py patched). Made a bronze pick (60 used).
- Fuel: 3 spare TBU + 16.2 % at 3402140; 64 thorium dust in the separator at 3402200, 64 more in the chests.

## (tick 3422520) FOURTH DU PILE placed at (9222,42,10) (empty at placement), elite at (9222,42,9)
- Bank when full: elite 102.4M + DU 25.6M + feed row ~17M. Manufactory has 4 speed upgrades now (1 speed upgrade slot = 2).
- Separator got its second 64 thorium dust at ~3418800. Next: let the bank fill, then heat the core alone to ~4300 kK, dump, magnets.

## (tick 3428760) BANK FULL (elite 102.4M + DU 25.6M, feed row ~17M more), core 3546 kK, +55 K/tick, heating alone
- Refuelled: 7 spare + 28.5 % (runs until ~3450600).
- Loss formula: K/tick = T*(0.0279+0.00456*ln T), T = the kK reading. 8880 RF/t: 3546 -> 4000 takes ~12,000 ticks.
- PLAN: wait for ~4000-4050 kK, then open the bank to the core (124M RF for 4000 -> 8000), keep the rest for the magnets (19,200 RF/t). A failed try costs only ~14,400 ticks of recharging, and the core stays hot.

## Pile side settings (item nbt energyConnections<side>, side 1 = up): 0 in, 1 out (expected), 3 none; clicks cycle, so read the nbt after mining
- Elite + DU pile are CARRIED, charged full, for the dump: place them directly under the core bottom (y44) with the top side = 1. Not in the row any more.

## (tick ~3441520) DUMP POSTPONED: the feed row holds 0 RF (it passes everything on to the core), so the bank is only 128M, not 145M
- Core 4031 kK. 8000 kK needs 123.2M RF from there; both piles peak at ~8150 kK and leave nothing for the magnets (19,200 RF/t).
- Elite (102.4M) + DU (25.6M) stay CARRIED, full, top side = out. Target spot (9225,43,8): sneak-click the east face of (9224,43,8) from [9226,41,8].
- NOW: build 2 more DU piles (+51.2M, for the magnets). Per DU pile: 52 basic plating, 36 Cu solenoid, 64 tough, 64 redstone, 85 Mg ingots, 16 sulfur, 16 U238, 4 Cu. Charging a pile loses nothing, heating the core leaks ~264 K/tick.
- Reactor: 10 spare TBU + 7.3 % at 3441396 (until ~3471600).

- (tick 3466142) sched.works(jobs,AQ,MQ,punch,limit) = furnaces + alloy + manufactory + punching side by side. For the 2 DU piles: 140 copper grit + 66 lead grit punched, tough alloy in progress. Still open: charcoal/graphite (104), 38 more lead, U238 (25), sulfur (31), ~56 Mg.

- (tick 3483295) Reactor had STOPPED: depleted fuel slot (slot 1 of the controller) was full at 64. Emptied; sched.refuel now clears it at 20+. It has 4 spare TBU + a full load = ~15,000 ticks. 39 thorium dust in the separator.
- Trashed ~510 Th230 nuggets and spare lapis; storage is tight, so clear junk before long punching runs (works() stops punching below 4 free slots).

- (tick ~3494000) Large room: climbing steps (6151,42,7),(6150,43,6),(6152,43,7) of treated wood REMOVED, they blocked the oak at h.TREES. Put them back before climbing to the miniaturization field.

(tick ~3526800) 3 ADVANCED piles charge in the max-room row (9222,42,9..11), take them with a pick from [9223,41,12]. Separator [4102,41,7] turns uranium grit (IE metal:14) into U238 + U235 nugget, else thorium dust. Tree in the normal room removed (use h.tree_farm only).
Extra DU pile no. 1: 3 of 4 DU platings made, 2 sulfur missing (granite -> rock crusher rc_io ~0.48 each). Then no. 2.

(tick 3536049) Extra DU pile no. 1 BUILT (19.2M) and put to charge in the max-room row at (9222,42,9) (placed from [9222, 41, 10], take it from [9223,41,12]); its side settings are still default (top must be set to out before use). Next: extra DU pile no. 2 (bill in the notes: 52 basic plating, 36 Cu solenoid, 64 tough, 64 redstone, 85 Mg, 16 S, 16 U238, 4 Cu). h.cobble with nuclearcraft:pickaxe_tough gives cobblestone (~37 ticks each) for granite. ~20 granite in the crusher.

(tick 3536247) Separator still had 19 thorium dust, so uranium grit was NOT loaded; 14 uranium grit are carried, load them when input slot 0 is empty (13 more U238 needed for DU pile no. 2). Refuel gave 3 spare TBU + 65 % at ~3535900: fuel ends ~3546800.

(tick 3546223) loop.nr_punch now knows the NICKEL pick (300 uses): 1 tin dust (nuclearcraft:dust:1) per hit -> tin ingot -> tin pick (lead grit). works() drops a tool when punching returns a text.

(tick 3563743) Tree farm: LC2 [6153,41,5] is unreachable (crucible heat block in front) -> q.fetch('minecraft:sapling',0,24) in the normal room BEFORE h.tree_farm. h.refuel_furnaces may leave the empty buckets in the furnaces: take slot 1 by hand, fill at the crucible (stand [6151,41,5]), transfer to slot 1.
DU pile no. 2 stock: sulfur 17, Mg 87, lead 77, copper, 37 Cu solenoids OK; still needed: 13 U238 (14 uranium grit in the separator since ~3559200), ~27 graphite (logs), 3 tough.

(tick 3588068) The reactor RAN DRY from ~3567900 (a works loop was longer than the fuel). RULE: cap every loop at the fuel end and refuel in it. Restart: the separator starts a run only with a nearly full 40000 RF buffer (one run without the reactor is possible); 9 Th = 1 TBU. Refuel result now (1, 0, '99.7 %', True).

(tick 3599288) Extra DU pile no. 2 BUILT (empty). Row slot (9222,42,9): pile 1 was ('nuclearcraft:voltaic_pile_du', '25600000/25600000'); swapped for the empty pile 2: True. Reach (9222,42,9) from [9222,41,10]. q.fetch(item,meta,n) takes the TOTAL to carry, not the missing amount.

/work/thor.py: `from thor import *`; thorium(ticks,picks) = punch + separator + refuel loop with fuel check; sep(item), steel(n), normal().

(tick 3603643) Carried piles (slot, count, top side = out, full): [(12, 3, True, True)] + 1 full elite pile (102.4M, top out). Charging row slot (9222,42,9) is empty, all reactor power heats the core: 2753.46 kK now, wait for ~4000 before placing the piles under it. Piles with equal nbt STACK in one slot: count with g.count, not by slots.

## IGNITION PLAN (tick 3617396)
Carried, all full: elite (top out) + DU no. 1 (top out) = for the core, place at (9225,43,8) by sneak-clicking the east face of (9224,43,8) from [9226,41,8]. DU no. 2 + 3 (down, east, south = out, rest in) = for the row at (9222,42,9) and (9222,42,10) from [9222,41,10]; do NOT place them early: duct (9223,42,7) touches basic (9223,42,8), which feeds the core.
Steps: 1) core to ~4000 kK on reactor power (thorium() loop); 2) dump elite, then DU 1, stop when > 8300 kK; 3) row: DU 2+3 at z9,z10, basics (9223,42,8),(9224,42,8) and advanced (9224,43,8) move to z11..13 with the same sides, ducts back at (9223,42,8),(9223,42,12); 4) gates (9220,46,13) (from [9222,47,12]) and (9223,43,8). Each duct contact carries ~1000 RF/t, magnets need 19,200 RF/t: ~20 contacts. Loss at 8000 kK is ~0.55 kK per tick, so prepare all that is possible before the dump.

(tick 3663591) thor.thorium() now throws away surplus boron, lithium, quartz, lapis, flint and gem_dust:8 (list DROP): a bag with < 4 free slots stops the punching and starved the reactor. For Q116 more boron/lithium is needed later: remove them from DROP then. Fuel now (0, 3, '77.7 %', True), core 4311.46 kK.

(tick 3664330) OUTER GATE (9220,46,13) PLACED (from [9222,47,12], hold duct, sneak-click east face of (9219,46,13) at hit [0.7,0.5,0.5]). New stair to the ring top: [9224,42,3],[9224,43,2],[9223,44,2],[9223,45,3],[9223,46,2],[9223,47,3],[9223,47,4],[9223,46,5] (duct: stand in its own cell),[9222,47,12]. Down: g.move([9224,41,4],max_drop=6). NEXT: row piles, dump, inner gate (9223,43,8).

## (tick 3667097) FIRST FULL IGNITION TRY FAILED: bank empty before all magnets ran
Core reached 8000 kK (elite 102.4M: 4275 -> 7679 kK) but the row ran dry; at most 63 of 96 magnets were active. FACT: the core takes RF only while below ~8003 kK (thermostat), so overheating is impossible and a pile under it lasts ~62 ticks per 1.28M there.
Row is now COMPLETE (12 contacts east/bottom chain): z4-8 basic, z9 DU, z10 ELITE (down,east,south out), z11,z12 basic, z13 advanced (down,east,west out), corner (9221,42,13) DU (down,west out). Carried: 1 DU (down,east,south,up out). Basics/advanced that fed the core are gone, core feed = pile against the core bottom: sneak-click down face of (9225,44,8) from [9226,41,8].
Gates now OPEN(cut): inner (9223,43,8); outer riser cut at [9219, 43, 13] (reach from [9220,41,12] in the west pocket, way in through z12: mine duct (9223,42,12) + pile (9222,42,12), stand [9223,41,12], [9221,41,12]). (9220,46,13) stays in.
NEXT: recharge the row (~170M, ~19,000 ticks, ~7 TBU), then swap elite <-> carried DU at z10, set the elite top to out on the floor (9227,41,6), dump, gates.

(tick 3668104) CORRECTION to the failed try: the bank was NOT used up. The chain pushes all energy to its END: the corner DU (9221,42,13) held a full 25.6M but has only 2 duct contacts, while z8-z10 were empty. The row fills from the end backwards (corner, z13, z12, z11, elite z10, z9 ...), so 0 RF in the visible piles does not mean a leak; the corner can only be read from the west pocket [9221,41,12]. For the next try EVERY row pile must be full before the gates close.

(tick 3698557) Row recharge: elite 102400000/102400000, z9 25600000/25600000, z8 1600000/1600000; core 1036.84 kK; refuel (0, 4, '13.6 %', True). Logs -> planks works at the table (1 log = 4).

(tick 3699497) MISTAKE: the row was full at ~3686000 but the thorium loop ran on to 3698500 with nowhere for the power to go; core cooled to 1037 kK (~4 TBU lost). RULE: stop charging as soon as z8 and z9 are full, then heat the core at once.
Core preheat feed: z8 -> basic (9223,42,8) -> basic (9224,42,8) (top out) -> DU (9224,43,8) (bottom in, top out) -> core bottom. The two basics were borrowed from row z11,z12; before ignition they go back there, and duct goes back to (9223,42,8). Bank in the row stays full (elite z10, DU z9, adv z13, DU corner). Core 1823.86 kK, net 2549 K/tick.

(tick 3726466) Core feed works: +0.18 kK/tick at 1900 kK; core 4001 kK now. place.py = place/look/side/setside/core helpers. 48 steel made (8 coke-loads used up, coke 0). Fuel 5 spare + 82 %.
NEXT at ~4250 kK: elite out of z10 (put the feed DU there), elite top=out, under the core as the dump pile; basics back to z11,z12; wait until the whole row is full again (~1500+ ticks), close gates (9223,42,8)+(9223,43,8) and (9219,43,13) at once.

(tick 3734269) Core left at 4155 kK, feed removed. Row complete again: z9 DU, z10 = former feed DU (down=in, so only its EAST contact works), z11,z12 basics, duct back at (9223,42,8). Inner gate (9223,43,8) and outer (9219,43,13) still open. The full ELITE (102.4M) is CARRIED. Row fills in ~4000 ticks.
PLAN: build 2 advanced piles (24 basic plating, 24 Cu solenoid, 54+2 Mg, 8 adv plating, 2 Cu) to stand in z9,z10; when all is full close both gates and check that 96 magnets run, then dump elite + the two DUs under the core.

(tick 3745367) MAGNET TEST with a full row: only ~75 of 96 active. CAUSE: number of pile->duct contacts (~18 x 1000 RF/t), not stored energy; a cold core also takes RF through the inner ducts. FIX BUILT: west sides z6-z11 = out into new ducts (9221,42,6..11) linked by (9221,41,9) to the floor net; duct (9223,42,12) is back. Now ~25 contacts. Both gates open again. Pocket way: mine z12 pile AND duct (9223,42,12), then [9223,41,12],[9221,41,12],[9220,41,z].
Core cooled to ~2100 kK. NEXT: 3 new basic piles as separate core feed (9223,42,8)->(9224,42,8)->(9224,43,8), preheat to ~4150 with the row full, then gates + dump (elite carried, then DUs of z9/z10).

(tick 3752265) 3 extra basic piles made; core feed rebuilt with them: F (9223,42,8) east out, L (9224,42,8) top out, D (9224,43,8) top out. The row keeps its own piles. Core 2040.11 kK. Tops must be set on the floor spot (9227,41,6) from [9226,41,8], they are above eye height in place. NEXT: preheat to ~4150 kK (~18000 ticks, ~6 TBU), meanwhile thorium + food.

(tick 3782602) Preheat: core 4123.23 kK; refuel (0, 3, '11.1 %', True). Food: h.go_room('small'); h.clickers(SPK,6000,2000) gave 29 wheat -> 9 bread. The elite (102.4M, full) is carried.

(tick 3784524) SECOND TRY stopped before the dump (elite still full, carried): again only ~75-78 of 96 magnets. MEASURED: the one duct grid takes ~17,700 RF/t in total (reactor 8880 + z9 8858) although z10-z13 stay full; more contacts did NOT help, so the earlier 'contacts' explanation was wrong. FIX PLANNED: second separate duct grid at y43 under the 24 y44 magnets of radius 3 (ring.sq(3)), WITHOUT (9222,43,8) (would touch the gate duct), fed by row piles with top=out (z6,7,9-12). Takes ~4,800 RF/t off the main grid. Gates open, core feed F,L,D back in place.

(status tick 6592; the tick counter RESTARTED from 0 near old tick 3792000, world intact) New chests in the maximum room: [[9229, 41, 12], [9229, 41, 10], [9229, 41, 5], [9229, 41, 3]] (stand 2 west of them). Normal-room chests are FULL: bank bulk here. RULE: check free slots >=6 before thorium(), a full bag silently ends the punching; fuel nearly ran out because of that.

(status tick 14297) SECOND DUCT NET BUILT: 17 ducts at y43: (9222,43,9..12),(9223..9228,43,12),(9228,43,11..6),(9227,43,6), under the y44 magnets, fed by the tops (out) of z9-z12. Works: ~1000 RF/t per pile top, all 18 magnets on it ran. GATE of net 2 = (9223,43,12), now CUT (reach from [9224,41,11]). (9223,42,12) must stay EMPTY (would join both nets).
IGNITION ORDER: outer gate (9219,43,13) via z12 gap, feed F,L,D out, duct (9223,42,8), inner gate (9223,43,8), net-2 gate, count 96 magnets, then elite at (9225,43,8). A mined row pile can drop on the POCKET side: check g.count after lifting.

CORRECTION to the last entry: z9 and z12 had dropped into the POCKET when mined. (9222,43,12) must be OUT to walk through the z12 gap (headroom), so net 2 has two open cells now: (9222,43,12) and (9223,43,12); put both in at ignition, (9222,43,12) after the outer gate is closed and z12 is back.

(status tick 25602) LEAK FOUND: the three net-2 ducts (9222,43,9..11) alone drew ~3000 RF/t from the pile tops and cooled the core; they are REMOVED now (they lie on the ground in the pocket, ~[9221,41,9..11]; collect when closing the outer gate). At ignition put in: (9219,43,13), (9223,42,8), (9223,43,8), (9222,43,9..12), (9223,43,12) = 8 ducts. Core +76 K/tick at 3380 kK with the feed alone.

(status tick 47914) *** FUSION IGNITED *** All 92 visible magnets ran with both nets closed. Elite 4053 -> 7459 kK in ~20 ticks, DU -> 8009, structure 'complete', running True, core then heats itself +50 kK/tick (10319 kK at 47914).
Then I DIED at [9226,41,8]: 'incinerated by plasma' (probably plasma escaped while magnets had lost power: row piles z9 AND z10 were out, z10 dropped in the pocket). Corpse with EVERYTHING is in the maximum room near [9226,41,8]. At that time: DU (empty) at (9225,43,8); z10 DU on the ground in the pocket; elite + 3 basics in the corpse. RULE: once ignited leave the room, never stand near the ring, keep the row complete.

(status tick 48222) PLASMA FLOOD in the maximum room: ~120 fluid_plasma blocks, also on the floor and on the ENTRY spot [9223.5,41,7.5]; stepping in for a moment cost 22 health (24 -> 1.5). Seen: 49 magnets active, 17 idle, both DU blocks still visible. DO NOT ENTER before the fission fuel is gone (~tick 54200) plus ~1300 ticks for the magnet buffers, i.e. not before ~55600, and only with FULL health and nothing carried but a PSD. Corpse with all gear (elite, tools, PSDs, food) waits there. 11 electrum picks (100 redstone each) from the Q142 claim are in the normal chests.
Entry test without entering: does the normal room still get power from the reactor (separator buffer rising)?

(status tick 51800) Died a second time, in the normal room: plasma sets you ON FIRE and the burning goes on after leaving (1.5 health was not enough). Second corpse near [4100,41,4] holds only a PSD. RULE: plasma contact = ~22 damage at once + fire afterwards; go in only when the plasma is gone.

(status tick 59700) Plasma was gone at 58933 (fission fuel ended ~54200, magnets drained). Corpse emptied, all gear recovered: elite (empty), 3 basic piles, tools, 5 PSDs. Small fires stay on the floor for ~600 ticks after a flood and can block the entry; they burn out alone.

## AFTER THE FIRST BURN (tick 60,341) - DAMAGE SURVEY
- Plasma flood destroyed (inspect says air): 27 magnets, 13 of 16 inner ducts, net-2 ducts (x9225-9228,43,12),(9228,43,11/10/7/6),(9227,43,6).
- Magnets gone: 9222,44,6/7/8; 9224,44,6; 9226,44,12; 9228,44,7/11/12; 9225,46,12; 9228,46,11; 9221,45,6/7/9/10; 9222,45,13; 9224,45,13; 9225,45,5; 9229,45,8/9/10; 9224,45,7; 9226,45,7/11; 9227,45,7/9/11; 9223,45,9.
- Not visible from the floor (state unknown, check from the ring top): 9222,46,11/12; 9223,46,12; 9221,45,11/12; 9223,45,11.
- Outer ducts, risers, gates, lownet, west ducts: all present. Row z9 + z10 EMPTY, one DU pile lost.
- No neutrons came out of the first burn. Fission reactor OFF without fuel -> first job = thorium (thor.thorium).
- NEXT: fuel -> materials for 27 magnets + ~25 ducts -> rebuild -> recharge -> ignite with a spare full DU, never take a row pile out while running.

- (tick ~71,760) REACTOR RESTARTED with 1 TBU. DEAD-START TRICK: separator without its 4 speed upgrades (slot 3) needs only 8000 RF per run (800 ticks) and starts from a small buffer; put the upgrades back when power flows.
- Both ring gates are OUT (inner 9223,43,8 and outer 9219,43,13; 2 ducts carried): with them in, the ring magnets eat all power and the separator starves. Put them back only for the ignition.
- Threw away 653 Th230 nuggets (thorium:2). Chests: 7 stacks of bonsai cuttings can go too.

- (tick ~83,460) Reactor steady: 1 spare TBU + 72 %. Tree farm needs the steel axe (chest [4098,42,6]) and saplings carried. 16 charcoal, 80 iron, 160 iron grit.
- RING REPAIR BILL for 27 magnets (each 4 Cu solenoid + 4 advanced plating): 216 copper + 108 iron; 432 redstone; 432 tough (108 steel, 108+ boron, 216 lithium; ~79 tough in stock); 108 basic plating (108 graphite + 108 lead). Charcoal: ~54 for steel + 108 for graphite. Plus ~25 ducts.

- (tick ~88,185) ELITE PILE now in row z9 (9222,42,9), charging (8.96M/102.4M). Placed from [9224,41,9] against (9222,42,8) south face, hit [.9,.9,1.0] (lower hits are hidden by the ducts). z10 still empty; z4-z8 full; z11-z13 and the DU under the core 0.
- SURPLUS RULE: normal room takes only 1000 RF/t of 8880; when the reactor buffer reads 6336000 full, put an empty pile in the row.

- (tick ~92,160) Elite in z9 at 42.7M of 102.4M: it can feed the normal room (1000 RF/t) for ~42,000 ticks if the reactor stops. 32 steel, 0 spare TBU, reactor 96 %. NOW: logs -> charcoal (graphite + steel) for the ring repair.

- (tick ~105,460) Elite 76.5M, 2 spare TBU + 35 %, 41 charcoal, 29 steel. Tree farm ~17 logs per 2,700 ticks. NOW: 20 charcoal -> steel, 21 -> graphite, iron picks punch redstone (42 %) for 108 advanced plating.

- (tick ~113,640) ELITE FULL (102.4M). STORAGE: bulk moved to the max-room chests (stand 2 west of each): [9229,41,10], [9229,41,5], [9229,41,3] hold ~1115 boron dust, ~679 lithium dust, ~209 quartz, 27 silver grit; [9229,41,12] has 20 Mg ingots, 32 planks, 2 wheat. Normal-room chests keep 256 boron + 256 lithium and have free slots again.
- A full bag stalls works(): start every loop with >=6 free slots; do not bank the apples (food).

- (tick ~120,940) FOOD FELL TO 4 (no bread/apples left) -> check food before every long loop, stop at <14 when nothing edible is carried. Reactor off, 0 TBU; elite bank feeds the normal room. 213 redstone + 80 tough carried.

- (tick ~127,780) Food 20, 4 bread carried. h.go_room('small'); h.clickers(SPK,6000,2000) gave 25 wheat = 8 bread in ~6,450 ticks. The only other food is 2 golden apples in [4098,41,4]: keep them for Q139.

- (tick ~137,590) 2 spare TBU + 45 %, elite FULL, food 19 + 4 bread. thor.thorium(1800) in a loop with 2 steel picks nets ~1 TBU per 2,500 ticks. NEXT: steel out of the blast furnace (40 iron loaded), plating for the magnets.

- thor.steel(n) BANKS leftover steel and planks: q.fetch steel after calling it. Refill furnace lava (lava_nf) before smelting jobs.

- (tick ~155334) First 32 basic plating turned into advanced plating (part:1) for the magnets (108 needed in all); stored in the normal chests with the rest of the tough + redstone. Reactor had run out of fuel; thorium loop started again.

- (tick ~162,580) 4 spare TBU + 18 % (~12,500 ticks), elite FULL. 32/108 advanced plating done. NOW: tree farm for charcoal (76 graphite + ~38 steel charcoal still needed), then copper/iron for 108 Cu solenoids.

- (tick ~177,420) 72 charcoal, 4 spare TBU + 24 %, elite FULL. Split: 32 charcoal + 64 iron -> blast furnace (64 steel, ~9,600 ticks), 40 -> graphite (manufactory twice). Iron grit (metal:18) smelts to iron for picks + solenoids.

- (tick ~187829) Harvested wheat again in the small room (food 20, 6 bread carried). Graphite and steel for the ring plating in progress (manufactory, blast furnace).

- (tick ~207873) 72 advanced plating should now be in stock (32 + 40), 36 more needed. 5 spare TBU. NEXT: 216 copper + 108 iron -> 108 Cu solenoids (bronze pick = copper grit 100 %: 3 bronze + 2 sticks, 325 uses), then 27 magnets + ~25 ducts.
- Clear the bag (poop, cuttings, slag, worn picks) before EVERY craft: "no room for the result" stopped crafting three times.

- (tick ~234281) Magnets: first batch crafted (18 planned) and stored in the normal chests; ~9 more need 36 advanced plating (graphite stored, steel in the blast furnace). Solenoids done.

- (tick ~262,940) ALL 27 REPLACEMENT MAGNETS CRAFTED (normal chests). 4 spare TBU, elite FULL, 61 tough, 86 redstone, 35 lead left. Missing: glass for ~25 ducts (gravel with iron hammer -> h.nr_crush -> sand -> furnace). NEXT: ducts, then rebuild the ring from the damage list.

- (tick ~269,200) Carried: 27 magnets + 38 ducts (bag 16 free). 1 spare TBU + 92 %, elite FULL. NOW: rebuild the ring with ring.auto from the damage list (order: inner magnets y45 and y44 first, then inner ducts, then net 2).

- (tick ~272,450) RING REPAIR: 20 of 27 magnets + all inner ducts + net 2 placed (17 ducts left). Still missing: 9223,45,9; 9222,44,6; 9221,45,6/9/10; 9225,46,12; 9228,46,11 -> need other stands (ring top, west pocket behind z12). Core cooled to 0.5 kK. Stairs + irradiator are intact.

- (tick ~276,120) NEW STAIR TO THE RING TOP (planks): [9224,42,3],[9225,43,3],[9226,44,3],[9227,45,3],[9228,46,3],[9228,46,4],[9228,46,5], then [9228,47,z] etc. The old west stair is blocked by (9223,46,3). Module /work/climb.py: click(item,target) tries all faces/hits from the current stand, go(st) walks or jumps.
- 25 of 27 magnets placed; missing 9221,45,9 and 9221,45,10 (place from the pocket [9220,41,z], z12 lifted). The 6 hidden magnets are intact (3 of y46 seen from the top).

- (tick ~276,430) RING COMPLETE AGAIN: all 96 magnets, inner ducts, net 2 placed; core says "E-magnets not Powered" (0 K, tanks: check). 17 - used ducts left in the bag. Gates (9223,43,8) + (9219,43,13) still OUT. NEXT: pile in z10, charge z10-z13 + corner DU + DU under the core, refuel, preheat, ignite.

- (tick ~290,030) ROW FULL: z4-z8, z10-z12 basic 1.6M each, z9 elite 102.4M, z13 advanced 6.4M. z10 must have south=out (set on the floor spot [9227,41,6] from [9226,41,8]); place z10 from [9224,41,10] against z9 south hit [.95,.95,1].
- PLAN: core is COLD (0 kK). Stockpile ~10-12 TBU with the reactor OFF (lever), piles feed the normal room; then run it non-stop to preheat to ~4,150 kK, dump elite + DU, ignite.

- (tick ~290,740) OUT OF STEEL PICKS (h.clickers(SPK) in the small room wears them too). Bank full, reactor off. Making steel: iron + charcoal in the blast furnace, tree farm for more charcoal. Keep >=12 steel in reserve.

- (tick ~319,570) 7 TBU in the controller (6 + 1), reactor kept OFF. 50 steel + 71 iron in the normal chests. Module /work/stock.py: gather(ticks) = punch thorium + stockpile fuel with the reactor off; stock_fuel(). Target ~12 TBU before the preheat (time constant of the core ~15,000 ticks).

- (tick ~333,030) 13 TBU in the controller (12 + 1), reactor OFF. Elite down to 34M (it fed the normal room). NEXT: preheat feed z8 -> F(9223,42,8) -> L(9224,42,8) -> D(9224,43,8) -> core bottom, reactor ON, keep gathering fuel meanwhile.

- (tick ~338,200) PREHEAT FEED BUILT, reactor ON: F (9223,42,8) east out, L (9224,42,8) top out, D (9224,43,8) top+east out, DU (9225,43,8) west+up IN (charges from D; keep the item, set up=out on the floor spot before a dump). Gates OUT. Duct (9223,42,8) carried. Loop: thor.thorium(ticks).

- (tick ~348,520) Elite z9 full. DU moved from the core into row z10 (placed from [9224,41,10] on z9 south, hit [.95,.9,1]) to charge; (9225,43,8) is EMPTY now. The old z10 basic lies lost under the row at (9222,41,10). Core 788 kK, +175/tick.

- (tick ~354,200) Elite z9 + DU z10 FULL, 13 spare TBU, reactor ON, core 1147 kK heating with full power. Tree farm gave 47 logs -> charcoal/planks.

- (tick ~362,300) h.bf_io works only from the LARGE room: h.enter_large() first. Loaded 48 iron + 24 charcoal (150 ticks per steel). Core 2184 kK.

- (tick ~368,900) LEAK FOUND: tops (up=out) of z9/z11/z12 fed net 2 through ducts (9222,43,9..11) -> ~7 magnets x 200 RF/t. Those ducts are LIFTED (carried). BEFORE IGNITION put (9222,43,9),(9222,43,10),(9222,43,11) back against the underside of magnets (9222,44,z) from [9224,41,z].

- (tick ~378,500) Core 3527 kK (+57/tick), bank full, 13 spare TBU, 78 steel in the chests. Food 13 -> wheat run in the small room, then ignition preparations.

- (tick ~385,800) Core 3899 kK; waiting for >=4000. STOP PLAN for a burn: all fuel must not run (13 runs x 900 ticks); after ~3 runs set g.configure(core,'empty_tank',1) (Li7) so the current run ends cleanly while magnets still have power. Then gates out, recharge; the core stays hot (time constant ~15,000 ticks) for more burns.
- IDEA: with a hot core make TRITIUM by H 1000 + Li6 144 -> 1000 T (350 ticks), 8 runs for the 8 lamps; neutrons (~60 mB) only for the glowstone.

- (tick ~395,750) Core 4157 kK, 10 spare TBU, 1 spare basic pile carried. IGNITION STARTED: z12 lifted -> pocket (drops, corner DU) -> swap elite z9 + DU z10 against basics (north in, south+east out) -> feed F/L/D out -> gates.

## IGNITION v3 (written tick ~400,900)
- First try of this cycle aborted: 2,900 ticks were lost on failed clicks for the inner gate, core fell 4100 -> 3250. Nothing broke. Exact clicks are now in /work/ignite.py (never scan many click angles while the core cools!).
- NOW: elite (102.4M) + DU (25.6M) CARRIED, full. z9 + z10 = basics (north in, south+east out). z11 EMPTY: its pile is the feed pile F (west/up/south set to in). z12 back, corner DU full, all gates + net-2 ducts OUT (19 ducts carried). Feed F/L/D running, core 3086 kK. Reheat to >= 4100 kK.
- ORDER NEXT TIME: lift z12 -> pocket_in -> outer() -> pocket_out -> z12 back -> lift D, L, F -> F: up+south out on the floor -> z11(F) -> low() -> inner() -> net2() -> wait until magnets active (<=200 ticks) -> under(elite), 20 ticks, lift, under(DU with up=out!) -> leave at once.

- (tick ~416,700) Core 3960 kK, elite + DU (up=out now) carried and full, 9 spare TBU. One more loop, then IGNITION v3.

## IGNITION v4 (written tick ~424,200)
- v3 stopped before the dump, nothing lost: net 2 (24 magnets at y44) flickered. Causes: (1) forgot ducts (9222,43,12) + (9223,43,12) -> ignite.gate2(); (2) stand-ins z9/z10 were empty with top=in, so net 2 had no charged tops.
- NEW LAYOUT: z10 = DU 25.6M PERMANENT (up/south/east/down out), it stays in the row during the burn. Corner (9221,42,13) is EMPTY now. z9, z11, z12 basics, z13 advanced. CARRIED for the dump: elite 102.4M (up=out) + DU 25.6M (up=out). Feed F/L/D running. Gates + 5 net-2 ducts OUT (18 ducts carried).
- ORDER (all in /work/ignite.py): lift z12, pocket_in, outer, pocket_out, z12 back, lift D L F, low, inner, net2, gate2, wait for magnets, under(elite), lift, under(DU), leave.
- TODO before that: z9 top=out (prep), maybe a pile in the corner. Want core >= 4,100 kK.

- (tick ~439964) z9 (top=out) placed with the DU in z10 by ([9224, 41, 9], [9222, 42, 10], 'north', 0.99, 0.97). Core ~4,060 kK, ready for IGNITION v4.

- v4 result (tick ~440,900): all but ~4 magnets steady ((9223/9224,44,6),(9226/9227,45,11)): ~1000 RF/t short at the END of the inner net. NOT dumped. FIX v5: the 6.4M advanced pile (old z13; west=out, east=in, up=in) goes to (9224,43,8) touching the inner gate as booster, after D is lifted. Piles mined at z12/z13 can drop into the pocket: fetch them while the feed heats, never during ignition.

- (tick ~452,000) Reheat: core 3917 kK, z9 + z10 full, 9 spare TBU. Carried: elite, DU (up=out), advanced booster (west out, east in). Wheat run, then IGNITION v5.

- v5 (tick ~459,300): booster at the gate did not help (stayed ~full); piles DIRECTLY UNDER magnets do: advanced at (9224,43,6) (up/east/west out) + basics L (9223,43,6), D (9225,43,6), F (9226,43,6), all up=out, placed against the magnet undersides from [9224..9226,41,8]. Only (9226/9227,45,11) flickered after that. Core fell to 3795 kK -> not dumped, elite + DU still full and carried.
- NEXT: craft 3 more basics so the feed F/L/D and the direct piles are separate sets; reheat to >= 4,100.

- v5 full scan: ~16 of 52 visible magnets short, mostly OUTER net (x9229) -> corner + z13 must hold charged piles (the chain refills them from the z10 DU). z13 advanced is back (up out). NOW crafting 3 basics: corner (down+west out, east in) + 2 for direct feed under magnets (9224/9225,44,6). Count ALL magnets from 8 stands before a dump, not only 26. Feed F/L/D is running, gates out, core ~3370 kK.

- (tick ~473,600) Row z4-z13 complete, corner (9221,42,13) = basic (west out, charging). 2 spare basics (all sides in) carried for direct feed under magnets. Core 3627 kK, only 4 spare TBU -> thorium first. Planks used up -> tree farm.

- (tick ~483550) Core 3999.65 kK, bank {4: '0', 5: '0', 6: '7880', 7: '7880', 9: '1600000', 10: '25600000', 11: '1600000', 12: '1600000', 13: '6400000'}. NEXT: ignition v6 = v4 order + 2 spare basics under (9224/9225,44,6), FULL magnet scan before the dump.

## WHY v4-v6 FAILED (tick ~486,100) - the burn that worked had TWO charged DU piles in z9 AND z10
- z9 as DU/elite supplies ~8,900 RF/t to the main net; now z9 is an empty basic and the z10 DU alone adds only ~5,400 -> total ~14,300 of 19,200 RF/t, ~15 of 52 visible magnets stay idle for ever. Extra contacts / boosters do not replace it.
- DECISION: craft ONE MORE DU PILE, permanent in z9 (down/east/south/up out). Needs 3 advanced (9 basics + 12 adv plating + 3 Mg + 3 Cu) + 4 DU plating + Mg + Cu = 52 basic plating, 36 Cu solenoid, 64 tough, 64 redstone, 85 Mg, 16 sulfur, 16 U238. 2 spare basics are carried already. Core feed runs meanwhile, 6 spare TBU.

- (tick ~492,500) 5,000 ticks of heating LOST: feed pile F had east=in (feed() had taken a spare basic). Fixed; feed() now requires east=out. ALWAYS check core() a few hundred ticks after rebuilding the feed: it must rise. 17 U238 are done in the separator, 40 charcoal dust (769) carried -> graphite next.

## tick ~516409: DU pile for z9 in progress: 2 advanced piles made, adv plating 16 made (4 for 3rd advanced, 4 for DU plating), 16 sulfur + 18 U238 in chests. Core dropped 3955->3080 kK only because the reactor ran OUT OF FUEL: stock >=3 TBU before long side jobs. core()/refuel() leave me in the max room: normal() after them.

- WARNING: h.trash((item,meta)) destroys ALL matching stacks, not one. At tick ~519,300 I trashed all 5 PSDs this way. Never trash PSDs; always keep >=2. New one: g.quest_check(142); g.quest_claim(142) (every 3,600 ticks).
- Mining needs >=6 free slots: works() with keep=4 silently skips punching when the bag is full, then the reactor starves.

- (tick ~537124) NEW DU PILE crafted (from 3 advanced; charge of the ingredients is kept) and meant for z9, sides east/south/up out. Fuel now self-sustaining with thor.thorium(2000,1) loops and >=6 free slots. NEXT: let z9 charge full, stock >=2 TBU, core >=4,000 kK, then ignition sequence.

## IGNITION v7 (tick ~558,600-561,900), code in /work/burn.py (close / wait / dump / abort)
- close() works in 376 ticks, every step True. NOT powered after ~1,900 ticks: 24-33 of 96 magnets idle, all on the MAIN net (z5, z11, z13 rows + x9229), magnets there sit at ~16k RF (switch-on point), net-2 magnets hold 30-96k. z10 stayed full, z9 fell 25.6 -> 9.1M. Not dumped; elite + spare DU still full.
- CAUSE: each pile side gives only ~1,000 RF/t into a duct. Main net short by ~4,000 RF/t -> needs MORE OPEN SIDES touching main-net ducts, not more stored energy: down=out on z9, east+down on z11, down on z12, down on z13. down can only be set at a raised spot, e.g. (9225,43,8).

- (tick ~562,320) CHECKED: z11 and z12 basics ALREADY have down/east/south/up out, so they were not the missing contacts. Still to check: z13 (down/east), z9 new DU has down=in (swap with the carried DU, which has down=out). z11 and z12 are lifted and carried right now: put back z11 then z12.

- (tick ~562547) z11+z12 put back; z9 = the DU with down=out (swap), the new DU (down=in, ~9M) is carried and must be recharged before a dump. OLD NOTE SAYS MORE CONTACTS DID NOT HELP BEFORE, so the 1,000 RF/t-per-side theory is unproven: TEST = reactor on, burn.close(), count idle magnets with a scan, no dump needed (core heat does not matter for the test).

- (tick ~567,160) Recovered the DU pile that had dropped on the duct UNDER z9 (at [9222.5,41.7,9.1]). After every lift() of a row pile CHECK bag(); if it is missing: lift ducts (9223,42,9) and (9223,41,9), stand at [9223,41,9], pick_up(3), put the ducts back (41 first). Drops vanish after 6,000 ticks. Reactor was OFF for lack of fuel -> thorium first, then the ring test.

- RING TEST (tick ~577,650-579,790), z9 = DU with down=out: z9 gives a constant 7,683 RF/t (was 5,960 with down=in), z10-z13 stay full, idle magnets 19-22 of 96 (was 24-33), constant over 2,100 ticks. Total ~16,560 of 19,200 RF/t. So one more open side DOES help; need ~3 more contacts on the MAIN net. Candidates: west faces of z9-z11 with ducts at (9221,42,z), z13 down, corner (9221,42,13) down.

- (tick ~581,000) FOUND: main-net ducts (9221,42,6..11) touch the WEST faces of the row, but the west sides of z9-z11 are "in" (no supply, and a pile that is not full takes power back). Setting west=out on z9, z10, z11 on the floor spot, one at a time. Then repeat the ring test.

- RING TEST 2 (tick ~585,400-586,960, /work/ringtest.py) with west=out on z9-z11: row gives 11,219 RF/t (was 7,683), idle 7-14 of 96 (was ~20). Total ~20,100 >= 19,200. Rest that stays idle: inner ring (9224/9226,45,7), (9226/9227,45,11), (9227,45,9). NEXT TRY: carried DU (up/south/east out) at (9225,43,11) under inner duct (9225,44,11), also touches net-2 duct (9225,43,12).

- RING TEST 3 (tick ~587,040-588,470): booster DU at (9225,43,11) (place against duct (9225,44,11) from below) gives a constant 2,000 RF/t into the inner ring + net 2. The idle count rose only because the REACTOR RAN OUT OF FUEL during the test (-8,880 RF/t). Expected with reactor on: row ~11,200-12,300 + booster 2,000 + reactor 8,880 = ~22-23k vs 19,200 needed.
- PLAN v8: >=5 spare TBU, z9 + z10 + booster DU full, core >= 4,100 kK -> close(), booster in, wait, dump elite + the other DU. The booster must be OUT while the ring is open (it drains into the magnets).

- (tick ~610993) Fuel 2 spare + 54 %, core ~3,180 kK rising. DECISION: the dump needs elite (102.4M) + a FULL DU, so the booster at (9225,43,11) must be ANOTHER pile -> craft 1 advanced (6.4M, 2,000 RF/t for ~3,200 ticks): 3 basics + 4 adv plating + Mg + Cu = 16 graphite, 16 lead, 24 Cu + 12 Fe, 28 Mg, 16 tough, 16 redstone.
- The spare DU (down=in, west=in, 4.4M) goes into z9 to charge; when full swap back to the DU with down+west out (carried meanwhile). Low stock: 18 steel, 8 charcoal, 37 planks -> tree farm for logs/charcoal.

- (tick ~633472) BOOSTER PILE CRAFTED: 1 advanced (6.4M), carried, must still be charged and get up/south/east=out. Row z9 (down+west out) + z10 full, spare DU 25.6M + elite 102.4M full and carried. Reactor OFF for lack of fuel -> thorium until >=5 spare TBU, then heat the core to >=4,100 kK. 16 iron in the blast furnace.

- (tick ~653728) ALL PILES CHARGED: row z9 (DU, down+west out) + z10 25.6M, z11, z12, z13 full; carried full: booster advanced 6.4M (up/south/east out), spare DU 25.6M, elite 102.4M. 15 ducts carried. /work/swap.py: swap9(old,item,slot) + clean().
- IGNITION v8 = burn.close() -> booster: place(VA,[([9225,44,11],'down'),([9225,43,12],'north')], stands [9224,41,11],[9225,41,9],[9226,41,8]) -> burn.wait() -> burn.dump(). Conditions: core >= 4,100 kK, reactor ON with >= 1 spare TBU, health 24, food >= 18, >= 6 free slots, 2 PSDs.

- IGNITION v8 (tick ~693,600-695,000): with west=out on z9-z11 and the advanced booster at (9225,43,11) only 6 of 96 magnets stayed idle, all INNER ring: (9223,45,10),(9224/9226,45,7),(9226/9227,45,11),(9227,45,9). Core fell to 3,829 kK -> not dumped, elite + spare DU still full. close() stopped once at 'lift F' because the pile dropped: pick_up(3) from [9224,41,8], then go on with low, inner, net2, gate2. Then tested the spare DU as 2nd booster at (9225,43,7), result in the next note.

- RESULT with 2nd booster (spare DU at (9225,43,7), 1,000 RF/t): supply ~23,100 RF/t vs 19,200 needed, but STILL 4-7 idle, always the inner ring ((9223,45,10),(9224/9226,45,7),(9226/9227,45,11),(9227,45,9)). So total power is enough; the DISTRIBUTION is the problem: each inner duct (y44, r2) feeds an inner y45 magnet AND a y44 magnet that is still filling (256k each), and the shared main net stays nearly empty.
- FIX TO TEST on a cold core (reactor ON, no dump): a) line of basics F/L/D at (9224..9226,43,7), all up+east=out, fed at the west end by a charged pile -> 3 direct contacts into the inner ring; b) if not enough: leave the inner gate (9223,43,8) OUT so the inner ring is its own small net fed only by boosters. Never dump unless the structure reads powered >= 6 samples.
- Reactor OFF for lack of fuel at tick ~697,300 -> thorium to >= 4 spare TBU before the tests.

- *** ONE CAUSE, NOT THE ONLY ONE (ring test 4 still had 6-14 idle after the repair) (tick ~735,540): inner duct (9226,44,11) was MISSING (only air) -> magnet (9226,45,11) had no feed and the inner ring was cut there. Extra boosters could not help. Duct placed again: True. ALWAYS check ring.INNER/OUTER/RISER/LOWNET for missing ducts before an ignition (loop with g.look from 7 stands).
- NEXT: thorium >= 2 spare TBU, z9 + z10 full, booster charged -> ring test; if POWERED on a cold core: heat to >= 4,100 kK and ignite v9.

- RING TEST 4 (tick ~765,000-768,130) with the inner duct repaired, NO boosters: row 11,219 RF/t + reactor 8,880, still 6-14 idle (always (9226,45,7),(9227,45,9),(9227,45,11)). Repair alone is not enough -> repeat the booster test with the whole ring: elite at (9225,43,11), DU + basics D, L at (9224..9226,43,7).

- RING TEST 5 (tick ~768,130-770,860), whole ring, elite at (9225,43,11) giving ~1,700-2,000 RF/t: still 7-11 idle, always (9223,45,10),(9224,45,7),(9225,45,5),(9226,45,7). z9 was already empty, so supply was only ~19k; not a clean test.
- MODEL: magnets sit at ~15k of 256k RF and absorb everything; a duct passes about (net energy / number of ducts), ~150-175 RF/t on the shared net, but an inner magnet needs 200 and its duct also feeds a y44 magnet. More total power only helps slowly (~20M RF to fill all magnets).
- NEXT TEST (all piles full first): inner gate (9223,43,8) stays OUT, inner ring = own 16-duct net fed by >= 5 pile contacts: elite (9224,43,7) -> D (9225,43,7) -> L (9226,43,7), and DU (9225,43,11) + F (9226,43,11, needs up=out). Expected ~300 RF/t per inner duct. Do NOT add ducts at y46 r2: they would touch the core top and feed power into the core.

- (tick ~785,000) Ring OPEN, feed in, core 1,232 kK and rising. Row z9-z13 full. Carried: elite 97.3M, spare DU 0 and advanced 0 -> being charged through z9 with swap.swap9 while running thorium. After that: isolated inner-ring test (inner gate out).

- (tick ~796,500) Booster click that works at z11: stand [9224,41,11], against [9225,44,11] face down, hit [.4,.3,.4], sneak. Loss formula checked on a cooling core (feed out): error only ~30 RF/t, so RF/t into the core = (change + loss(T))/0.0326.
- SUSPECTED LEAK (being measured): fusion_dummy_side blocks accept RF and the inner y44 ducts touch 12 of them. Fix if confirmed: Crescent Hammer (3 iron + 1 tin, table) to disconnect the duct sides that face the core.

- (tick ~797,900) LEAK MEASURED: DU booster 2,000 RF/t into the isolated inner ring (gate out) -> ~165-294 RF/t (about 250) go into the core, inner magnets on 0-7 of 16. Leak is real but small. Crescent Hammer crafted and carried (thermalfoundation:wrench); trying it on the 12 duct arms facing the core (hit the arm, no sneak).

- (tick ~799,600) LEAK CLOSED: all 12 inner duct arms facing the core disconnected with the Crescent Hammer (one click per arm, list in /work/hammered.json; a 2nd click reconnects). Booster test after it: 0 RF/t into the core (was ~250). A duct that is mined and placed again needs a new click. place() now also tries hit [.4,.3,.4] for face down.
- NEXT: ring test 6 = burn.close() with z9 (DU down/west out) + z10 full, spare DU at (9225,43,11), elite at (9224,43,7) + D (9225,43,7) + L (9226,43,7).

- *** RING TEST 6 (tick ~802,770-805,241): ALL 96 MAGNETS POWERED, structure 'complete' for 4 samples in a row. *** What it took: 12 duct arms facing the core disconnected (Crescent Hammer), z9 (down/west out) + z10 full, reactor on, elite at (9224,43,7) with D (9225,43,7) and L (9226,43,7). z11 booster was NOT needed (not placed). About 1,700 ticks from the end of close() to powered; z9 used ~11 RF/t x1000 all the time (25.6M gone in ~2,400 ticks), then z10 takes over. Core fell 2,976 -> 2,712 kK until powered.
- IGNITION v9: same set-up with the core >= 4,200 kK; close(), elite+D+L at z7, burn.wait(); then lift L, D and the ELITE from z7 (magnets hold 256k each, net keeps running) and dump elite + a full DU under the core. Elite must still hold ~100M: better use another pile (DU/advanced) as the z7 booster so that the elite stays full.

- (tick ~817,900) Elite 102.4M + spare DU (down/west in) 25.6M full and CARRIED. z9 = row DU (down/west out) charging, z10 full. Ring open, feed in, core ~2,300 kK. Food 11, no bread -> wheat run (small room clickers), then thorium until >= 3 spare TBU and core >= 4,200 kK, then ignition v9 with the spare DU / advanced as z7 booster (NOT the elite).

- (tick ~826,200) Lesson: thorium() rounds do nothing when steel is out (round takes ~390 ticks, 'craft pickaxe_steel ... lack steel'). Check pick uses and steel before a loop; keep iron + charcoal in the blast furnace.

- (tick ~864,300) /work/heat.py: heat.run(target_kK, spare, rounds) = safe loop (thorium + bag cleaning + eating + wheat run); 12 rounds took the core from 1,431 to 3,875 kK with 4 spare TBU, z9 + z10 full, elite 102.4M + spare DU 25.6M + advanced 6.4M full and carried.
- PLAN v9: heat to >= 4,150 kK -> burn.close() -> advanced at (9224,43,7) + D (9225,43,7) + L (9226,43,7) as inner booster, spare DU at (9225,43,11) -> burn.wait(floor 3,830) -> lift the spare DU -> burn.dump() (elite, then DU: ~125M RF = ~+4,180 kK). Not powered or colder than 3,830 -> no dump, burn.abort().

- (tick ~873,900) IGNITION v9 STARTED with core 4,151 kK. Loaded: 2856 mB B11 + 1856 mB Li7 + 144+144 (~13 runs, power only for ~4). AFTER IGNITION: leave the room, come back for short looks, and during run 3 (<= 2,600 ticks) g.configure([9225,44,9],"empty_tank",1) so that it ends while the magnets still have power.

- v9: core reached 3,840 kK after ~1,350 ticks without all magnets powered (z11 DU click was refused); waited on to 3,770: too cold 3769, idle [(9224, 45, 7)], row {9: 8063097, 10: 25600000, 11: 1593000, 12: 1597000, 13: 6400000}. No dump, elite + spare DU still full.

- (tick ~875,750) v9 NOT DUMPED: structure became 'complete' only at 3,735 kK (~1,450 ticks after close(); one magnet flickering), elite + 1 DU give ~+4,260 kK -> 7,960, just short of 8,000. Everything intact, elite + spare DU still full.
- PLAN v10 (bigger dump, so time is no longer critical): put the ADVANCED pile into z10 and carry BOTH DUs (spare + the z10 one) + elite = ~153M RF = ~+5,100 kK -> dump works from ~3,050 kK. z10 was never used in v9 (stayed 25.6M). z7 booster = one of the DUs (loses ~6M). Put the z11 booster in BEFORE close() (the click is refused when the ring is closed). Wait until powered >= 10 samples in a row, dump elite, DU, DU. Right after ignition empty Li7 (tank 1): 1 run = 900 ticks = 20 mB neutrons; row then holds only ~20M.
- Steel is out: iron from constantan pick (275 iron grit per pick); 75 nickel grit in stock, copper grit from the bronze pick.

- (tick ~894,460) Reactor on, 2 spare TBU + 75 %, core 2,329 kK rising, z9 + z10 full. 2 constantan picks + 20 constantan ingots (iron source), ~20 iron carried, charcoal OUT -> tree farm (large room, steel axe, 24 saplings) -> charcoal -> steel -> picks. swap.clean() no longer trashes saplings.

- (tick ~904086) Furnaces need lava_nf() before every smelting job (100 smelts per bucket). 10 iron in the blast furnace since ~901,400. Constantan ingots, iron and planks banked in the normal room.

- (tick ~925,100) v10 SET UP: z9 = DU (down/west out) 25.6M, z10 = ADVANCED (west out) 6.4M, z11-z13 full. CARRIED FULL: elite 102.4M + 2 DUs (one with down/west in, one with down/west out). 9 ducts, 2 PSDs, hammer. Core 3,578 kK. Heating to ~3,900 kK with >= 3 spare TBU, then v10: DU (down=in) at (9225,43,11) BEFORE burn.close(); after close D + L are free for z7; wait until 'complete' >= 10 samples; dump elite, DU, DU (works from ~3,250 kK); empty Li7 (tank 1) at once so that only one run (900 ticks) burns.
- ringtest.row() now enters the maximum room itself; heat.run() is READY when core, spare TBU and z9 are full.

- (tick ~934,000) IGNITION v10 STARTED, core 3,961 kK.

- v10 result: not closed at tick 934362

- v10 result: ('complete', False, 7631.07) at tick 936499

- (tick ~936,500) v10 RESULT: all magnets powered for >= 10 samples (at 3,459 kK, ~1,750 ticks after close), elite dump +3,386 -> 6,845, full DU +830 -> 7,675, the z7 booster DU was EMPTY (gave nothing) -> stopped at 7,631 kK, NOT ignited, nothing damaged. The row (~22M left) was not dumped on purpose: the magnets need it after ignition.
- PLAN v11 (no new piles needed): z7 booster = ADVANCED pile (worked in v9), a basic in z10 instead (z10 was hardly used), BOTH DUs stay full for the dump: ~3,700 + 3,386 + 830 + 800 = ~8,700 kK. Start >= 4,150 kK. The z11 click is always refused with D in place or the ring closed: leave z11 out.
- lift F can drop the pile to the floor near [9223,41,8]: pick it up before going on (feed() needs F, L and D).

- (tick ~938,000) Ring open, feed in (F was recovered), core 7,112 kK and cooling, nothing damaged. RECHARGE ORDER through z9: elite (0) -> DU (down/west in, 16.9M) -> row DU (0, down/west out, stays in z9). ~165M RF = ~18,500 ticks. Then craft 1 BASIC pile (4 basic plating, 4 Cu solenoid, 9 Mg ingots) for z10 so that the z10 ADVANCED becomes the z7 booster, then heat to >= 4,150 kK. Exactly 8 ducts carried = needed for closing; 2-5 more lie in the west pocket.

- (tick ~960,300) Elite 102.4M full and carried. z9 = DU charging (15M), 2 more DUs carried EMPTY (3 DUs in all). Reactor ran out of fuel at ~960,000 -> thorium first. 16 charcoal carried, iron out -> constantan pick for iron grit, smelt, blast furnace.

- (tick ~984,200) ALL PILES FULL: elite 102.4M + 2 DUs carried, 3rd DU in z9, z10 advanced, z11-z13 full. 33 steel, 3 spare TBU, core 2,473 kK. NOW: basic pile for z10 (4 basic plating, 4 Cu solenoid, 9 Mg ingots), then the z10 advanced = z7 booster, heat to >= 4,150 kK, v11.

- (tick ~997,300) Basic pile crafted; z10 = BASIC (west/up/east/south out), the z10 ADVANCED (west/up/south/east out, 6.4M full) is carried = z7 booster for v11. Piles lifted from z10 with a full bag drop to [9222,41,10]: take the duct (9223,42,10) out, step to [9223,41,10]. heat.run() now needs >= 6 free slots at the start of a round (a full bag refuses the TBU craft and stops the reactor).

- (tick ~1,005,000) v11 READY EXCEPT HEAT: carried full = elite 102.4M, 2 DUs, advanced 6.4M (z7 booster); row z9 DU, z10-z12 basics, z13 advanced all full; 9 ducts. Core 3,376 kK -> heat.run(4150,3,...).

- (tick ~1027236) IGNITION v11 STARTED (/work/ign.py).

- v11 result: ('dumped', ('complete', False, 7778.66)) at tick 1029757

- v11: elite -> 7,025 kK, DU 1 -> 7,814, "DU 2" was the EMPTY DU again (hold by item takes the first slot; fixed in ign.give: fullest pile by slot). Then the full DU was placed by slot: ('E-magnets not Powered', False, 8072.69) at tick 1029962

- (tick ~1031509) v11 summary: first moment of fusion (running True at 8,088 kK), but magnets flickered: advanced z7 booster empty and z9 nearly empty (1.3M) -> run stopped at once; ring opened again on purpose. Li7 tank emptied, 144+144 mB still loaded (= exactly 1 run). THE HEAT RECIPE WORKS (4,178 kK start; elite + 2 DUs with ~14M left over). MISSING = MAGNET ENDURANCE: needs a DU at z7 (not the 6.4M advanced) and a DU in z10 as well -> build 2 more DU piles (5 in all) before v12.

- (tick ~1,038,300) CHARGING: elite in z9 (47.7M). Carried: 3 DUs (1.6M, 0, 15.2M), advanced 0. BUILDING DU #4 (3 advanced: the carried one + 2 new; 4 DU plating; Mg ingot; copper). Needs in all: 36 basic plating (36 graphite + 36 lead), 24 Cu solenoid (48 Cu + 24 Fe), 56 Mg ingots, 48 tough, 48 redstone, 16 sulfur, 16 U238. Stock then: 17 tough, 13 ferroboron, 960 Mg dust, 59 redstone incl. blocks, 32 Cu, 47 Fe, 11 lead, 2 U238, 490 uranium grit, 16 steel. Use: v12 with a DU as z7 booster; a 5th DU for z10 is better still.

- (tick ~1092046) Normal chests were full: trashed 576 boron + 192 lithium dust there to make room. Pile parts banked: ~26 graphite, 43 tough, 61 Mg ingots, 28 lead + 36 copper grit. Elite + 2 DUs full/carried, z9 = 3rd DU charging.

## tick 1,102,819: building DU #4
- Elite + all 3 DUs FULL (one DU sits in z9), row full, ring open. swap.rotate() now exists (swaps the next empty DU into z9).
- 4 new basic piles carried (0 RF). Banked: 10 basic plating, 3 solenoids, 32 Mg ingots. Still needed for DU #4: 2 basics more
  (8 plating, 8 solenoid = 5 more = 12 Cu+6 Fe, 18 Mg) , 8 adv plating (10 tough/40 redstone... 32 tough + 32 redstone + 8 basic), 4 DU plating (4 adv, 16 S, 16 U238), 
  so ~10 more graphite (tree farm), 14 U238 (separator), 16 sulfur (granite->rock crusher).
- v12 plan: DU (by slot) as z7 booster in ign.go instead of the advanced pile; elite + 2 DU in the dump.

- (tick ~1165825) COPPER RAN OUT. Stone picks (3 cobble + 2 sticks, 131 uses, cobble from h.enter_large(); h.cobble) punch ~56% iron, 11% copper/lead/... grit; use 9 copper + 3 tin -> 12 bronze (alloy kiln, large room) -> bronze picks (325 copper grit each). 20 basic plating banked for DU #4.

- (tick ~1193140) DU #4: 6 new basic piles carried (0 RF); 9 bronze banked (3 more bronze picks), bronze pick in use, 39 copper ingots, 12 basic plating, 14 Mg ingots. NEXT: 12 advanced plating (48 tough: 43 in stock; 48 redstone: 14 + 5 blocks), 2 advanced piles, 4 DU plating (16 S, 16 U238).

- (tick ~1212950) 10 of 12 advanced plating made (banked), 3 tough + 19 redstone left; Th230 nuggets (thorium:2) trashed to free the normal chests (they were FULL). Still needed for DU #4: 5+ tough, 16 sulfur, 14 U238.

- (tick ~1213839) DU #4: basics crafted into advanced piles (carried VA count 3). Left: 4 DU plating (4 advanced plating: 2 in stock; 16 sulfur, 16 U238: 2 in stock), 1 Mg ingot, 1 copper. Bag space: chests are full, keep >=6 free slots.

- (tick ~1241105) 18 granite crushed for sulfur, 14 uranium grit separated for U238 (DU #4). z9 = ADVANCED pile charging (one of 3 for DU #4; charge is kept when crafting); the DU that was in z9 is carried and full. Cobble: h.enter_large(); h.cobble(n,tool=tough pick).

- (tick ~1263369) WARNING: works(..., trash=TR) DELETES boron/lithium dust: use trash=() when cooking alloys. rc_io needs free slots, otherwise the sulfur stays in the crusher. 8 of 16 sulfur, 16 U238 ready; 8 sulfur missing (18 more granite).

## tick ~1276314: DU #4 BUILT (4 DUs + elite)
- DU #4 (3.5M RF at the start) charges in z9; the other 3 DUs + the elite are full. swap.rotate() returns 'all full' when done.
- Spare tools/parts are in the max-room chests: [9229,41,5] (steel 19, bronze 9, constantan/iron/bronze/nickel/stone picks), [9229,41,3] (rhodochrosite, Mg/boron/lithium dust, wheat). [9229,41,3] has lots of free room.
- NEXT: heat the core to >=4180 kK with thorium rounds, ign.go with a DU (by slot) as z7 booster, 3+ spare TBU, health 24, >=6 free slots -> v12.

## tick ~1714526: SETBACK, ignition v12 did NOT run
- MY BUG: heat.eat(20) looped forever at food 20 and burned ~409,000 ticks. Core cold (0.3 kK), reactor out of fuel, whole row and the DU in z9 EMPTY. Fixed in heat.py (cap 19, max 12 tries).
- Still full and carried: elite 102.4M, 3 DUs. Plan: one DU into z9 to restart separator/reactor, core feed duct F (9223,42,8) taken out meanwhile (put it back with feed()), recharge row + DUs, then heat again and ign.go (already uses a DU booster).
- RULE: give risky programs a short timeout_s, and print/log progress before long steps.

- (tick ~1733703) Recovery: reactor running again, elite + 3 DUs full, last empty DU in z9 charging. Core feed is still OUT: pile F (basic, east=out) is carried; put it back at (9223,42,8) with place(VB,[([9222,42,8],"east")],[[9225,41,8],[9224,41,9]],slot=F) once all DUs are full, then heat to ~3,960+ and run ign.go.

- (tick ~1742371) Elite + all 4 DUs FULL again (one DU in z9). Pile F put back at (9223,42,8): core heating from cold. Steel ~22 and dusts in max-room chest [9229,41,3].

- (tick ~1784802) Core was 3,801 kK at tick 1,774,167 but fuel/picks ran out: restocking (tree farm, steel) before v12. Want: core >=3,960, 2+ spare TBU, 400+ pick uses, then ign.go.

- (tick ~1808002) IGNITION v12 started: core ~4,029 kK, 11 spare TBU, DU booster at z7, elite + 2 DUs for the dump.

- (tick ~1810510) v12 result: ('not powered', ('timeout', ('E-magnets not Powered', False, 3467.16)))

- (tick ~1811694) v12: first try not powered because z9 held DU #4 with ALL SIDES IN (new piles never discharge; z9 needs south=out: check state in g.inspect before closing the ring). Swapped z9; result: not steady

- (tick ~1812204) v12 second try (late, cutoff 3,125 kK): not tried

- (tick ~1812682) v12 third try (all 96 magnets on, core ~3,080, z13 advanced as extra dump): ('complete', False, 7417.72)

- (tick ~1812874) v12 last dump (DU by CHARGE, not by down=out: the earlier sort reused the empty DU): ('complete', False, 7332.12)

- (tick ~1813265) DUMP PILES NEED UP=OUT (the pile sits UNDER the core), set it with prep(slot,{"up":"out"},item) BEFORE the ring is closed. v12 result: ('complete', False, 7137.59)

- (tick ~1814723) v12 FAILED at 7,417 kK (peak) - not ignited, ring opened on purpose. Lessons: (1) check the sides of every pile BEFORE closing (z9 south=out, dump piles up=out); (2) choose dump piles by charge first; (3) close at >=4,150 kK so the ring completes above 3,400.

- (tick ~1816005) SIDE CLICKS on piles need BOTH hands empty: a bucket in the OFF-HAND (inventory slot 40) blocks every sneak-click. Bank it first. Test after removing it: still refused. New piles start with all sides IN: always prep them (up/south/east out) right after crafting. z12+z13 are back in the row.

- (tick ~1816457) Off-hand slot: empty it with g.transfer(<window slot of section offhand>), not slot 40. Side clicks with both hands empty: WORK.

- (tick ~1822167) RECHARGING for v13: elite in z9 (check row), then swap.rotate() for the DUs. 9 spare TBU. Before closing the ring: every dump pile up=out, z9 south=out, off-hand EMPTY, dump by charge.

- (tick ~1847906) recharge status: VD [(25590000, '1', '1'), (25600000, '1', '1')], VE [(102400000, '1')]

- (tick ~1865155) ALL PILES FULL (elite + 4 DUs, sides checked: 3 DUs carried with up/south/east out, 1 in z9). Heating the core to >=4,150 for v13. v13 plan: ign.go (DU booster), then dump elite + 2 DUs picked by CHARGE with up=out.

- (tick ~1878081) v13 result: preflight failed

- (tick ~1878154) IGNITION v13 started: core 4210.84 kK, all checks passed.

- (tick ~1882772) v13 result: ('not powered', ('timeout', ('E-magnets not Powered', False, 3170.66)))

- (tick ~1884114) v13 failed for lack of ENERGY: z9 DU + z10-12 basics empty after ~2,300 ticks, 27 of 96 magnets still idle, z7 DU 9.5M left. Ring opened again. DECISION: 5th DU pile for z10 (use z13 advanced + 2 new advanced), then v14 with z9 DU, z10 DU, z7 DU, dump elite + 2 DU.

- (tick ~1884648) Core feed pile F (basic, east=out) lifted and carried: row recharges only. Put it back with place(VB,[([9222,42,8],"east")],[[9225,41,8],[9224,41,9]],slot=F).

- (tick ~1900236) 5th DU: parts being crafted (carried: new basics, plating, solenoids, 17 U238). Reactor OUT OF FUEL since ~1,889,000: thorium round next (separator runs from the z9 DU). 3 DUs + elite carried full, z9 = DU ~9M.

- (tick ~1925306) Feed pile F (basic, east=out) PARKED in max chest [9229,41,3]. 2 new advanced piles for the 5th DU; missing sulfur for the DU plating (granite in the rock crusher).

- (tick ~1932970) 5 DU PILES NOW. Row: z9 = new DU (charging), z10 = DU 25.6M (all out, north in), z11-z13 basics. Carried: elite + 3 DUs full. Ducts carried 6 (8 needed to close: craft more = 6 redstone + 2 lead + glass -> 6). NEXT: feed pile F back from max chest [9229,41,3], heat to >=4,150, ign.go -> v14.

- (tick ~1935487) Feed F back in, core heating from ~0.7 MK. Row z9+z10 DU full, elite + 3 DUs carried full. Need 2 more ducts (6 carried, 8 to close), then heat.run(4200,3) and ign.go(3150) = v14.

- (tick ~1965390) heating for v14: ducts carried 12, picks 425 uses, bread 0.

- (tick ~1985418) heating for v14: core 4251.53 kK, bread 3, picks 125 uses.

- (tick ~1985690) IGNITION v14 started: core 4253.09 kK, z9+z10 DU, all checks passed.

- (tick ~1990496) v14 result: ('not powered', ('timeout', ('E-magnets not Powered', False, 3188.49)))

- (tick ~1992168) v14 not powered at first: a STRAY DUCT stood at (9224,43,7), so the z7 DU booster was refused (check that spot is air before closing). After placing it: ('too cold', ('E-magnets not Powered', False, 2849.46)), idle 2, core 2816.2 kK.

- (tick ~1993677) Ring OPEN, feed in, core ~2.8 GK, elite + 2 DUs still full, z9/z10/z7-DU empty -> recharge. PLAN v15: heat to >=4,200; ign.pre() while the feed is still in (outer + net 2 fill from z9/z10); wait ~2,000 ticks; swap a FULL DU into z9; ign.fin(); when complete dump elite + 1 DU.

- (tick ~2007506) h.bf_io burns COKE by default: for charcoal always pass fuel="minecraft:coal",fmeta=1. Reactor had run dry; thorium result (0, 2, '53.6 %', True).

- (tick ~2018761) recharging + heating for v15 (see PLAN v15), picks 1200 uses, bread 0.

- (tick ~2050156) heating for v15: READY, core 4201.42 kK, bread 2, picks 400 uses, ducts 12.

- (tick ~2050336) IGNITION v15 started: core 4203.82 kK; step 1 = ign.pre() with the feed still in.

- (tick ~2055781) v15 result: fin True, steady ('too cold', ('E-magnets not Powered', False, 3049.69)), after dump None

- (tick ~2059326) v15 not powered: supply ~18.8k RF/t (row contacts + z7) < 19.2k. TEST with a DU as 2nd booster at (9225,43,11): ('timeout', ('E-magnets not Powered', False, 2434.49))

- (tick ~2060633) v15 failed: supply only ~18.4k RF/t; every pile-duct contact passes 1,000 RF/t, 4 OUTER magnets stay idle. FIX for v16: SIDE BOOSTER at (9224,42,6) (advanced, west+north+south out) with basics at (9224,42,5) and (9224,42,7) (west out) against the lownet ducts (9223,42,5..7) = +3,000 RF/t. A duct at (9225,43,11) bridges inner net and net 2: keep it. Ring open, elite + 2 DUs full, z9/z10/z7-DU empty.

- (tick ~2071418) side booster parts crafted: VA 0, spare VB 5 (all sides IN: prep them). Steel cooking in the blast furnace.

- (tick ~2101496) Side booster (1 VA empty, 2 VB empty, sides unset) + tin/bronze/constantan picks parked in max chest [9229,41,3]. A FULL BAG blocks pick and TBU crafting: keep >=6 free.

- (tick ~2118896) The tough pickaxe (h.hmine/lift need it) wore out and was replaced: keep a spare (3 tough + 2 sticks).

- (tick ~2128307) Side booster ready and CARRIED: VA 6.4M (west/north/south out) for (9224,42,6), 2 VB 1.6M (west out) for (9224,42,5) and (9224,42,7). Heating for v16.

- (tick ~2156473) heating for v16: READY, core 4214.13 kK. ign.side_in()/side_out() place/lift the side booster. PLAN v16: side_in -> pre -> wait ~600 -> fin -> dump elite + 2 DU when complete.

- (tick ~2156631) IGNITION v16 started: core 4216.12 kK.

- (tick ~2158379) v16 result: closing ('z7', 'refused: that point of the block is not in sight or out of reach'), steady ('no', None), after dump None

- (tick ~2159696) v16 ring COMPLETE at 3685.09 kK, dumping.

- (tick ~2161100) v16: z7 DU True, steady (True, ('complete', False, 3685.09)), after dump ('complete', True, 9838.87). ign.fin() leaves a stray duct at (9224,43,7): inner() makes it.

- (tick ~2161100) *** v16 IGNITED AND RAN COMPLETE *** core 48,982 kK after 900 ticks, 20 mB neutrons in the core (2 tanks x 10), 2856 mB B11 left, Li7 empty, ring intact, no plasma. While core >8000 kK a new fuel load only needs all magnets powered.

- (tick ~2161700) DIED in the max room while REOPENING the ring after the v16 burn (core 47,900 kK, structure complete, not running): (9222,43,10..11) were already air. Items are in a corpse near [9224,41,10]. Cause still to be found (plasma/fire?).

- RULE (cause of the death at ~2161957): the plasma tube stays filled while the core is >8,000 kK, ALSO WHEN NO FUEL IS RUNNING. NEVER open the ring or take a row pile out while the core is hot: keep all 96 magnets powered until it is <8,000 kK, or be OUT of the room (normal room) when the row runs dry, and re-enter only ~3,000 ticks later with 24 health. Better: keep loading fuel in one closed session.

- (tick ~2165491) looked into the max room 3,500 ticks after the flood: 140 plasma blocks, also on the entry spot; 52 magnets still active, 27 idle, corpse is there. Cost 22 health. DO NOT enter again until the fission fuel has run out AND the magnet buffers are empty (last time: gone ~4,700 ticks after the fuel ended). Sign from outside: the normal-room machines get no more RF (melter at (4101,42,6) stops charging). Melter there: 22 lithium dust loaded, bucket the molten lithium into the centrifuge [4101,42,5]. HELPER RULE: go in only with 24 health.

- (tick ~2190350) Plasma gone (fission fuel ended ~2173000). Corpse emptied, all gear back. Core 5,906 kK, still holds 20 mB neutrons + 2856 mB B11. Ring incomplete: survey next. Row empty, fission reactor out of fuel. Centrifuge now 2464 mB Li7 + 1488 mB Li6, melter (4101,42,6) 592 mB Li.

- (tick ~2190700) DAMAGE after v16 (list in /work/damage.json): 25 magnets, ducts (9223,42,12),(9223,44,7/11),(9224..9226,44,11),(9226,44,7),(9227,44,7..11) and the stair plank (9228,45,4) are gone. Irradiator (9225,47,8) still stands. FIRST: use the 20 mB neutrons -> 1000 mB glowstone = Q126.

- (tick ~2192100) SERVO on the fluiduct (9225,47,9) needs a redstone signal: LEVER at (9224,47,9) (click from [9225,47,10]). It pulls HELIUM first and clogs the pipe: empty core tanks 2 and 3 (configure empty_tank) BEFORE switching it on.

- Servo on (9225,47,9): stand [9225, 47, 10], face south, hit [0.32, 0.05, 0.7].

- Pile nuclearcraft:voltaic_pile_basic placed at [9224, 47, 8] (side east out) to power the irradiator for the 2nd glowstone cycle; take it back afterwards.

- (tick ~2194197) Q126 state completed, 156 quests completed. Glowstone bucket: keep it for the duct_32:2 (200 mB each).

- (tick ~2194200) PLAN: 1) take back the pile (9224,47,8); 2) thorium -> TBU -> reactor on; 3) cheap side quests (124 snowball etc.); 4) rebuild 25 magnets + 11 ducts; 5) next burn in ONE closed session with enough Li7 (2464 mB) and Li6 (1488 mB) for tritium, and leave the room while it runs.

- (tick ~2195025) DU pile (20.5M RF) placed at [([9222, 41, 3], 'voltaic_pile_du')] against the tunnel duct (9222,41,4): it powers the NORMAL ROOM while the fission reactor has no fuel. Take it back when the reactor runs.

- (tick ~2195147) restarting the fission reactor: thorium rounds, last refuel result None, pick uses 600.

- (tick ~2195225) GLOWSTONE BUCKET + buckets, iron hammer, steel axe banked in the normal-room chests.

- (tick ~2197135) thorium rounds: last refuel result refused: 4102 41 7 is not in sight from where you stand; nuclearcraft:melter_idle at 4101 42 6 is in front of it, pick uses 500.

- (tick ~2207644) melter removed from (4101,42,6) (it hides the separator). Thorium rounds: refuel result (0, 0, '93.9 %', True), pick uses 400.

- (tick ~2207662) reactor runs on thorium again (0 spare TBU). NEXT: 25 magnets + 11 ducts for the ring. NEXT BURN PLAN (one closed session, then stay out): tank 0 hydrogen + tank 1 Li6 = 8 runs x 350 ticks -> 8000 T, plus one Li7+B11 run for 20 mB neutrons -> 1000 mB glowstone. The outputs in the core survive a plasma flood.

- (tick ~2208183) Chest [4102,41,2] is reachable from [4103,42,2] (hidden from [4100,41,4]): silver grit/seeds trashed, piles (elite, 2 DU, 2 VB) + glowstone bucket stored there.

- (tick ~2226286) Tree farm for charcoal: 138 logs, 79 saplings carried, food 20. NEXT: smelt to charcoal, ~50 -> steel (blast furnace), ~100 -> graphite for 100 basic plating.

- (tick ~2238667) logs -> charcoal: 129 charcoal carried, 0 logs left in bag.

- (tick ~2253948) 46 iron + 23 charcoal loaded in the blast furnace; charcoal -> graphite in the manufactory (coal dust 769 first, then dust:8); stone picks punch iron grit.

- (tick ~2255439) Core 131 kK (cold). Outer gate duct (9219,43,13): lift result above; it had drained the whole row and the normal room had no power (manufactory stopped). Chests purged of 22 junk stacks.

- (tick ~2275142) outer gate OUT, row charges ~7,900 RF/t. graphite carried 82, iron 226.

- (tick ~2275412) 5 spare TBU, 82 graphite, blast furnace loaded [('minecraft:iron_ingot', 64), ('minecraft:coal', 37), (None, None), (None, None)], steel carried 46. NOW: iron picks -> redstone (400 needed), tin picks -> lead grit (100), bronze picks -> copper grit (200).

- (tick ~2285574) punched redstone/lead: {"('immersiveengineering:metal', 0)": 60, "('immersiveengineering:metal', 2)": 71}

- (tick ~2300358) food had fallen to 9 during a 10,000-tick punch round: wheat run, bread 15, food 20. Carry >=10 bread before long punching.

- (tick ~2308880) thorium rounds after the wheat run: refuel (0, 3, '52.7 %', True), bread 14.

- (tick ~2331759) redstone + tough alloy for the magnets in progress (ferroboron, then tough); see stock.

- (tick ~2350695) chests purged again (32 stacks; caps: lead/gold/nickel grit 64, quartz 192, Mg dust 640). Stock: tough 140, redstone ~330. Reactor refuel: (1, 3, '49.0 %', True)

- (tick ~2372261) plating batch crafted (basic, advanced, Cu solenoids) from graphite/lead/tough/copper; 2nd tough batch run.

- (tick ~2384653) advanced plating 82/100 for 25 magnets; solenoids + copper see stock. Still needed: 18 adv plating (18 basic, 72 tough, 72 redstone), charcoal for graphite + steel from the tree farm.

- (tick ~2412190) 82/100 adv plating + 101 solenoids banked for 25 magnets. Second tree farm -> 113 charcoal carried: 18 -> graphite, rest -> steel.

- (tick ~2430790) 50 iron in the blast furnace, 24 charcoal -> graphite, refuel (1, 3, '21.6 %', True).

- (tick ~2438619) magnets crafted for the ring repair: 0 carried (25 needed). NEXT: ducts (glass + lead + redstone), then place the missing magnets (list in summary/damage.json).

- (tick ~2443393) MAGNETS for the ring repair: 25 carried (25 needed). 7 ducts carried, 11+ missing in the ring. NEXT: ducts, then place from /work/damage.json.

- (tick ~2446449) 25 magnets + 7 ducts carried for the ring repair.

- (tick ~2449819) RING REPAIR first pass: 0 magnets and 8 ducts still carried. Not placed: []

- (tick ~2450267) RING COMPLETE AGAIN: 96/96 magnets, all inner/outer/low-net ducts (gates (9223,42,8),(9223,42,12),(9219,43,13) + net 2 left out). Core arms of the replaced inner ducts clicked with the Crescent Hammer: [(9226, 44, 7), (9224, 44, 11), (9225, 44, 11), (9226, 44, 11), (9227, 44, 8), (9227, 44, 9), (9227, 44, 10)] (check with the leak test before ignition).

- (tick ~2482958) after the ring repair: bread 8, refuel (1, 2, '57.7 %', True). NEXT: more fuel, charge the empty elite + DUs (chest [4102,41,2] from [4103,42,2]) through z9, feed F/L/D in, heat the core to >=4,150 kK.

- (tick ~2483689) elite (0 RF) put into z9 to charge; the full DU from z9 is carried with the other DUs. When the elite is full: swap.rotate() for the DUs.

- (tick ~2498671) charging through z9: row {9: 25600000, 10: 25600000, 11: 1600000, 12: 1600000, 13: 1600000}, refuel (1, 3, '32.4 %', True), bread 7.

- (tick ~2498851) elite 102.4M + 2 DU (25.6M) FULL and carried, z9 DU + z10 DU full. Core feed F/L/D attempted (see next entry).

- (tick ~2499690) F pile was gone: the side-booster basic (9224,42,7) was taken and set to east=out as F. Put a basic (west out) back at (9224,42,7) before ignition. Feed state: see the core temperature.

- (tick ~2537790) heating with feed F/L/D: core 4122, refuel (1, 5, '31.7 %', True), end: bag full ([(('nuclearcraft:dust', 6), 2), (('nuclearcraft:dust', 7), 23), (('minecraft:quartz', 0), 5), (('minecraft:dye', 4), 11)], 4).

- (tick ~2538356) NEW BURN PLAN (v17): fuel = B11 (2856 mB already in the core) + 2000 mB Li7, 20 mB neutrons per 900-tick run; >=5 runs. Tritium comes from the IRRADIATOR (144 Li6 + 10 n -> 1000 T; 1632 mB Li6 in the centrifuge), glowstone too. No hydrogen load needed. Side booster (9224,42,5/6/7) is EMPTY: charge it first; (9224,42,6) needs north=out.

- (tick ~2544389) normal-feed DU (9222,41,3) taken back; VA + VB of the side booster + this DU charged through z9 (see bag). Normal room now runs from the reactor port only.

- (tick ~2571514) heating for v17: HOT, core 4224, refuel (0, 5, '3.3 %', True). Elite, 2 DU, VA (w/n/s out), VB (w out) are FULL and banked in the normal chests; 2 Li7 buckets carried.

- (tick ~2575740) v17 preparation: Li7 pour into core tank 1 tried, tanks ['2712 mB Molten Boron-11 of 32000 mB', '1856 mB Molten Lithium-7 of 32000 mB', 'empty of 32000 mB', 'empty of 32000 mB', 'empty of 32000 mB', 'empty of 32000 mB', '144 mB Molten Boron-11 of 32000 mB', '144 mB Molten Lithium-7 of 32000 mB']; ducts 20 carried.

- (tick ~2575837) IGNITION v17 started: core 4277.21 kK, Li7 + B11 loaded.

- (tick ~2577465) v17 result: ('complete', True, 10062.57)

- (tick ~2580013) v17 burn watched from inside, left because: row low. Core tanks: ['2424 mB Molten Boron-11 of 32000 mB', '1568 mB Molten Lithium-7 of 32000 mB', '4000 mB Helium Gas of 32000 mB', '4000 mB Helium Gas of 32000 mB', '20 mB Neutron Fluid of 32000 mB', '20 mB Neutron Fluid of 32000 mB', '144 mB Molten Boron-11 of 32000 mB', '144 mB Molten Lithium-7 of 32000 mB']. Do NOT open the ring or enter while >8000 kK without power; check g.look(12) for plasma first.

- (tick ~2580705) v17: extra DU on top of the row False; left the room: row almost empty. Neutron tanks [].

- *** (tick ~2580705) v17 IGNITED, >=40 mB neutrons in the core (2 tanks), core >141,000 kK, row empty at ~2581005 -> PLASMA FLOOD EXPECTED. DO NOT ENTER THE MAX ROOM: no refuel(), core(), ringtest, heat.run, thor.thorium (it calls refuel). 4 spare TBU inside = up to ~12,000 ticks of fission. First look only with 24 health, not before tick ~2596705. PLAN after: irradiator: 40 mB n -> Li6 -> tritium / redstone -> glowstone. DU placing on row basics failed (stand [9224,41,4], up=in on z5 pile (9222,42,5)): try stand [9223,41,3] next time.

- (tick ~2608565) waiting out the plasma: 118 logs, 14 bread carried.

- *** (tick ~2608897) v17 RESULT: 70+70 = 140 mB NEUTRONS in the core (tanks 4,5), helium 14000 x2 (tanks 2,3), B11 1704, Li7 848. Plasma GONE, room safe to enter, core ~48,000 kK and falling ~3,700 per tick, ring broken (magnets/ducts missing, survey pending). ENOUGH neutrons for Q116 (92-100). NEXT: empty helium tanks 2,3 -> irradiator: Li6 -> tritium, redstone -> glowstone.

- (tick ~2609256) stair to the ring top repaired with planks (steps (9226,43,3),(9227,44,3),(9228,45,4)). Neutron transfer tried: irradiator tanks ['140 mB Neutron Fluid of 16000 mB', 'empty of 16000 mB', 'empty of 16000 mB', '200 mB Molten Potassium Hydroxide of 16000 mB'], core tanks ['1704 mB Molten Boron-11 of 32000 mB', '848 mB Molten Lithium-7 of 32000 mB', 'empty of 32000 mB', 'empty of 32000 mB', 'empty of 32000 mB', 'empty of 32000 mB', '144 mB Molten Boron-11 of 32000 mB', '144 mB Molten Lithium-7 of 32000 mB'].

- *** (tick ~2609256) ALL 140 mB NEUTRONS ARE IN THE IRRADIATOR (9225,47,8) (16000 RF buffer = one 800-tick run). Helium tanks emptied, pipe lever OFF. NEXT: Li6 bucket(s) into the irradiator (8 runs of 144 Li6 + 10 n -> 8000 mB T; B10 also works), then molten redstone 1000 + 10 n -> 500 glowstone. Needs power: reactor is OUT OF FUEL.

- (tick ~2609516) Li6 bucket poured into the irradiator: tanks ['140 mB Neutron Fluid of 16000 mB', '1000 mB Molten Lithium-6 of 16000 mB', 'empty of 16000 mB', '200 mB Molten Potassium Hydroxide of 16000 mB'], energy 16000/16000.

- (tick ~2615131) irradiator: KOH in output tank 3 blocks the tritium recipe (helium goes there) -> empty tank 3 first. Now tanks ['130 mB Neutron Fluid of 16000 mB', '856 mB Molten Lithium-6 of 16000 mB', '1000 mB Tritium of 16000 mB', '1000 mB Helium Gas of 16000 mB'], energy 0/16000.

- *** (tick ~2615152) FIRST TRITIUM RUN DONE: irradiator has 1000 mB T, 1000 He, 856 Li6, 130 mB n, 0 RF. BLOCKED BY POWER: reactor out of fuel, thorium separator [4102,41,7] at 0/40000 RF with 15 thorium dust in it; 4 Th232 + 14 thorium dust in stock (9 Th232 = 1 TBU). Need a little RF for the separator to restart.

- (tick ~2615614) DU (6.4M RF, was partly charged) placed at (9222,41,3) against the tunnel duct: feeds the normal room while the reactor has no fuel. The FULL DU (25.6M) and the empty elite are kept.

- (tick ~2622563) FULL DU (25.6M) now at (9222,41,3) feeding the normal room; separator runs WITHOUT its 4 speed upgrades (carried) until the reactor is on.

- (tick ~2629295) REACTOR REFUELLED after the dead start: True. Next: thorium rounds to build a fuel stock, then the irradiator runs.

- *** (tick ~2631055) 48 leftover ring magnets were eating all power (9,600 RF/t). Gate ducts (9223,42,8),(9223,42,12),(9219,43,13) lifted to cut the ring off (see lift results; put back before the next ignition / core feed).

- (tick ~2634832) ring cut off: normal room has full power again; thorium rounds running. NEXT: stock >=3 TBU, then power for the irradiator (duct (9225,47,5-7) hangs on the OUTER ring, which is now cut off - needs its own feed) for the remaining 7 tritium runs + glowstone.

- (tick ~2635393) DU pile placed next to the irradiator at (9226,47,8), west=out only: result True. Irradiator now tanks ['80 mB Neutron Fluid of 16000 mB', '136 mB Molten Lithium-6 of 16000 mB', '6000 mB Tritium of 16000 mB', '6000 mB Helium Gas of 16000 mB'], energy 16000/16000. Li6 in it is enough for 5 more tritium runs (800 ticks each).

- *** (tick ~2635414) TRITIUM: irradiator holds 6000 of 8000 mB T, 80 mB neutrons, 136 Li6 left. Charged DU (17.5M) at (9226,47,8) powers it (west=out). NEXT: 2 more T runs need 288 Li6 -> centrifuge has 632 Li6, needs 1000 for a bucket (368 more = 8 centrifuge runs = 1152 mB molten lithium, 104 there). Then molten redstone -> glowstone (KOH goes to tank 3: helium must be emptied first, and KOH before tritium).

- (tick ~2636098) melter at (4101,42,6) with lithium dust (hides the separator: remove it afterwards) for 2 buckets of molten lithium -> centrifuge.

- (tick ~2639706) lithium: 2 buckets poured into the centrifuge; Li6 there now 1016 mB. Melter still at (4101,42,6).

- *** (tick ~2641664) irradiator after the last tritium runs: ['60 mB Neutron Fluid of 16000 mB', '848 mB Molten Lithium-6 of 16000 mB', '8000 mB Tritium of 16000 mB', '8000 mB Helium Gas of 16000 mB']. Redstone is melting in (4101,42,6) for glowstone. fluid.draw takes the first tank with >=1000 mB (Li7 before Li6!): check the bucket name.

- *** (tick ~2642173) TRITIUM READY: 8 buckets drawn from the irradiator, left inside ['60 mB Neutron Fluid of 16000 mB', 'empty of 16000 mB', 'empty of 16000 mB', '8000 mB Helium Gas of 16000 mB'].

- *** (tick ~2642688) glowstone: first molten-redstone bucket poured into the irradiator (1000 redstone + 10 n -> 500 glowstone, 800 ticks); second bucket melting at (4101,42,6). Filled buckets (8 tritium, 2 Li7) in the normal chests: {('forge:bucketfilled', 0): 4}; still carried: ['Tritium Bucket', 'Molten Lithium-7 Bucket', 'Tritium Bucket', 'Tritium Bucket', 'Tritium Bucket', 'Tritium Bucket', 'Molten Lithium-7 Bucket', 'Tritium Bucket', 'Tritium Bucket'].

- (tick ~2642688) reactor OUT OF FUEL again (18 depleted). 6 Th232 carried. The melter at (4101,42,6) hides the separator: take it out before thorium rounds. Chests full.

- (tick ~2643699) junk purged (silver grit, poop, flint, Th230, wheat seeds); filled buckets still carried: 7.

- (tick ~2644137) melter removed from (4101,42,6); molten redstone bucket for the 2nd glowstone run carried: ['Tritium Bucket', 'Molten Lithium-7 Bucket', 'Destabilized Redstone Bucket', 'Tritium Bucket', 'Tritium Bucket', 'Molten Lithium-7 Bucket', 'Tritium Bucket', 'Tritium Bucket'].

- *** (tick ~2644600) irradiator after the 2nd redstone bucket: ['50 mB Neutron Fluid of 16000 mB', '1000 mB Destabilized Redstone of 16000 mB', '500 mB Energized Glowstone of 16000 mB', '100 mB Molten Potassium Hydroxide of 16000 mB'].

- *** (tick ~2647739) GLOWSTONE: 2nd bucket drawn from the irradiator (with the one in chest [4102,41,2] = 2000 mB, 1600 needed for Q116). Irradiator keeps ~40 mB neutrons. All fluids for Q116 are made: 8 tritium + 2 glowstone buckets (some in the chests, some carried).

- (tick ~2647739) side quests: Q184 (12 thermoelectric generators in a tiny machine) and Q224 (wool on the walls) are checkboxes - tick them only after really building them. Looking at Q124/165/153/225/210 (one item each).

- *** (tick ~2648262) Glacial Precipitator at (4101,42,6) (hides the separator): 4 snowballs per 500 mB water; water with h.spring(n). 0 snowballs carried. Q124: unlocked.

- *** (tick ~2648457) Glacial Precipitator at (4101,42,6) (hides the separator): 4 snowballs per 500 mB water. WATER: from [4099,41,5] hold a bucket and right_click([4098,41,8],face="north") (h.spring no longer works). 8 snowballs carried. Q124: completed.

- *** (tick ~2649431) new chests in the max room: [(9229, 41, 6), (9229, 41, 8), (9229, 41, 13)] (stand 2 west of them). Bulk dust goes there.

- (tick ~2649578) stored in max-room chest [9229, 41, 8]: [('sapling', 0, 29), ('tool.axe_steel', 374, 1), ('metal', 19, 5), ('redstone', 0, 6), ('hammer_iron', 483, 1), ('iron_pickaxe', 75, 1), ('snowball', 0, 16), ('metal', 14, 2), ('bonsai_oak_cutting', 0, 8), ('voltaic_pile_du', 0, 1), ('stick', 0, 2), ('planks', 0, 1), ('bucketfilled', 0, 1), ('bucketfilled', 0, 1), ('bucketfilled', 0, 1), ('bucket', 0, 2), ('stone_pickaxe', 0, 1), ('wheat', 0, 1), ('bucketfilled', 0, 1), ('chest', 0, 1), ('bucketfilled', 0, 1)]

- *** (tick ~2650244) bulk moved to max-room chests (9229,41,6)/(9229,41,13)/(9229,41,8): {('nuclearcraft:dust', 5): 1024, ('immersiveengineering:metal', 14): 576, ('nuclearcraft:dust', 7): 576, ('nuclearcraft:dust', 6): 512}.

- (tick ~2650539) full stock count (all chests + bag) written to /work/stock.json as [item, meta, count].

- *** (tick ~2650539) Q116 PARTS (bom.py: need(Q116) against /work/stock.json). Still missing raw: iron 286, charcoal 260, lead 300, redstone 884, sulfur 895, rhodochrosite dust 193, CaSO4 448, obsidian dust 448, glass 108 (+ hatches, ducts, lamps). Enough in stock: boron, lithium, Mg, uranium grit.

- *** (tick ~2650539) STONE PLAN for Q116. Rock crusher (4102,43,5), 400 ticks base: GRANITE stone:1 -> 2 rhodochrosite 40% + 2 sulfur 30% (~0.8 + 0.6 each); DIORITE stone:3 -> 2 fluorite 45% (~0.9); ANDESITE stone:5 -> 2 beryllium dust 50% (Q210). Need ~1340 sulfur in all (895 plating + 448 for CaSO4) = ~2240 granite, ~500 diorite. BUILD an Igneous Extruder (thermalexpansion:machine:15 = glass + 2 invar + frame + 2 copper gear + coil 513): 1000 water -> 1 granite/diorite/andesite (800 RF), 1000 lava + 1000 water -> obsidian. Needs automatic water.

- (tick ~2653938) Q210: 2 beryllium dust carried (smelt -> 2 ingots); still needs 4 advanced plating (16 tough, 16 redstone, 4 graphite, 4 lead) + 2 buckets. 5 andesite taken along or left in the rock crusher.

- (tick ~2662215) iron/redstone round: iron grit 0, iron 72, redstone 65, beryllium ingots 2; refuel (1, 1, '8.0 %', True).

- (tick ~2670953) 48 iron -> blast furnace; steel carried now 48; last refuel (1, 1, '20.1 %', True).

- (tick 2684354) Q210 DONE (158 quests). It unlocked Q208 (ammonia) and Q119 (pure blizz). 48 tough + 32 steel carried. Next: thorium for fuel, then igneous extruder (machine:15) for Q116 stone.

- (tick 2694088) Q208 DONE by lifting the chemical reactor (4102,43,4) and putting it back (stand [4103,43,5], sneak, click duct (4102,42,4) 'up' hit [.5,.7,.5]); 160 quests. Trick: retrieval quests can be met with a machine that is already built. Q215 open.

- (tick 2694488) Q215 DONE (161) by lifting/replacing the crystallizer (back at (4102,43,3): stand [4103,42,2], sneak-click reactor (4102,43,4) face north). Q216 = pressurizer (4 advanced plating, 2 tough, 2 actuators, chassis): in progress.

- (tick 2698096) pressurizer for Q216 crafted=1; quests 162; open [139, 177, 184, 225, 84, 153, 163, 164, 165, 166, 168, 179, 206, 224, 112, 114, 116, 119, 220, 146].

- (tick 2699098) Q216 DONE (162). Q164 = Cubic Boron Nitride (gem:1): ammonia (N2 + 3 H2) -> diborane (144 B + 3 H2) -> boric acid (500 diborane + 3 water) -> 666 BN solution (boric + ammonia) -> crystallizer -> pressurizer. /work/chem.py put()/take_up()/sides(). Ammonia buckets carried: 2. Collector works anywhere: 1200 mB in <400 ticks.

- (tick 2702097) BN gem made: 1; quests 163; open [139, 177, 184, 225, 84, 153, 156, 163, 165, 166, 168, 179, 206, 224, 227, 112, 114, 116, 119, 220, 146]. Pressurizer stands at (4101,42,6) (hides the separator: chem.take_up() before thorium). 1 ammonia bucket left.

- (tick 2702182) NEXT: Q227 = augment:416 = gear 290 (4 invar: 2 iron grit M:18 + 1 nickel grit M:13 -> 3x TF 98, smelt) + 2 BN swords (2 gems + stick each) + coil 512 (2 redstone + iron) + piston: 3 more BN gems needed. Q156 desh pick = 7 desh (each 1 BN gem + 2 HOP dust IE material:18 in the alloy furnace, then smelt) = 7 gems + 112 coke.

- (tick 2735217) Q227 augment crafted=1; quests 164; open [139, 177, 184, 225, 84, 153, 156, 163, 165, 166, 168, 179, 206, 224, 112, 114, 116, 119, 220, 146]. BN chain works in batches: 1 N2 + 3 H2 = 2 ammonia; 1 boron bucket + 3 H2 -> 1 diborane -> + 6 water = 2 boric + 6 H2 (reuse 3); electrolyser H2 ~1300 left.

- (tick 2742310) COKE for Q156 (desh pick): coke oven in the large room loaded with charcoal (2000 ticks each, h.oven_io(n); drain with h.creosote(12) every 24 coke). Desh pick punches HOP graphite -> diamond nuggets for Q153/Q165.

- (tick 2747919) IGNEOUS EXTRUDER (TE machine:15) at (4102,44,5) on top of the rock crusher (4102,43,5): bottom=output into the crusher, west=water from nuclearcraft:water_source (4101,44,5), power by ducts (4102,43,7),(4102,44,7),(4102,44,6). Product set to granite (g.configure(EX,'product','minecraft:stone:1'|':3'|':5')). NEEDS 1 lava bucket in its tank (not used up). Seen from [4101,43,7]; [4103,43,5] can NOT be reached any more.

- (tick 2751011) extruder RUNS (1 lava bucket inside); crusher has 4 speed upgrades. chem.crush_take() empties crusher outputs 1-3 into the bag: call it regularly, a different leftover item in an output slot blocks the crusher.

- (tick 2772228) 2nd water source at (4102,44,4) (north of the extruder, on top of the chemical reactor: reactor tank_0_up/tank_1_up = none so that no water runs in). Fuel ~80 % + 2 spares.

## Coke oven / creosote (tick ~2,793,000)
- Oven stops when the creosote tank is full (12,000 mB = 24 coke). `import coke; h.enter_large(); coke.drain(0)` voids it: fills carried empty buckets, pours each into cell (6148,41,6), covers with cobble, mines the cobble. Needs >=1 empty bucket and 1 cobble, NO lava bucket carried. `coke.oven()` = (mB, charcoal, coke).
- 60 charcoal were in the oven at that time. Goal 112 coke for the desh pick (Q156).
- TE Nullifier exists (device:1) but needs 2 brick blocks + lava + frame:64 + 2 iron gears + coil 512: not needed.

## Log tick ~2,811,000
- Reactor 43 % with 3 spare TBU. wheat round gives 6 bread in ~4,700 ticks. 4 steel picks made; 52 steel carried. 35 iron loaded into the blast furnace.

- (tick ~2,812,000) stash.py: stash.stash({(item,meta): keep}) moves whole stacks above `keep` from the normal-room chests to the max-room DOUBLE chest [9229,41,12]+[9229,41,13] (54 slots, stand [9227,41,12]). [9229,41,5]+[9229,41,6] is also one double chest, full of boron/lithium/Mg dust and uranium grit.

- (tick ~2,827,000) RULE: works() with a full bag (<4 free slots) only waits: 14,000 ticks lost and the reactor ran dry (3 spare TBU = ~10,000 ticks). Before works(): >=12 free slots, limit <= fuel left (spares*3000), smelted ingots fill 1 slot each. 7 stone picks (131 uses) banked for iron grit.

- (tick ~2,895,000) DANGER: a wheat run started with food 1 took health down to 1.0. RULE: start heat.wheat() at food >=8, never lower; check food between thorium lots.
- Rock crusher gives at most ~63 rhodochrosite per visit (output slot full = it stops): empty it every ~7,000 ticks with chem.crush_take().
- Coke banked so far: 5+26+23 = 54 of 112; the oven had only 10 charcoal left -> needs ~50 more charcoal (tree farm).

- (tick ~2,910,000) TREE FARM running: steel axe + 93 saplings carried; h.enter_large(); h.tree_farm(logs+32,3). Charcoal is the bottleneck (steel, graphite 330, coke 58). 40 iron + 20 charcoal loaded into the blast furnace.

- (tick ~2,927,000) coke 64 banked, ~45 charcoal in the oven. 2 new steel axes, 31 sticks, 111 saplings carried. Cycle that works: tree farm lot -> smelt logs + stone-pick iron (works) -> blast furnace -> thorium round -> stash.stash(plan).

- (tick ~2,933,000) NEW bag.py: `import bag as bagm` AFTER `from ignite import *` (ignite has a function named bag). bagm.clean(want=14,keep=()) banks everything except tools/food/PSDs, trashes worn picks + junk, stashes bulk to the max room when chests are full. CALL IT BEFORE every thorium/works round (a full bag stopped TBU crafting 3 times: "no room for the result").

- (tick ~2,980,000) Max-room chest [9229,41,12] was full: surplus lapis/saplings/rhodochrosite/quartz/U-nuggets/slag trashed (kept 64 lapis, 32 saplings, 64 rhodochrosite, 128 quartz there). IE material:7 = slag = junk. 94 of 112 coke banked. Rhodochrosite is far more than Q116 needs (193).

- (tick ~2,981,000) tree farm lots of 32 saplings with the 2 new axes; saplings come from max chest [9229,41,12].

- (tick ~2,986,000) CORRECTION: the saplings are in the NORMAL-room chests (qmod.fetch('minecraft:sapling',0,n)), not in max chest [9229,41,12]. 95 of 112 coke made, 14 charcoal in the oven.

- (tick ~2,987,000) CORRECTED AGAIN: 111 saplings WERE in max chest [9229,41,12] (bag.clean had stashed them as bulk; saplings are now off its BULK list). They are carried while the tree farm runs.

- (tick ~2,998,400) TREE FARM RULE: if a lot gives 0 logs, look at column (6151,42..47,7): a log left above the sapling (axe broke in the middle of a tree) stops all growth. Cost 10,800 ticks once. Always carry 2 axes, and stop after ONE lot with 0 logs.

- (tick ~3,023,000) farm OK again (53 logs in 6,700 ticks, 126 saplings). Last ~14 charcoal for the 112 coke loaded into the oven; the rest goes into steel.

- (tick ~3,055,000) Q156 chain: coke -> h.crusher_feed (small room, ~150 ticks per coke, ~0.5 health each, port (3073,42,2) shows the charge) -> coke dust IE material:17 -> h.squeezer(8k) in the large room (~2400 ticks per HOP dust) -> 14 HOP dust + 7 BN gems (gem:1) -> alloy furnace -> smelt. 111 coke made in total.

- (tick ~3,070,000) CRUSHER POWER: one coke costs ~2,300 RF, the 32,000 buffer does only ~14; its generator (3073,43,2) gives a few RF/t and the uranium block on top (3073,44,2) decays to lead: replace it with immersiveengineering:storage:5. Do NOT keep throwing coke when the port shows 0 power (health went 19 -> 8.5 for nothing). About 26 coke are queued inside the crusher.

- (tick ~3,097,500) NEW stacked chests in the max room at [[9229, 42, 3], [9229, 42, 10]] (stand 2 west, y41). stash.stash() goes on to them when [9229,41,12] is full.

- (tick ~3,098,500) stash.py rewritten: stash.stash(plan) also stores CARRIED plan items; goes BIG -> [9229,42,3] -> [9229,42,10].

- (tick ~3,100,000) normal-room chests tidied (rare tools, tin/silver/gold grits, gold blocks, spare saplings now in the max-room chests [9229,41,12], [9229,42,3], [9229,42,10]). 114 thorium dust were in stock.

- (tick ~3,116,000) SQUEEZER POWER: generator (6150,43,3) in the large room needs immersiveengineering:storage:5 on (6150,43,4),(6151,43,3),(6149,43,3); they decay to lead in ~24,000 ticks (check with inspect [6150,42,3] energy). Uranium grit stock is ~800: 9 smelted = 1 block.
- LOST ~20 coke: dust left on the small-room floor despawns after 6,000 ticks. Feed at most (charge/2,300) coke, wait, pick up, then leave.

- (tick ~3,130,000) coke.crush(n) = safe crusher feeding (only what the charge pays for, waits for the dust). 3 spare uranium blocks banked. 4 TBU spare. Next for Q156: 7 BN gems (gem:1).

- (tick ~3182100) BN CHAIN DONE: 8x nuclearcraft:gem:1 (cubic BN) made with /work/bn.py. Electrolyser tank sides decide what a bucket draws: use bn.get(machine,tank,name,n) which opens only that tank. Chain facts: 1 boron bucket + 3 H2 -> diborane; + 6 water -> 2 boric + 6 H2; void leftover boron; 4 N2 + 12 H2 -> 8 ammonia; 8 ammonia + 8 boric -> 5328 BN solution; lever (4101,43,5) on -> crystallizer -> 8 gem_dust:4; pressurizer on SPOT -> 8 gems (250 t each with 2 speed upgrades).
  NEXT Q156: 14 HOP dust (material:18) + 7 gems in the alloy furnace -> 7 item_basic_mars:0, smelt -> :2, craft desh pickaxe.

- (tick ~3218300) Q156 DONE (desh pickaxe carried). Reactor refuelled at 3192106 with 3 spares. HOP dust all used, 1 spare cubic BN gem in stock. bagm.clean() stores gems in the normal-room chests: look with q.totals before thinking something is lost. coke.crush refuses below health 16.

- (tick ~3235700) Reactor refuelled: 4 spares at 3235619. Desh pick (1024 uses): 56 % tiny coal (8 = 1 coal, usable for graphite), 18.6 % platinum dust, 14 % TF 71, 11.6 % hopstitute carbon fibre; fibre only goes in the ARC FURNACE (9 + 1 HOP dust -> 9 HOP ingots), so Q166 comes first. HOP dust smelted in a furnace = HOP ingot; h.hop_blast() turns ingots into diamond nuggets (needed: 2 for Q153, 3 for Q165).

- *** (tick ~3275800) REACTOR OFF saves fuel: stock.stock_fuel() puts TBU in and switches the TALL reactor off (lever [9222,42,3], controller [9221,42,3]); refuel() switches it on. With it off, AF/MF/separator stayed full for 6,300 ticks (piles feed them). loop.reactor() is for the OLD small reactor: do not use. Run the reactor only when machine energy drops. Ticks are plentiful (~96M left): prefer long automatic loops.
- bom.need(bom.Q116, stock) lists missing raw parts. Tiny coal from the desh pick -> coal -> manufactory (768) -> manufactory = graphite; coal does NOT burn in the blast furnace, charcoal does.

- (tick ~3313800) Max room: surplus trashed (kept boron 2087, lithium 892, Mg 787, lapis 71, quartz 118, uranium grit ~847, lead grit 138, tin dust 178); boron/lithium/Mg/uranium for Q116 are ALL in stock. New chests [9229,42,5], [9229,42,8], [9229,42,12] (in stash.EXTRA). bag.clean() now trashes quartz and lapis.
- /work/auto.py = production loops with the reactor OFF: life() (food, bag, power), do_charcoal(), do_iron(), do_steel(), do_thorium(), do_punch(tool,hits). One cycle ~24,000 ticks gives ~27 charcoal, 46 iron, 48 steel.

* - Tick ~3,464,200 LOG: Q166 (arc furnace, retrieval) parts all crafted and carried except blast bricks: the large-room blast furnace (x6146-6148,y44-46,z1-3) is DISMANTLED, 22 of 27 stone_decoration:1 left; need 2 crafts (4 netherbrick + 4 brick + 1 blaze powder -> 3), then 27x stone_decoration:2 (= brick + steel plate). 27 steel plates are in stock. Afterwards rebuild a furnace (h.build_bf) so steel making resumes.
* - heat.wheat() needs a CARRIED steel pickaxe (thor.steel(1)), else 0 bread; auto.life() now makes one first.
* - Climb in the large room: [6147,44,8] -> [6148,44,8] -> jump_to [6148,44,6] -> [6148,44,4] (deck y44). Failed moves there fall into the water.
* - Normal-room chests fill up with bonsai cuttings (arcadialbonsaitrees:bonsai_oak_cutting): trash the surplus.

* - Tick ~3,471,560: Q166 DONE (166 quests). The 27 reinforced bricks + 1 hopper are now an IMPROVED blast furnace at the old place (x6146-6148,y44-46,z1-3, hopper [6147,47,2]); formed by hammering h.BF south face from [6148,44,6]. h.bf_io works unchanged; loaded 48 iron + 7 charcoal. Log steps at (6148,44,4),(6149,44-45,4).
* - Q116 raw still missing (bom.need): graphite/charcoal 299, lead 186, redstone 608, sulfur 391, uranium grit 49, rhodochrosite 104, CaSO4 448, obsidian dust 448, glass 107; steel only ~41 (covered by the 48 in the furnace).
* - Arc furnace not built: its electrodes cost 12 HOP ingots. Other Q166 parts (slabs, engineering blocks, 6 steel blocks, cauldron) are still carried/stored.

* - Tick ~3,481,000: moved to the max-room chests [9229,41-42,3/5/8/10/12]: all Q166 spare parts, tough alloy, sulfur, copper/silver/nickel/gold grit, hopstitute fibre, tin. Look there (and in stock) before making new. Steel furnace holds 34 iron, needs 17 charcoal.

* - Tick ~3,586,000: normal room now has charcoal 324, redstone 1088 (+72 carried), uranium grit surplus in the max room: enough for Q116. Cycle that made it: ipick (iron pick) + do_logs + smelt([LOG],[[iron pick,200]]) ~5,800 ticks -> 17 charcoal, ~40 redstone. NEXT: charcoal -> manufactory (dust 769) -> manufactory (graphite dust:8) x300 while punching for lead; then CaSO4 448, obsidian dust 448 (112 obsidian in the small-room crusher), sulfur 391, rhodochrosite 104, glass 107.

* - TICK COUNTER RESTARTED: g.status()['tick'] fell from ~3,586,000 to ~0 (world, bag and 166 quests unchanged). Old tick numbers in these notes are from before that.
* - The manufactory (4 speed upgrades, 250 RF/t, ~5,000 RF per item) runs EMPTY with the reactor off, although the alloy furnace shows 98 %. auto.power() now returns the lower of the two. For the 300 graphite the reactor must be ON.
* - Lead is done: ~560 lead grit from tin picks (carried / normal room), tin ingots 10 left.

* - CORRECTION: with the reactor off the manufactory only lives on stored charge; after ~30,000 ticks at 80 RF/t it stood still at 917 RF. Run the reactor (refuel()) for long manufactory jobs: 4 speed upgrades, 40 ticks and 10,000 RF per item, ~7 TBU for 500 items. 3 speed upgrades were taken out and banked in the normal room.
* - Graphite 89 so far, charcoal 236 left, thorium 128 (= 14 TBU). Lead 818 grit in the max room.

* - (new tick ~145,300) GRAPHITE DONE: 322. Reactor off with 7 TBU spare inside + 1. Run it (refuel()) for power-hungry work.

* - (new tick ~169,500) 119 obsidian made (crucible loop: h.cobble(28,stone pick) + h.crucible_cycle, 48 per 8,600 ticks), 5 crushed -> 20 obsidian dust; rest banked in the normal room. Crusher = 6,000 RF per obsidian -> 4 dust.
* - Small-room crusher only charges while the decay generator (3073,43,2) touches a URANIUM BLOCK (IE storage:5); it decays to a lead block (thermalfoundation:storage 3) after ~24,000 ticks and then the crusher stands still. Reach it from the chest top [3073,43,4] via [3074,42,5]. Blocks on several sides should charge faster.

* - (new tick 172,770) DIED on the chest top [3073,43,4] of the small room: "slain by [The Click Machine]" - the two auto clickers (3077,43-44,4) face west along z4 and hit whoever stands there. crushjob.visit() now sets them to 'right' first and back to 'left' after. Corpse emptied, nothing lost. blk() shows only blocks in sight: check the generator cells from the chest top only.

* - h.crusher_feed no longer works while a uranium block sits at (3073,43,3) (it stood there). crushjob.crush() throws from the chest top [3073,43,4], aim [3074.5,45,2.5]: works. Loop: import crushjob; visit() per ~5,800 ticks = 5 obsidian -> 20 dust.

* - Crusher feeding FIXED (new tick 320,000): from the chest top jump_to [3073,44,3] (on the south uranium block, not over the hopper), aim [3075.5,44.2,2.4], drop 1 at a time, 70 ticks each. Aiming at x3074.5 left the pieces on the rim. Health must be >=16 (eat to 20; at food 17 it does not regenerate).
* - Stock moved to the max room: obsidian dust 236+, charcoal 201, graphite 322, saplings 163, sulfur, rhodochrosite.

- (new tick ~380,256) OBSIDIAN DUST DONE: 420 + 40 = ~460 of 448 (224 in the normal room, rest max room). 14 obsidian kept for Q153 (4) + Q179 (4). Glass 99 of ~107. 2 exnihilo iron hammers (303 + 512 uses), 6 buckets crafted.
- h.nr_crush: if it fails with "up face of 4101 40 4 is not in sight", a block was left in cell [4101,41,4]: mine it with the hammer first.
- NEXT: recount with bom.need, then CaSO4 x448 at scale (sulfur, fluorite from diorite, O2, automate the acid chain).

- *** CaSO4 PLAN (new tick ~381,000): bom.need says missing CaSO4 448, sulfur 256 (+448 for the acid), lead 322 (1,020 lead grit in max room, smelt it), glass 9. Everything else for 56 magnets + 108 casings is in stock.
  Oxygen = 672,000 mB = 1,344 electrolyser runs (960 ticks each at 4 speed). Power (1+speed)^2/(1+energy): 4 energy upgrades in slot 1 of EL -> 200 RF/t instead of 1000. Tall reactor 8,880 RF/t, 3,000 ticks/TBU = 26.6M RF.
  Tanks hold 16,000 mB: work in batches of 16 with 6+ buckets by script (chem/bn/fluid). Extruder set to DIORITE for fluorite (448 needed), later back to GRANITE for sulfur.

- (new tick ~390,433) ENERGY UPGRADES DONE: EL has 4 speed (slot 0) + 4 energy (slot 1) = 200 RF/t, 960 ticks per 500 mB O2. Recipe: 4 obsidian dust + 4 nc gem_dust:2 (quartz in the manufactory) + gold pressure plate (2 gold). 16 obsidian dust used -> 444 of 448 left: crush 1-2 more obsidian (14 in stock).
- With the reactor OFF and all piles at 0 the ROCK CRUSHER stands still (needs a full 40,000 RF buffer per run) although other machines look full. Reactor is ON now (4 TBU added, 11 in it).
- Extruder now set to diorite; the crusher first uses up its old granite.

- (new tick ~392,000) NEW MODULE /work/caso.py (from caso import *): CaSO4 in batches of 15; draw/pour/carry/water/slot_in/slot_out/react/clear_in/top_up, take(item,n) = fetch from the MAX-ROOM chests. Stands: reactor/EL/crystallizer from [4100,41,4], dissolver + melter from [4100,41,6]. MELTER now stands on SPOT (4101,42,6), sulfur in slot 0 -> 666 mB each, 800 ticks. 8 empty buckets carried.
- Open tank_1 'up' of the reactor (water source above it) only for the SO3 -> acid step; set tank_2_output to 'void' for the HF step.

- RULE: have()/fetch() only count chests in sight: call normal() first (standing at [4100,41,6] hides chest [4098,41,6] and gives 0). Electrolyser tank 1 (hydrogen) must be 'none' while drawing oxygen (caso.ox does it).
- caso.batch(n=15,so2=None): full CaSO4 batch; so2 = oxygen buckets already used in the SO2 step (to resume).

- (new tick ~514,300) REACTOR RAN DRY (13 depleted, all piles 0): power() does not show it, look at EL/CR energy. 1 CaSO4 batch needs ~10M RF; 1 TBU = 26.6M RF; the piles store ~3 TBU. Thorium dust 107 in stock.
- With the melter on SPOT the separator is only reachable from [4099,41,5] or [4101,43,7]: use caso.sep(), not thor.sep(). DEAD START: caso.sep(False) takes the 4 speed upgrades out (8,000 RF per run instead of 40,000); caso.sep(True) puts them back when the reactor runs.
- Batch 1 is waiting in the reactor: 13 SO2 done, 1342 mB sulfur + 2000 O2 inside -> resume with caso.batch(15,15).

- CORRECTION: taking speed upgrades out SHRINKS a machine's buffer and the stored RF is lost (separator 40,000 -> 8,000). Dead start therefore needs a real trickle supply (decay generator + fresh uranium blocks). Upgrades are carried; Th232 3 of 9.

- (new tick ~550,000) DEAD-START FIX, KEEP IT: a TEG (IE metal_device1:3) now stands at (4102,42,7) on top of the separator, between the uranium block (4101,42,7) and water (4103,42,7). It powers the separator WITHOUT speed upgrades (800 ticks, 8,000 RF per Th232), independent of the reactor. Do not put the speed upgrades back (5x the energy). Load dust with caso.sep(). 4 speed upgrades carried/banked.

- (new tick ~668,142) BATCH 1 DONE: 15 of 448 CaSO4 (compound:0) in the normal room. caso.fuel() = refuel with the new separator stand; caso.finish() = last step of a batch; caso.reactor(on) = state/switch; caso.upkeep() = crusher + separator + fuel + reactor switch + food. LOOP: upkeep(); batch(); 29 more batches (~45,000 ticks each, limited by oxygen).

- (new tick ~768,346) 45 of 448 CaSO4 done (3 batches, ~45,000 ticks each, unattended). Reactor EMPTY again: 9 TBU lasted for ~2.3 batches because the big piles never fill. Thorium dust 0 -> punch with steel picks (do_thorium). Sulfur: 640 in the max room (caso.take), fluorite 128 + 63 carried.

- (new tick ~832,447) ROCK CRUSHER now runs WITHOUT speed upgrades (5x less energy per stone; ~100 dust per batch is plenty). With all machines full ~6,600 of 8,880 RF/t goes into the piles. Thorium: 700 hits with steel picks = 54 dust = 6 TBU per ~13,000 ticks (stock.gather(12000); its own sep call is refused, use caso.sep()). Steel picks need sticks (planks were short).
- Max-room chests were full: trashed 256 lapis, 152 bonsai cuttings, thorium nuggets. LOOP running: upkeep(); batch(); bank CAS.

- (new tick ~952,371) 60 of 448 CaSO4. POWER LEAK SUSPECTED: 6 TBU (~160M RF) were gone after ~40,000 ticks, machines need only ~10-15M per batch. Find the drain in the max room before burning more fuel. Batch waits in the reactor: 13 SO2, 1342 mB sulfur, needs 2 O2 -> caso.batch(15,13).

- (new tick ~992217) LEAK: the ducts (9222,43,9..12) between the pile tops and the magnets (9222,44,z) were back in place and fed the old fusion ring (69 magnets seen, partly charged). Lifted now, still there: []. Keep them OUT (ring not needed). Th232 26.

- (new tick ~1,057,130) LEAK FIXED AND MEASURED: ~8,500 of 8,880 RF/t reach the piles, 62.4M RF full, 0 RF/t loss with the reactor off. 8 spare TBU in the reactor (OFF). caso.piles() = charge per pile, caso.separate() = all thorium dust -> Th232 (800 ticks each). Resuming batch(15,13), then the loop upkeep(); batch().

- (new tick ~1,152,097) 75 of 448 CaSO4; a batch now uses only ~3-4M RF (leak gone). STALL CAUSE: electrolyser tank 2 (deuterium, 16,000 mB, output 'default') was FULL and stopped the oxygen -> set tank_2_output to 'void_excess' (keeps 16,000 for fusion). caso.from_so2() resumes a batch with the SO2 already back in the input.

- (new tick ~1,492,015) 195 of 448 CaSO4, 8 batches in a row clean (~44,000 ticks, ~11M RF each). Stopped only because sulfur ran out (melter needs 15-16 per batch). Fluorite 384 is enough for the rest -> extruder back to GRANITE (sulfur). Sticks/planks ran out: do_logs() before steel picks and wheat.

- (new tick ~1,623,283) 210 of 448 CaSO4. RULE: a full bag (0 free) silently stops the dissolver/melter loading; keep >=6 free before loop_batches(). Extruder on GRANITE; fluorite 384 stored covers the rest (240 needed), surplus trashed; rhodochrosite (542 in max room, 448 needed) is now trashed by upkeep.

- (new tick ~1,666,075) 225 of 448 CaSO4. Fuel out (piles 7.3M): 15 more batches need ~165M RF = ~7 TBU = 63 Th232. Punching with steel picks (3 steel + 2 sticks each), then caso.separate(), caso.fuel(), loop_batches().

- (new tick ~1,743,108) Normal-room chests are FULL: qmod.bank leaves items in the bag and have(TH) shows 0 although 68 Th232 are carried. Count g.count(*k)+have(k), clear chest space first.

- (new tick ~2,007,700) CaSO4 315 of 448; 7 TBU gave 6 batches + full piles. Fuel empty again: punching thorium, then separate(), fuel(), loop_batches(). Fluorite 294, sulfur 402.

- (new tick ~2,031,000) caso.separate(limit) counts TICKS (800 per dust); 102 thorium dust in work (63 in the separator, 39 carried), runs alongside loop_batches (upkeep calls sep()).

- (new tick ~2,386,300) CaSO4 435 of 448: ONE batch left. Sulfur 694 (enough for DU plating 256). Fuel empty, piles 4.5M: punching thorium, then separate/fuel/loop_batches. Then: lead smelting, 9 glass, 1 obsidian, alloys + platings for Q116.

- (new tick ~2,457,600) *** CaSO4 DONE: 450 in the normal-room chests. *** Piles 48M RF, 1 spare TBU. Next: recount stock, close the raw gaps (lead smelting, glass, 1 obsidian), then crystal binder and alloys/platings for Q116.

- *** SERVER RESTART: tick counter is 0 again, the world state is somewhat older than the last notes. Recount stock before trusting the CaSO4/thorium numbers above. ***

- (tick 544 after the restart) Nothing important lost: CaSO4 450, piles 50M RF, 1 spare TBU, machines idle and clean. stash.content(p) returns a list of dicts (item, meta, count).

- (tick ~740) Q116 raw gaps by full count: lead 130 (828 lead grit in max room), obsidian dust 4, glass 9. All else is in stock. To make: ferroboron 456, tough 990, boron ingot 1403, Li ingot 493, Mg ingot 146, MgB2 444, U238 881, binder 896, basic 330, adv/DU/elite 224 each, MgB2 solenoid 224, magnets 56, casings 108.

- (tick ~14,600) Lead gap closed: 204 lead ingots normal room + 128 max room (330 needed). Remaining raw gaps: 4 obsidian dust, 9 glass. Next: ingots (boron 1403, Li 493, Mg 146) in the furnaces, ferroboron -> tough / MgB2 in the AF.

- (tick ~15,400) /work/alloy.py: usep() = separator with uranium grit (800 ticks per U238, 64 per load), run(jobs,AQ,limit) = furnaces + AF + separator together. The AF takes boron/lithium/magnesium DUST directly, so only ~880 boron INGOTS (elite plating) must be smelted. Keep >=4 free slots, carry at most one alloy job's materials.

- (tick ~41,300) Alloy run works: ferroboron 296 (496 needed in total), boron ingots 313 (896 needed), U238 32 (896 needed). alloy.acont() = AF contents. Steel is down to 7: 100 more for ferroboron -> improved blast furnace h.bf_io(34,17,'minecraft:coal',1) in the large room.

- (tick ~42,300) STORAGE IS FULL in both rooms: trash U235 nuggets (nuclearcraft:uranium:6), surplus saplings, lapis, gold grit, tiny coal. MgB2 needs Mg:boron 1:2 -> alloy.mgb2(n) (21 crafts = 63 per load), not works(). 34 iron are in the blast furnace (steel, large room).

- (tick ~66,800) MgB2 DONE: 448. Purged chests (saplings 24, lapis 32, gold grit 64+64 kept). alloy.purge(k,keep) trashes out of the max room. Ferroboron 232 normal + 64 max, boron ingots 313, U238 ~63. NEXT: tough alloy (AQ=[[FB,LD,n]]), boron ingots, steel from the blast furnace for the last ~200 ferroboron.

- (tick ~68,000) Overflow storage = large-room chests [6153,41,5] (was empty), [6145,41,4], [6147,41,4]: alloy.lput(keys) / alloy.lget(k,n). Large room also holds ~1,000 quartz, ~10 stacks boron dust and 4 of lithium dust. 68 iron went through the blast furnace, second steel batch is in it.

- (tick ~118,600) Tough alloy 621 of 1,147 (464 in large-room chest [6153,41,5], 157 max room). Ferroboron 64 (max room); ~200 more needed = 100 steel. MgB2 448 (320 normal, 128 large). U238 143 of 896. Boron ingots 313 of 896. stash.content() returns [] for a chest OUT OF REACH: use alloy.lcount(keys) in the large room.

- (tick ~137,700) Ferroboron 214 (150 large, 64 max), boron ingots 525 of 896 (313 normal, 212 large), U238 ~167. Third steel load is in the blast furnace. Food 17 = no regeneration: heat.wheat() + heat.eat(20).

- (tick ~143,100) Ferroboron 214 all in the large-room chest; steel 31 normal room, iron 51. RULE: one alloy job at a time, 128-192 pairs, after emptying the bag (wheat round leaves straw/seeds/logs behind).

- (tick ~198,900) Tough 1,005 of 1,147 (848 large, 157 max), ferroboron 84 (enough for the rest), boron ingots 717 of 896 (404 large, 313 normal), U238 ~244 of 896, MgB2 done. No more steel needed for Q116 alloys. NEXT: last tough + boron ingots, then crystal binder (448 crafts, 4 obsidian dust short).

- (tick ~224,800) DONE for Q116: tough 1,173 (1,016 large, 157 max), boron ingots 909 (596 large, 313 normal), MgB2 448, crystal binder 888 of 896 (large; 4 obsidian dust short, other 3 ingredients for it are kept). U238 ~290 of 896 = the slow part (separator, 800 ticks each). NEXT: basic plating 330 (graphite 322 + 8), MgB2 solenoids 224, advanced plating 224, then DU + elite plating as U238 arrives.

- (tick ~231,100) Crafted: basic plating 322 (10 more needed), MgB2 solenoids 224 (DONE), advanced plating 112 of 224; all in the large room. DANGER: health falls ~3 per 1,000 ticks while food is 17: eat to 20 before each crafting round.

- (tick ~232,700) Bread out. Health keeps FALLING at food 17 (not only no regeneration): keep >=6 bread in stock and call alloy.safe() before each long step. Large room: basic 210, advanced 112, solenoids 224, tough 344 (+157 max), binder 888, U238 188 (+41 normal, 47 max).

- (tick ~245,100) Advanced plating 224 DONE (large room), basic 98 left for casings (106 needed: 27 crafts of 4 glass + 4 basic + tough). bread 8. NEXT: 9 glass, 4 obsidian dust (crushjob.visit), DU plating from the U238 in stock (~276), then keep the separator loaded (64 grit per 51,200 ticks).

- (tick ~250,700) Glass 111, obsidian dust 20: raw gaps for magnets + casings are CLOSED. U238 307 in the large room. DU plating in lots of <=40 (bag space).

- (tick ~253,500) DU plating 76, binder 896 DONE, casings 98 of 108 (10 more: graphite from charcoal dust -> 10 basic plating). U238: 589 more needed for the last 148 DU = ~470,000 ticks at 1x. IDEA: energy upgrades (16 obsidian dust spare) + speed upgrades in the separator, if the TEG at (4102,42,7) supplies enough. Power multiplier (1+s)^2/(1+e).

- (tick ~256,100) *** 19 of 56 magnets, 108 of 108 transparent casings (large room, +2 in the normal room). *** Left for magnets: 37 = 148 elite <- 148 DU <- 589 U238 (advanced 148, solenoids 148, binder, boron ingots are there). Testing energy + speed upgrades in the separator (slots 3 = speed, 4 = energy).

- (tick ~264,500) Separator now has 4 speed + 4 energy upgrades: 50 RF/t at 5x, 8,000 RF per U238 at any speed, so the TEG output (seems ~29 RF/t) limits it. Expect ~280 ticks per U238 instead of 800. Load 64 grit about every 17,000 ticks.

- (tick ~293,000) MEASURED: separator 302 ticks per U238 with 4 speed + 4 energy upgrades. U238 102 of 592 in the large room. alloy.uloop(goal,seconds) keeps it loaded and stores the U238.

- (tick ~495,900) U238 609 in the large room = enough for the last 148 DU plating. Bread out again, no steel pick: thor.steel(1) + heat.wheat() first. Then DU 148 -> elite 148 -> 37 magnets.

- (tick ~517,500) *** Q116: 56 of 56 MAGNETS and 108 of 108 CASINGS DONE, all in the large-room chest [6153,41,5]. *** bread ~10. Left: 14 wallbreakable, 13 duct_0:5, 8 duct_16:6, 8 tritium lamps, 8 duct_32:2, block controller, energy hatch 7, 2 fluid hatches 7, item input + output bus, maximum machine. alloy.py has get(), lput(), lots-style crafting.

- (tick ~518,000) Q116 parts still to make (stock counted, almost none in stock): walls 14 (iron block + redstone miniaturized -> 16; have 1 iron block, 6 walls), maximum machine compactmachines3:machine:5 (miniaturization: 20 walls + 6 contenttweaker:glitched4 + casing), 14 duct_0:4 -> duct_0:9 (13 of them + 500 cryotheum -> duct_0:5; 1 for energy hatch 7), 8 duct_16:6, 8 tritium lamps, 8 duct_32:2, hatches (2 fluid 7, energy 7, 20 slime balls), hardened glass ~100. Leftover stock: tough 26, U238 17, iron 50, redstone 302, uranium grit 587, lead grit 696.

- (tick ~518,000) Q116 chains looked up: glitched4 = compactmachines3:machine:4 + 64,000 sewagefluid in a modular machine (180 ticks) -> 6 needed (or 1 + 98 walls). duct_0:4 = duct_0:3 + redstone + 3 enderium nuggets (or duct_0:8 + 200 mB redstone in the transposer); enderium = lead-platinum ingot + 250 ender in the infuser. blizz powder = 2 snowballs + 200 experience (transposer); snowballs = 500 mB water -> 4 (precipitator). blockGlassHardened also accepts enderio:block_fused_quartz.

- (tick ~518,000) CHEAP ROUTES: blaze rod = burn a steel rod (immersiveengineering:material:2) in the world; manufactory blaze rod -> 4 blaze powder; pyrotheum x2 = 2 blaze powder + redstone + sulfur; hardened glass = lead grit + 2 obsidian dust + pyrotheum (~100 glass = 200 obsidian dust = 50 obsidian). Slime block (9 balls) = red/brown mushroom + 1000 milk in a barrel; 20 balls needed = 3 blocks. Blizz powder doubles: 2 powder + 1000 oxygen (infuser) -> rod -> pulverizer -> 4 powder + snowball. Tritium: 144 B10 + 10 n (irradiator) or D+D fusion.

- (tick ~517,900) Running obsidian: large room h.cobble(28,SP) + h.crucible_cycle() (24 per ~3,500 ticks), then crushjob.visit() (20 dust per visit). Goal: 200 obsidian dust for ~100 hardened glass.

- (tick ~532,100) Obsidian 67 (58 carried, 9 stored), obsidian dust 20. crushjob.visit() repeats until 200 dust (~3,500 ticks between visits). Then: 13 steel -> 26 steel rods, burn to blaze rods, manufactory -> powder -> pyrotheum.

- (tick ~567,900) Obsidian dust 204 (enough), obsidian 21. Steel 11, blast furnace holds ~39 iron WITHOUT fuel: add charcoal (201 in the max room). NEXT: steel rods -> h.burn_rods(n) at the blast site -> h.manufactory('minecraft:blaze_rod',0,n) -> pyrotheum -> 100 hardened glass.

- (tick ~568,800) h.burn_rods(n) must be called INSIDE the fire site: from the normal room g.move([4102,41,3]), hold compactmachines3:psd, g.right_click([4103,41,2]) (NOT go_room('blast'), that returns False); flint and steel (large-room chest [6153,41,5]) carried. 21 steel rods carried, 8 blaze powder. Blast furnace refuelled with 19-20 charcoal (39 iron).

- (tick ~569,200) Old fire site [4103,41,2] is NOT reachable any more (maximum machine at [4101,42,3] and ducts in front). Burn steel rods on an open floor spot in the maximum room instead. IDEA: Q116 needs machine:5 only as "retrieval": the placed maximum machine [4101,42,3] could be mined, shown and placed again (keeps its room #9); check first that nothing breaks.

- (tick ~570,500) /work/burn.py burn(n) works: corner (9217,41,13) of the maximum room, stand [9219,41,11]. x9229 there is the chest column. The fire goes out after each rod, so each rod costs one flint and steel use. Flint and steel is USED UP. 9 blaze rods carried, 12 steel rods left. g.move(pos) without near (near=1 gets refused).

- (tick ~572,500) FIRE SITE NOW: netherrack at (9217,41,13) in the maximum room, fire on top at y42 stays lit for good. burn.burn(n) throws steel rods from [9219,41,11] aiming at y 43.2 (y 42.3 falls short): 1 rod -> 1 blaze rod per ~85 ticks, no flint and steel use. New flint and steel carried (63 uses). Netherrack = lava bucket into the stone barrel h.SBA + redstone. auto.do_punch('thermalfoundation:tool.pickaxe_steel',20) gives flint.

- (tick ~578,800) HARDENED GLASS: 92 of ~100 thermalfoundation:glass:3 made (56 duct_0:9, 32 duct_16:6, 8 tritium lamps, 2 duct_16:2, 2 duct_32:0). Pyrotheum 0, blaze powder 0. burn.burn(n) throws stacks of 8. NEXT: metals for the ducts (bronze, invar, electrum, signalum, enderium), modularium, casings, hatches.

- (tick ~579,200) 92 glass:3 carried. Stock: uranium grit 587 and iron 49 in the normal room; redstone 255, copper grit 348, silver grit ~134-198, nickel grit ~244-436, lead grit ~604, tin dust ~243-307, platinum dust ~204, snowballs 16, charcoal ~181 in the max room (chests z5/z6 and z12/z13 are probably double: reading both halves counts twice). No glowstone, no ender pearls. Walls 6, duct_0:0 16.

- DUCT PLAN (Q116): 14 duct_0:9 need 56 electrum + 56 glass + 14 duct_0:4. Cheapest chain for 15 duct_0:4: 18 duct_0:6 (6 electrum + 3 glass) -> :7 (5 signalum + 15 redstone) -> :8 (5 enderium + 15 redstone) -> transposer 200 mB redstone each -> :4. Also 32 bronze, 4 invar (12 duct_16:2), 4 tin (12 duct_32:0). Glass needed in total ~102, so ~10 more later. Signalum/enderium dust does NOT smelt in a furnace: use the infuser (shibuichi + 250 redstone, lead-platinum + 250 ender).

- (tick ~595,000) Made 62 electrum (IE metal:7), 32 bronze (TF material:163, +3 in the chests), 6 invar (TF 162). Electrum grit = IE metal:16 (grid gives that, not TF 97). Manufactory iron ingot -> TF material:0 (iron dust, counts as Iron Grit). qmod.craft prints "Refused you lack" at the end of a run although it made everything: trust the counts.

- (tick ~595,400) RULE: qmod.craft(item,meta,n): n = number of CRAFTS, not items (18 -> 108 ducts). Overmade: 108 duct_0:6 (need 15), 18 duct_16:2. Done: 4 of 8 duct_16:6 (chest), 6 of 8 duct_32:0 (chest). Left: 54 glass (chest), 26 electrum + 16 bronze.
  STILL NEEDED: glass 56 (duct_0:9) + 16 (4 duct_16:6) + 8 (lamps) + 1 (duct_32:0) = 81, so 27 MORE glass = 27 lead grit + 54 obsidian dust (~20 left) + 27 pyrotheum (27 blaze powder = 7 blaze rods). Electrum 30 more.

- (tick ~604071) h.bf_io needs h.enter_large() first. Electrum 56 carried (enough for the 14 duct_0:9). Blaze powder now 32, steel carried 36. Next: 27 pyrotheum + 34 more obsidian dust -> 27 glass.

- (tick ~605,400) Glass 64 (54 chest + 10), 17 more needed: 18 pyrotheum + 18 lead grit are ready, only 34 obsidian dust missing = 2x crushjob.visit() (6 obsidian each, 3,500 ticks apart; 21 obsidian in the normal room). 36 steel banked in the normal room.

- (tick ~606,500) Glass 74 (10 carried + 64 chest), 7 more needed (8 pyrotheum left, 14 obsidian dust missing = one more crushjob.visit(), last visit tick 606,100). NO INFUSER in stock: craft it = 4 advanced plating (nuclearcraft:part:1) + bucket + 2 gold + chassis + servo; needed for signalum, enderium and tritium lamps. Filled buckets in stock: 5 tritium, 1 glowstone, 2 oxygen, 1 boron10, 16 creosote. Ender: 5 pearls -> melter 250 mB each. Redstone fluid: melter 100 mB per dust. TE machine :8 = transposer in the normal room.

- (tick ~606,900) MAX ROOM recount (double chests counted once): tough 26, basic plating 2, copper grit 324, lead grit 576, silver grit 88, nickel grit 242, gold grit 64, gold blocks 32, tin dust 235, redstone 241, sulfur 55, platinum dust 204, iridium dust 142, quartz 235, steel blocks 6 (IE storage:8 = 54 steel), charcoal 181, snowballs 16. INFUSER being built: 4 advanced (16 tough + 16 redstone + 4 basic) + chassis (1 tough + 4 lead + 4 steel) + servo (2 ferroboron + 2 redstone + 3 steel + 1 copper) + 2 gold + bucket.
- ENDER: no pearls. 5 enderium need 1250 mB = 5 pearls; pearl = 26 obsidian + redstone block (miniaturization), or 5 enderio:item_material:62.

- (tick ~609766) infuser carried: 1. Advanced plating 0.

- (tick ~615,300) GLASS DONE: 81 in the normal-room chests (56 duct_0:9, 16 duct_16:6, 8 lamps, 1 duct_32:0). 6 obsidian dust left. Infuser crafted, being placed at [4101,41,5] in the normal room (power duct (4102,41,5) beside it). AF: h.alloy((item,meta,n),(item,meta,n)) loads exact amounts, h.alloy() empties it. Shibuichi = 3 copper + 1 silver grit -> 4; lead-platinum = 3 lead grit + 1 platinum dust -> 4 (600 ticks per craft).

- (tick ~617,300) INFUSER PLACED [4101,41,5] normal room, powered. Carried: 8 shibuichi (nuclearcraft:alloy:7), 8 lead-platinum (nuclearcraft:alloy:9). NEXT: 1,250 mB redstone -> 5 signalum; 3,000 mB redstone for 15 ducts in the transposer (43 redstone in the melter, 100 mB each); 1,250 mB ender -> 5 enderium.

- (tick ~626,100) Melter emptied (sulfur voided with g.configure(MEL,'empty_tank',0)); it now makes redstone: 43 redstone -> 4,000+ mB (180 ticks each). fluid.draw(p,'edstone',n) / fluid.pour(p,'edstone',n) move buckets. Infuser: 2,000 mB redstone + 5 shibuichi loaded (~600 ticks each); 3 shibuichi + 8 lead-platinum carried. Melter keeps ~2,300 mB redstone for the transposer step (3,000 mB needed for 15 ducts).

- (tick ~629,400) 15 duct_0:7 carried (5 signalum used). NEXT for the ducts: 5 enderium = 5 ender pearls (130 obsidian + 5 redstone blocks by miniaturization; 11 obsidian in stock), then duct_0:8, then 200 mB redstone each in the transposer. Melter holds 2,300 mB redstone. Pearls are also the catalyst for big miniaturizations.

- (tick ~629,500) Large room: modular machine/injector is NOT in the miniaturization field any more; a TREE (logs (6149,44..45,4),(6148,44,4), leaves y43-48) grows in it: cut it before make_pearl. Crucible (6152,42,5) runs at 61x with the cobblestone generator beside it: h.obs_run(want) makes obsidian without mining cobble. About 15 redstone blocks stand around the pool there (x6145-6149, z8-9): possible source for the pearls, replace with cobble.

- (tick ~648,600) OBSIDIAN IS FAST NOW: h.obs_run(want) with 9 buckets = ~160 ticks per obsidian. 119 carried + 11 in the normal room = 130 (5 pearls). Next: 50 redstone from the max room (5 blocks + 5 catalysts), cut the tree in the field, h.make_pearl x5.

- (tick ~649,900) Climbing steps of treated wood are back at (6151,42,7),(6150,43,6),(6152,43,7) in the large room. 130 obsidian, 5 redstone blocks, 5 redstone, steel axe carried for 5 pearls; the tree in the field is being cut.

- (tick ~651574) field cleared of the tree; ender pearls carried: 0, obsidian left 104, redstone blocks 4.

- (tick ~652,500) MINIATURIZATION FIELD (x6147-6151, y44-48, z3-7) must hold ONLY the shape: the 6 blast furnace blocks at x6147-6148, y44-46, z3 block it. Take them out before make_pearl/make_walls (the blast furnace then stops; put the bricks back when steel is needed). First pearl shape is standing in the field, catalyst redstone already thrown.

- (tick ~653,500) CONFIRMED: with the 6 blast furnace bricks out of the field h.make_pearl works (1 pearl made). The improved blast furnace is now broken up: 5-6 bricks (immersiveengineering:stone_decoration:2) carried; put them back at x6147-6148, y44-46, z3 only when steel is needed.

- (tick ~656092) ender pearls carried: 5. NEXT: melter 5 pearls -> 1,250 mB ender -> infuser with 5 lead-platinum -> enderium.

- (tick ~662060) enderium 4, signalum 3, pearls 1 carried; 2 buckets of redstone fluid carried for the transposer. A bucket moves only 1,000 mB: ender in steps of 4 pearls = 4 enderium. 5th enderium needs 3 more pearls (78 obsidian, 27 redstone + 3).

- (tick ~662,600) TRANSPOSER (TE machine:8) placed at [4101,42,4] in the normal room for the duct steps (powered by duct (4102,42,4), mode fill, 20 RF/t, window slots 36-39). 12 duct_0:8 carried; 200 mB redstone each -> duct_0:4. 2 redstone buckets = 10 ducts.

- (tick ~664146) IN THE NORMAL-ROOM CHESTS: {'duct_0:9': 10, 'duct_16:6': 8, 'duct_32:0': 12, 'glass': 24, 'electrum': 16}. 2 duct_0:8 carried + 3 duct_0:7. duct_0:9 target 14 (13 get cryotheum, 1 goes into energy hatch 7), duct_16:6 target 8, duct_32:0 target 8 (+200 mB glowstone each -> duct_32:2). Next: 78 obsidian + 30 redstone -> 3 pearls -> enderium for the last ducts; 1 redstone bucket for the last 4 duct_0:8.

- (tick ~678783) ender pearls carried 4; melter: ['empty of 16000 mB'].

- (tick ~683049) enderium carried 3, duct_0:8 carried 5 (4 needed), melter: ['1000 mB Destabilized Redstone of 16000 mB']. put() must load from several stacks (a transfer count above the stack size is refused).

- (tick ~683419) NORMAL-ROOM CHESTS: {'duct_0:9': 14, 'duct_0:4 spare': 1, 'glass': 8, 'enderium': 3, 'duct_16:6': 8, 'duct_32:0': 12}. duct_0:9 target 14 reached = True. NEXT: 8 tritium lamps (glass + 1000 mB tritium each in the infuser; 5 tritium buckets in stock, 3 more from the irradiator), duct_32:0 + 200 mB glowstone x8 (1 glowstone bucket = 5; 1 more bucket needed) in the transposer, 26 cryotheum dust = 6,500 mB for 13 duct_0:5.

- (tick ~686672) /work/buck.py: getb(fluid,n) fetches filled buckets by fluid name, bk(), put/drain/wait/tank/cont for machines. Tritium lamps carried 5 of 8, duct_32:2 carried 5 of 8.

- *** (tick ~692350) Q116 PROGRESS IS KEPT PER ITEM TYPE (retrieval, not consumed): carry the full count of one type, g.quest_check(116), put it back. DONE and no longer needed for Q116: 56 magnets, 108 transparent casings, 8 duct_16:6, 8 tritium lamps, machine:5 (the placed maximum room can stay). STILL NEEDED: blockcontroller:0 x1, wallbreakable x20 at once, duct_0:5 x13 at once, energy input hatch :7, fluid input hatch :7 x2, duct_32:2 x8 at once (5 made, stored normal room), blockoutputbus:0, blockinputbus:0.
- Irradiator (9225,47,8): climb [9225,43,3],[9226,44,3],[9227,45,3],[9228,46,4], then right_click works; down g.move([9225,41,4],max_drop=6). g.configure(IR,'empty_tank',3) voids KOH. Holds 10 mB neutrons, 568 B10, 6000 He; DU pile beside it powers it. 3 spare tritium buckets + 2 Li7 in max chest [9229,41,8]. Core has 0 neutrons. fluid.filled() matches the DISPLAY name ('Boron-10'), not the fluid id.
- GLOWSTONE missing: 600 mB for 3 duct_32:2 (transposer takes buckets of 1000). 10 mB neutrons give only 500.

- *** (tick ~745900) Q116 progress also has controller, output bus, input bus DONE. Left: 20 wallbreakable (6 + h.make_walls 16 from 1 iron block), 13 duct_0:5, energy hatch 7, 2 fluid hatches :7 (carried: one :5, one :6, 9 modularium, 3 hoppers; 6 buckets needed), 8 duct_32:2.
- /work/nfs.py: smelt2(jobs,punch,limit) replaces smelt()/works() (the alloy furnace [4103,42,4] and chest [4102,41,4] are hidden behind the transposer [4101,42,4], so works() is refused); to_max(ks), from_nr(ks), worn(), free(). g.transfer(slot) with no `to` = shift-click.
- YIELDS: iron pick 125 hits = 58 redstone + 39 uranium grit + 12 silver + 13 gold grit (1,690 ticks); stone pick ~28-35% iron grit (= dustIron, use it directly in modularium). Steel pick is needed for heat.wheat() (bread).
- The 14 redstone blocks at the large-room pool were taken (12 kept). NEVER pour water buckets at the pool: a source at (6147,42,8) flooded the floor; plugged with cobble. Pool = sources (6145,42,9),(6153,42,9).

- (tick ~749900) HIDDEN CHESTS OPEN from other stands: [4102,41,4] from [4099,41,4]; [4102,41,6] from [4099,41,5]; [4102,41,2] from [4099,41,3]. Contents: 448 uranium grit, 24 planks, 40 iron ore pieces, 10 empty buckets, 57 gold grit, 1 filled bucket. Q116 walls (20) DONE, 22 walls carried.

- *** (tick ~750100) Q116: only 13 duct_0:5 and 1 energy hatch 7 LEFT (8 duct_32:2 done; 400 mB glowstone still in the transposer: void it before cryotheum). ROUTE = quest chain: Q112 chicken spawn egg (miniaturization) -> Q110 egg -> Q109 cow spawn egg -> Q107 milk (cow on a barrel) -> Q106 slime block (mushroom + 1000 milk in a barrel, 20 balls needed). Blizz: Q119 powder -> Q123 -> Q125 rod.

- PLAN (tick ~750100): (A) CRYO: tome_experience (max chest) stores player XP -> transposer extract = experience fluid? -> 2 snowballs + 200 exp = 1 blizz powder; 26 powder + 13 redstone + 13 snowballs = 26 cryotheum -> melter 6,500 mB -> 13 duct_0:5. (B) SLIME: garden cloche(s) (4 glass, IE material:26, 2 treated wood, iron component; also Q163) grow hemp on dirt -> 3 fibre = string, 4 string = wool; wool needed 74 (chicken) + 84 (cow) + 15 (3 mushrooms); ~75 brown dye (cocoa on jungle logs).

- *** (tick ~751800) EXPERIENCE WORKS: hold the tome, g.use() repeatedly stores player XP; transposer [4101,42,4] configure(TR,'mode','extract') (h.free_hand() first), tome to slot 36 -> 20 mB per XP. Tank now 10,000 mB experience, tome keeps 391 XP. Then mode 'fill': 2 snowballs + 200 mB -> 1 blizz powder (800 ticks each).

- *** (tick ~753100) Q119, Q123 DONE (171 quests). Precipitator (TE machine:14) at [4101,44,6] on duct (4102,44,6): water by bucket from stand [4099,41,5] right_click([4098,41,8],face='north'); 500 mB -> 4 snowballs. Q125 = 1 blizz rod (2 powder + 1000 O2 in the infuser [4101,41,5]).

- *** (tick ~831100) Q125 DONE (172 quests). Q116: 13 duct_0:5 DONE, ONLY blockenergyinputhatch:7 LEFT. Hatch 2 + 4 repeaters are made (normal chests); to go: hatches 3-6 = 4 slime balls + repeater + 3 redstone blocks each, hatch 7 = 4 slime + duct_0:9 (1 left, KEEP) + 3 redstone blocks. 20 slime balls, 15 redstone blocks (4 in chest + 107 redstone).
- Module names: qmod is not a file, it is `q` imported in auto.py; after `from nfs import *` it is there. smelt2 takes a list of plain (item,meta) keys. tank(p) returns text. Before right_click on a machine: h.free_hand(), a filled bucket in the hand is poured back. lava_nf (in smelt2) turns carried empty buckets into lava buckets.
- 4 experience buckets in the normal chests; transposer holds 500 mB cryotheum; ~15 redstone powder -> rest as above.

- *** (tick ~850800) Garden cloche (IE metal_device1:13) crafted -> Q163 (check the quest state). ENGINEER'S WORKBENCH is carried/in the normal chests (place it on the large-room floor at [6149,40,6] face up from [6149,41,5], pick it up after use). With the "components" blueprint in slot 0 the OUTPUTS are slots 1-5 and the INPUTS slots 6-10. Blueprint components + 2 spare vacuum tubes (material:26) are carried.
- Plug (6147,42,8) removed (no leak), h.cobble works again. Iron mesh is in the workshop sieve: 76 sand = 5 aluminium pieces. 130 hemp seeds in the workshop chests, 3 in the large room, 3 in the normal room. ~64 iron grit + 64 iron ingots in the normal chests. Large double chest opens from [6152,41,6].
- WOOL PLAN: hemp in the cloche(s): 12 fibre = 1 white wool; ~173 wool.

- *** (tick ~855200) Q163 DONE (173 quests). CLOCHE stands at [9219,41..43,7] in the MAX room (power 16000/16000, TOP only, by ducts (9220,42..44,7),(9219,44,7) from the live network (9221,42,7)); stand [9218,41,8] to use it. Window: slot 0 soil (dirt), 1 seed, 2 fertilizer, 3-6 output. Buckets do NOT fill it: water must be pushed in by a neighbour -> nuclearcraft:water_source (4 basic plating part:0 + 2 tin + 2 water buckets) next to its foot. Stair of treated wood at (9219,41,9),(9219,41..42,8). The branch (9225,44,6..7) has no power.

- *** (tick ~862900) CLOCHE WORKS: water_source at (9219,41,8) = the BACK of the cloche (it faces north); water enters only from the back, power only from the top. Stair removed. Use it from stand [9218,41,6] or [9220,41,6]. Hemp seed + dirt loaded.
- Manufactory [4103,41,5] is hidden by the transposer [4101,42,4]: mine it (h.hmine), use h.manufactory, put it back with chem.put('thermalexpansion:machine',[4101,42,4],meta=8). 12 graphite dust left. smelt2 turns carried empty buckets into lava buckets: bank buckets first.

- (tick ~894800) /work/cloche.py: cloche.run(want) collects hemp fibre in the max room (~64 fibre per 4,000 ticks), cloche.collect() empties it once. WOOL: 3 fibre = 1 string, 4 string = 1 white wool. DYES: beetroot (cloche, beetroot seeds in W2) = red dye -> use RED mushrooms (5 red wool + 2 logs) instead of brown; orange = red + yellow; light grey/grey = black + white (bone meal); brown = cocoa (5 in the max room, grow on jungle logs), 64 needed for the cow.

- *** (tick ~950200) FIELD SIZE, FINAL: 4 projectors in the large room (4 from the centre) = ONLY 3x3x3 (x6148-6150,y44-46,z4-6), rim empty. A full 5x5x5 chicken shape there did NOTHING. 5x5x5 shapes (chicken, cow, sheep, pig, machine-large...) go in the MAXIMUM room (13 wide), projectors 6 from the centre [not yet confirmed]. Shapes module: /work/shape.py pl(cell,meta), go(p), field().
- DYES: drop items into the pool from stand [4099,42,6] (turn [4098.5,41.3,7.5], drop, wait 120, pick_up): charcoal dust -> black, sulfur -> yellow. Beetroot -> red dye. Chicken needs 64 white, 6 orange(1), 2 red(14), 2 black(15) wool + pearl.

- *** (tick ~958300) 5x5x5 FIELD CONFIRMED IN THE MAX ROOM: projector pair 12 apart (z1 and z13) answers "Missing field projector at 6,0,-6": spacing 12 = the bigger field, 4 projectors 6 from the centre. Max room interior x9217-9229, y41-53, z1-13; clear only at y49-53. PLAN: centre (9223,y,7), projectors at y50: N (9223,50,1), S (9223,50,13), W (9217,50,7), E (9229,50,7); field x9221-9225, y49-53, z5-9. Treated wood deck at y48, stairs along the east wall from irradiator stand [9228,46,4]: (9229,46,4),(9229,47,5),(9229,48,6),(9229,48,7).
- /work/proj.py: wallput(cell,north) sets a projector against the N/S wall facing the centre (stand in the EAST neighbour cell, x offset .30-.36, click the corner of the floor block). Facing = my aiming direction. All 4 projectors taken from the large room: put them BACK there (or make 4 more) before the next pearl/wall/tunnel tool. One white wool left at (6147,48,7).

- *** (tick ~962700) 5x5x5 FIELD STANDS in the max room: projectors N (9223,50,1), S (9223,50,13), W (9217,50,7), E (9229,50,7), all facing the centre (/work/proj50.py: deck(), down(), spin(k), face(); wrench on the TOP face turns a projector horizontally). Checked area = x9220-9226, z4-10 (rim included), y from 48 (projector y - 2). RECIPE CELLS x9221-9225, y48-52, z5-9. Floor under it must be y47. The fission reactor corner (x9220-9221,z4 and x9220,z5, y48+) had to be removed (reactor is off).

- *** (tick ~967900) Q112 DONE (chicken spawn egg). HOW TO BUILD A 5x5x5 in the max room: floor y47 (treated wood; ducts at x9225), arms at y48 on x9223 / z7 (stand y49). Always ask first: msgN() (north projector, from [9223,49,3]) must say "Recipe for: ...". ORDER: back row z9 first incl. both corners; ring y49/y50 from inside [9223,49,8] with the CORNERS FIRST (or from [9223,49,11]); leave (9222,49..50,7) open as the exit; front parts from [9223,48,4..6]; top layers from a deck / 2 temporary steps (9223,48,4),(9223,49,4) (remove them). Throw the catalyst from [9223,49,3] to [9221.6,48.1,5.6].
- 16 reactor blocks removed from the fission reactor corner (9 fission_block, 3 cooler:6, 2 cell_block carried). Falling into (9222,45,10): get out with proj50.pillar(2). /work/shape.py pl() places by neighbour faces.

- (tick ~968500) CLOCHE ACCESS: the duct line x9222 splits the max room. cloche.cross(): [9224,42,3] -> jump [9222,43,5] -> drop [9221,41,5]; the cloche is in reach from there. The chicken roams on the max room floor (east half): collect its eggs (Q110) with g.pick_up. NEXT: 64 brown wool for the cow = cocoa on jungle logs (5 beans in the max room, 1 jungle sapling in the large double chest, 29 bone meal in the max chest z8).


## UPDATE tick ~993,000
- Q112 and Q110 DONE. One egg carried: KEEP it, it is the catalyst for the cow (Q109).
- West pocket of the max room: from [9222,43,5] -> [9221,42,6] -> [9220,41,6] -> [9218,41,6] -> [9217,41,5] -> [9217,41,2]. Chicken lives at about [9217,41,2]. Blocks (9217,42,2..4) removed. [9221,41,5] itself is a dead end.
- Cocoa: checked all chests (max, normal, hidden, large, workshop): 0 beans. Source = sieve, STRING mesh (in h.SV now), sand, 3% per sand. 66 sand gave 0.
- Jungle trunk (9223,48..51,7), 4 logs, inside the 5x5x5 field on dirt (9223,47,7): plant cocoa on its sides, REMOVE before the cow build. 4 jungle saplings carried.
- Plan: gravel h.cobble(n,'exnihilocreatio:hammer_iron') -> h.ws_crush('minecraft:gravel',n,1) -> h.sift('minecraft:sand',0) -> cocoa -> brown dye (64 brown wool).
- lcount([keys]) leaves me in the normal room.

- tick ~1,006,000: sifting gave cocoa; bone meal = +1 age per click, ripe pod (age 2) = 3 beans. 16 pods planted on the trunk (list in /work/pods.json with planting tick), 16+ beans carried. Ripe naturally after ~14,000 ticks; harvest from the deck sides.
- Wool to make: 64 brown, 13 light grey, 3 grey, 2 black, 2 white (cow) + 15 red/brown for mushrooms.

- *** tick ~1,092,300: cow (Q109) BUILT and spawn egg obtained (cow.py = whole layout + rows()). Method: layer 0 from the front, y49-50 from inside, then a wood pillar (9223,48..49,4) + step (9223,50..51,5) for y51/y52; remove the wood; msgN(); throw egg from [9223,49,3].
- pack.py: pack() makes fibre -> string -> white wool anywhere (2x2 grid). Bring TREATED WOOD before building.
- NEXT: release the cow where a bucket reaches it -> milk bucket Q107 -> 1000 milk in a barrel + red/brown mushroom -> slime block Q106 (3 needed). Red mushroom = 5 red wool + 2 logs, catalyst wheat seeds, 3x3x3 field (4 projectors in the max room now).

- *** tick ~1,096,000: Q109, Q107 DONE (175 quests). Cow and chicken live loose on the max-room deck; a bucket on the cow = 1 milk bucket at once. 3x3x3 recipes ALSO work in the 5x5x5 field (mush.py build()+cast(): red mushroom), so the projectors may stay in the max room.
- Oak tree: sapling on dirt (9223,47,7), h.grow(25) from [9223,48,5] 1-2 rounds = tree (~150 ticks each); cut leaves + logs, field must be empty before a build.
- NEXT: 3 red mushrooms + 3 milk buckets carried -> barrel [4101,41,3] (normal room): milk, then mushroom -> spawns 4 slimes -> balls (20 needed for hatches 3-7) + slime block Q106.

## PLAN from tick ~1,099,000 (177 quests; Q109,107,106,116 done, blueprint in chest N1)
Q113 diamond = High Impact Compactor, 13x13x13, only fits the MAX room (x9217-9229,y41-53,z1-13). Cells '.' of the layout are ignored, so chests/cloche may stay; core 5x5x5 = x9221-9225,y45-49,z5-9, arms on the centre lines. Its centre L = compactmachines3:machine:5 = a SECOND maximum machine is needed (the first one is the room itself).
SECOND MAX: 98 walls hollow 5x5x5 + glitched4 centre + pearl. glitched4 = giant + 64000 sewage (512 RF/t). giant = 20 walls + 6 glitched3 + casing:0 + pearl (3x3x3). glitched3 = large + 32000 sewage. large = 98 walls hollow 5x5x5 + pearl.
Totals: ~706 walls (22 in N1) = 43 iron blocks + 86 redstone; 8 pearls = 208 obsidian + 8 redstone blocks; 256 poop (sewage buckets).
IRON: thermalfoundation:tool.pickaxe_constantan = 275 iron grit (100% per hit). REDSTONE: iron pick 42%, electrum pick 100% (100 uses).
Diamond pick drops: 0.069% bedrock chunk, 1% diamond nugget. Bedrock = 9 chunks in the compactor (5M RF), bedrock pickaxe Q5 = 3 bedrock + 2 diamonds (27 chunks!). So the compactor must stay usable for a long time.
stock2.json = full chest count of tick 1,098,847 (N0-4 normal, H2/4/6 hidden, L large, M max).

- *** tick ~1144362: SECOND MAX in progress. 43 iron blocks made; /work/field.py: walls(n) (iron block + redstone -> 16 walls) and pearl() run in the MAX-room field (projectors stay there; start on the deck). walls carried: 688 + 22 in N1.
- Injector checked at tick 1,099,154: tank 0, capacitor 1,000,000 RF, ready. ~32 lava buckets lie in the normal-room chests (use them for obsidian: h.obsidian() in the large room). Normal chests are nearly full: store surplus in the max room (9229,42,5) and (9229,42,8).
- NEXT: redstone for 8 redstone blocks (iron pick 42% / electrum pick 100%), 208 obsidian, 8 pearls, 6 hollow cubes of 98 walls = 6 large machines, 256 poop -> sewage.

- tick ~1181127: ALL walls made (~710; most in max chest (9229,42,5), 42+22 in the normal chests, 6 carried). 8 redstone blocks + ~84 redstone carried for the 8 pearls. Obsidian carried: 208 of 208 (h.obs_run(want) in the large room, ~155 ticks each). Way to the pour spot is by [6149,41,5],[6149,41,7],[6150,41,8],[6151,41,8] (6150,42,7 is blocked).
- 1 fresh electrum pick carried (100 redstone). Electrum: gold grit + silver grit in the 2x2 grid -> 2 dust (IE metal:16) -> smelt. NO BREAD left: farm wheat soon (loop.cycle also gives the poop).

- *** tick ~1,190,200: 8 PEARLS made (field.pearl()), /work/cube.py WORKS: build() + cast() = hollow 98-wall cube -> Large machine (machine:3) in ~2,100 ticks. Needs 98 walls, 1 pearl, >=8 treated wood, start on the deck. Max-room ceiling is y54: nobody can stand on top of the cube; the roof is placed from the z4 pillar at y52. build(centre=...) for the second maximum is NOT coded yet (glitched4 must go to (9223,50,7) before closing).

- *** tick ~1,201,800: 6 LARGE machines (machine:3) + 2 pearls carried. 58 walls carried, 0 left in (9229,42,5), 42+22 in the normal chests: enough for giant (20) + second max (98) = 118. NEXT: food (wheat), 256 poop (6 x 32 for glitched3, 64 for glitched4) with loop.cycle, then the giant.

- *** tick ~1,220,200: sawmill (workshop [1027,43,2]) now runs on a BASIC VOLTAIC PILE (1.6M RF, all sides out) at (1027,43,3) taken from the max room (9222,42,11): 2000 RF per biomass at full speed. If it runs dry swap in another charged pile (place.lift, ignite.prep(slot,{'north':'out'}), jump on the dirt [1026,42,3], click the sawmill's south face).
- /work/poopjob.py: cycle(8000) = farm + bread + sawmill + bioblend + poop rounds (+2 poop per bioblend). 256 poop needed. 6 larges, redstone, picks lie in max chest (9229,42,5); pearls/treated wood in (9229,42,8). Empty DU + elite pile carried.

- *** tick ~1,328,000: poop 201 of 256. LESSON: bonsai cuttings give NO biomass in the sawmill (planks + sawdust only); wheat 8 -> 1, saplings 4 -> 1 biomass. poopjob.py is fixed (skips cuttings). Trash surplus sawdust/seeds/cuttings with h.trash. NEXT: 6 glitched3 (32 poop each, larges in max chest (9229,42,5)), giant, glitched4 (64 poop).

- *** tick ~1,384,000: h.pool_sewage v3 WORKS (g.use scoops only SOURCE blocks; a throw from [4097,42,6] always turns the WEST cell 4097; it is scooped, a spare water bucket repairs it, the spare is refilled from the middle cell). ALWAYS carry 1 spare water bucket. If the spring is lost: h.sq_water(n,saplings) in the large room gives water, pour into 4097 and 4099. Loose poop in the pool turns new water into sewage.

- *** tick ~1465488: glitched3 carried: 6 of 6, larges left 0, poop 88, bread 40. /work/g3run.py: one() = fill the injector tank with 32000 mB sewage + run one large -> glitched3 (~6,000 ticks, ~4 bread each; 12 buckets + 1 spare water bucket carried); fill(64000) is for glitched4. rest() heals before every trip. NEXT: giant (20 walls + 6 glitched3 + modularmachinery:blockcasing:0 + pearl, 3x3x3 in the max-room field).

- *** tick ~1469399: GIANT machine (machine:4) MADE and carried, 98 walls + 1 pearl + 1 spare casing:0 carried (for the second maximum). field.cube3(layers,key) builds any full 3x3x3. NEXT: 64 poop -> g3run.fill(64000), h.inj_run(meta=4,need=93000) -> glitched4, then cube.build with glitched4 in the centre (9223,50,7).

- *** tick ~1484188: SECOND MAXIMUM MACHINE (machine:5) MADE, carried. Injector tank 0, capacitor 632,960 RF. NEXT: build the High Impact Compactor in the max room (Q113): clear what collides with its layout (x9217-9229,y41-53,z1-13), then place the parts. h.usable(item) counts without the off-hand slot 40.

- *** tick ~1485643: compactor parts recounted: N0 = controller, 2 fluid hatch:7, input + output bus, 8 tritium lamps, 13 duct_0:5, 8 duct_16:6, 10 duct_32:2, 2 casings; L6153 = 56 magnets + 108 casings; energy hatch:7 in (9229,42,5); N1 = 4 walls + blueprint; walls carried: 32 (20 needed). Full count of the max chests in /work/max_now.json. To reach the max room from the large room go through normal() first.

- *** tick ~1493120: CLEARING THE MAX ROOM for the compactor with /work/clearmax.py (PLAN = cell -> part key, targets(), sweep(stands,ys,skip), seen()). Layout rotation 0: controller (9223,47,5) facing north, energy hatch (9223,46,8), output bus (9221,47,7), input bus (9225,47,7), machine:5 (9223,47,7). NC magnets pass energy to neighbours, so a pile at (9222,44,9) under magnet (9222,45,9), on top of the DU (9222,42,9), feeds everything. Never g.move(near=) up there (fell into the west pocket). Pile row x9222 is cut at z7 (walkway x9221-9225,y41-42,z7): cloche and the southern piles are off the reactor line, to be reconnected later.

- *** tick ~1503049: room cleared, ALL compactor parts carried. /work/compbuild.py builds it: fill(ys) from where I stand, put(cell), todo(ys), verify(ys); progress in /work/comp_done.json. Shaft y41-44 done, core y45 in progress. Steps: wood (9224,41,3) -> [9224,42,3] -> [9225,43,3] -> [9226,44,3]; jump [9224,42,3] -> pile top [9222,43,5] for the west side.

- *** tick ~1507246: compactor built up to y47 incl. controller (9223,47,5) facing north (stand [9223,47,3]); y48-53 see compbuild.todo(). compbuild.bridge(start,d,n)/edge()/over() place blocks over a rim. After that: pile (9222,44,9) on DU (9222,42,9) for power, rejoin the pile row at z7.

- *** tick ~1511399: COMPACTOR FULLY BUILT, controller says 'Unpowered High Impact Compactor'. Power: DU (9222,42,9) -> DU (9222,43,9) -> DU (9222,44,9) under magnet (9222,45,9). Pile side clicks: off-hand must be empty (g.transfer(45) in the own window), then g.empty_hand() + sneak-click the face. Next: check that all 56 magnets turn active, load HOP graphite.

- * - (tick ~1,512,400) COMPACTOR POWER: one feed contact gives only ~28k RF/t of the 56k needed (27-30 of 56 magnets active); powered structure NOT yet confirmed. Feed cut: cell (9222,44,9) empty. Charge left: DU (9222,43,9) 11.2M, carried DU 25.6M, (9222,42,12)/(13) 1.6M each. Reactor says "No Fuel": needs TBU. Pile row x9222 is cut at z7, so the reactor line only reaches z4-6; southern piles are not on the reactor.
  Free outside contact cells at y44: (9221,44,6),(9221,44,8),(9222,44,5/6/8/9),(9224,44,5/6/8/9),(9225,44,8). Use 2-3 contacts on different magnets at once.
  Wooden steps (9224,41,10),(9224,41,9),(9224,42,9). Fusion parts in M8u. Pile side clicks need the OFF-HAND empty too: g.transfer(45).

- * - (tick ~1,520,000) PLAN HOP: coke oven loaded with 64 charcoal at tick 1,512,700 (2000 ticks each; drain creosote every ~14 coke), 87 charcoal + 10 coke in L[6147,41,4]. Arc furnace needs 27 reinforced bricks (stone_decoration:2, now the improved blast furnace x6146-6148,y44-46,z1-3) + electrodes (12 HOP ingots); then 126 fibre (M10u) + 14 HOP dust -> 126 HOP ingots.
- stock.gather is broken (melter blocks the stand of works()); punch with loop.nr_punch(tool,n), bank by-products but NEVER the tool.

- * - (tick ~1,587,000) REACTOR REFUELLED: 14 TBU made (13 spare, 100 %), ~370M RF, still OFF. caso.separate() + caso.fuel() work. Piles: (9222,42,12)/(13) 1.6M, (9222,43,9) 11.2M, (9222,42,9)/(10) empty. NEXT: bridge the reactor line past z7 to the southern piles, then lever [9222,42,3] on.

- * - (tick ~1,590,000) REACTOR DOES NOT RUN: controller details say 'Casing Incomplete' because the 16 blocks of the upper corner (x9220-9221,z4 and x9220,z5, y48+) are still out since the 5x5x5 field. Original layout: /work/tall.py; blocks in M3u, M5, M8. Lever left OFF. Ducts (9221,41,6),(9221,42,6),(9221,42,7) placed: reactor line now joins (9221,42,8). The west pocket [9220,41,6..10] is a dead end: leave with normal() + fis.enter_max(). (9221,45..49,5) belong to the compactor.

- * - (tick ~1,592,000) REACTOR CORNER REBUILT (all 16 blocks, y48-53). Bridge for later: treated wood (9225..9227,46,4) from stair [9228,46,4] to [9225,47,4], jump to [9224,48,4], then [9222,48,4] = platform beside the reactor / north of the compactor core.

- * - (tick ~1,597,500) Three more reactor casings were missing on the west side, (9217,42,2..4): put back (a COW stood in the cell; lure it with wheat, 1 carried). Controller still said Casing Incomplete right after; probing the unseen casings next. 5 spare casings carried.

- * - (tick ~1,598,500) *** REACTOR RUNS AGAIN: 'complete', 48 cells, 8,880 RF/t. *** The controller only rechecks its structure when the LEVER is toggled (off, on). Fuel: 13 TBU + the one burning. NEXT: see whether the southern piles charge through ducts (9221,41,6),(9221,42,6..8).

- * - (tick ~1,605,000) Piles (9222,42,8),(9),(10) have WEST=in now (fed by ducts (9221,42,8..10)); reads: regex west=(in|out|non); click order out -> none -> in. One duct line carries only ~1000 RF/t, so (9221,42,6..8) get replaced by basic piles in a chain: 6 east=in south=out, 7 north=in south=out, 8 north=in east=out, all other sides none. Basics come from (9224,42,5),(9225,43,7),(9226,43,7).

- * - (tick ~1,607,800) *** SOUTHERN PILES CHARGE AT THE FULL 8,880 RF/t *** through three basic piles (9221,42,6) south out, (9221,42,7) south out, (9221,42,8) east out. DU (9222,43,9) 25.6M full, DU (9222,42,10) 13M and rising, then z9; reactor ON. Switch it OFF (lever [9222,42,3], both hands empty) when the DUs are full. Identical piles STACK in the bag: count with 'count', not slots.

- * - (tick ~1,609,500) *** DIED in the small room during coke.crush(64) (25 coke) at the crusher, stand [3075,41,4]. *** Corpse there holds the whole bag (tough pickaxe, wrench, IE tools, 5 PSDs, ~29 bread, 25 coke, 5 coke dust, 34 ducts, wood). Get it back: respawn, /teamislands myisland, shaft [771,123,258], quest 142 gives a PSD, small room, g.interact(corpse). Do NOT call coke.crush again before the cause is known. Coke oven: drained, 49 charcoal, running.

- * - (tick ~1,610,300) CAUSE of the death: The Click Machine = two auto clickers (3077,43-44,4) hitting along z4 in the small room. Set them to 'right' (see crushjob.visit) BEFORE any crusher work at [3075,41,4], back to 'left' after.

- * - (tick ~1,610,500) Corpse emptied, all gear back. coke.crush() now switches the clickers itself (safe).

- * - (tick ~1,613,000) Small-room crusher: port (3073,42,2) is only in sight from [3075,41,4] (elsewhere power() reads 0). 32,000 RF = ~17 coke per charge. Decay generator (3073,43,2): the block at (3073,43,3) is spent (lead) and (3073,44,2) is depleted uranium: renew with uranium blocks (IE storage:5; 1 in M8u) via crushjob.renew().

- * - (tick ~1,616,800) Spent lead block (3073,43,3) removed: it blocked the throwing stand of h.crusher_feed; keep that cell EMPTY. 16 coke dust in the squeezer. Plan: full basic pile (down=out) on the crusher port instead of the decay generator (3073,43,2).

- * - (tick ~1,618,800) *** CRUSHER POWER SOLVED: full basic pile (down=out, 1.6M RF = ~800 coke) stands on the port at (3073,43,2) instead of the decay generator (carried). *** All 3 southern DUs full (z9, z10, (9222,43,9)) + 1 DU carried = 102M RF; REACTOR OFF, 8 TBU + 52 % left.
  HOP COUNT: need 26 HOP dust = 208 coke dust (14 for 126 fibre, 12 for 3 electrodes). So far 16 dust in the squeezer + 14 carried. Oven ~1 coke per 2000 ticks, drain with coke.drain(0) every ~24 coke; crush with coke.crush(n).

- * - (tick ~1,619,300) Q225 morphtool needs VANILLA minecraft:dye:2 (thermalfoundation:dye:2 is refused). Way: white wool + thermalfoundation:dye:2 (13 in L[6147,41,4]) = green wool (wool:13), place it, break it with an Ex Nihilo hammer: 12.5 % minecraft:dye:2, 3-4 string back (4 string = 1 white wool; 3 hemp fibre = 1 string). Red dye 1 + blue dye 1 + iron carried for it.

- * - (tick ~1,621,000) *** Q225 DONE (178 quests). *** 4 green wool, 32 string, hammer carried. NOW: /work/cokeloop.py run(want_hop, limit): oven -> drain -> crush -> squeezer; goal 26 HOP dust (IE material:18). Charcoal: 87 more in L[6147,41,4].

- * - (tick ~1,690,700) *** SQUEEZER POWER SOLVED: the carried full DU pile (down=out) stands at (6150,43,3) in the large room instead of the decay generator (carried). *** 25.4M RF left = far more than needed; take it back for the compactor later (PM.lift from [6150,41,6]). HOP dust 7 of 26 carried. To set a pile's DOWN side: hang it on the south wall of the large room (against [6150,43,10] face north) and click from below. One EMPTY basic pile is in the bag. NOW: cokeloop.run(26, ...); about 55 more charcoal needed than the ~97 in stock.

- * - (tick ~1,892,500) HOP dust 18 of 26 carried; charcoal store EMPTY, oven nearly out. Need ~50 more charcoal (logs -> furnace or straight into the coke oven), then cokeloop.run(26) again.

- * - (tick ~1,897,600) CHARCOAL GONE EVERYWHERE (max room too). Oak farm now in the NORMAL room: dirt at (4100,41,5), loop.nr_tree(want,rounds) with the steel axe = 14 logs per 4,300 ticks, saplings grow in number. Goal ~50 logs -> coke oven (takes logs: 900 ticks -> charcoal -> 2000 ticks coke) -> last 8 HOP dust. Fresh max-room chest scan: /work/max_scan2.json. Keep the 6 steel blocks in M10u for the arc furnace.

- * - (tick ~1,909,800) New steel axe (380 uses), 19 saplings, 10 steel left in N1. 46 LOGS in the coke oven since tick 1,909,800 (900 ticks each -> charcoal in the output slot; then put the charcoal back with h.oven_io(n) -> coke). Improved blast furnace is partly taken apart on purpose: 21 stone_decoration:2 stand, 6 are in N4 = 27 for the arc furnace.

- * - (tick ~1,952,600) 46 charcoal in the coke oven (2000 ticks each), 5 coke + 1 coke dust + 18 HOP dust carried; still ~12 logs short. An oak refused to grow once at (4100,42,5): check leaves/logs above it.

- * - (tick ~1,957,800) 16 more logs carried = enough for all 26 HOP dust. Order: cokeloop until the oven's 46 charcoal are coke (~tick 2,045,000), then logs into the oven, then the charcoal back in, then cokeloop again.

- * - (tick ~2,068,500) *** DIED during cokeloop.run (after crushing at ~2,048,500, during or after the 20,000-tick wait in the normal room). *** Corpse holds the bag: ~25 HOP dust, 16 logs, tough pickaxe, steel axe, wrench, IE tools, PSDs, bread. Recovery: respawn, /teamislands myisland, shaft [771,123,258], quest 142 = PSD, then g.interact(corpse).

- * - (tick ~2,068,800) Bag recovered completely (corpse opens as a WINDOW: g.interact(entity number), then g.transfer every window slot). CAUSE: the oak in the normal room grew during a long wait and the lava at (4097-4098,41-42,1-3) burned its leaves and me. RULE: never leave a sapling/tree at (4100,42,5) while waiting; wait with cokeloop.safe_wait(n). 25 of 26 HOP dust, 16 logs carried.

- * - (tick ~2,076,800) *** 26 HOP DUST DONE (carried). *** 8 charcoal in the oven, 8 logs + 4 coke dust carried. NEXT: smelt 12 HOP dust -> 12 HOP ingots -> 3 electrodes; build + power the arc furnace; 126 fibre + 14 HOP dust -> 126 HOP ingots.

- * - (tick ~2,080,000) 12 HOP INGOTS carried, 14 HOP dust in N2 [4098,42,4]. N1 is FULL. No "electrode" blueprint can be crafted: electrodes = metal press + mold:2 (4 ingots each); mold:2 = molds blueprint (steel plate, 3 blue dye, 3 paper) + 5 steel plates + wire cutters. Press should be in the blast room, machine (4103,41,3); way blocked, so: take barrel (4101,41,3) away and right-click with the PSD from [4099,41,4] at hit y .05.

- * - (tick ~2,080,200) BLAST ROOM OPEN AGAIN: barrel (4101,41,3) removed (keep that cell EMPTY), h.enter_blast() clicks from [4099,41,4]. Inside: metal press formed (640 of 16,000 IF; 4,800 per electrode), workbench (2050,41,1), chest W [2049,41,2] = molds blueprint, cutters, wrench, chest E = grits, 23 redstone blocks. PLAN: 5 steel plates (steel ingots N1 + IE hammer) -> mold:2 on the workbench; DU pile from (6150,43,3) with south=out at (2050,43,2) until the press is full, take it away again, h.press_feed 12 HOP ingots = 3 electrodes.

- * - (tick ~2084019) *** 3 GRAPHITE ELECTRODES made (carried). *** mold:2 sits in the metal press. RULE: the press only takes the recipe amount in ONE stack: h.press_feed(item,meta,out,n,size=4). DU pile (24.5M, south=out) carried. NEXT: arc furnace.

- * - (tick ~2,084,300) ARC FURNACE SITE: max room x9225-9229, y44-48, z9-13 (layer rows r -> z 9+r, cols c -> x 9225+c; cauldron at (9227,44,9), hammer its NORTH face). y43 stays free so the chests x9229 open. Parts: M5u, M10u, 6 bricks N4 + 21 standing in the large room, 14 HOP dust N2, 126 fibre M10u. Bulk from the bag goes to M12u [9229,42,12].

- * - (tick ~2,088,300) ALL arc furnace parts carried (27 bricks, metal parts, cauldron, 3 electrodes, DU pile 24.5M). Way up to y44 in the large room: chest [6153,42,5] -> crucible top [6152,43,5] -> [6150,44,5]. Building with /work/arcbuild.py: bottom(), steps(), upper(), missing().

- * - (tick ~2,090,700) Arc furnace 64 of 77 cells placed; rest (rows z11, z10, z9) with stands in the outer columns [9225/9229,44,9..10] (slab floor = block y44). Temporary wood steps at z8: arcbuild.STEPS, remove afterwards.

- * - (tick ~2,092,000) Arc furnace is built MIRRORED (scaffolding (9229,44,9), redstone eng. block (9229,45,9)): cell (9225,45,9) is a compactor WALL, leave it. A free-space scan must not skip 'wallbreakable'.

- * - (tick ~2,092,600) *** ARC FURNACE FORMED *** in the max room (x9225-9229,y44-48,z9-13, front north, mirrored). 64,000 IF buffer, 0 now. NEXT: electrodes in its window, DU pile on its energy port, 126 fibre (M10u) + 14 HOP dust (N2).

- * - (tick ~2,093,300) Arc furnace takes power ONLY at the back (cells x9226-9228, y45, back row) and that row touched the south wall: MOVE IT ONE CELL NORTH (z8-12) so a pile fits at (9227,45,13). Window slots: 0-11 input, 12-15 additives, 16-21 output, 22 slag, 23-25 electrodes.

- *** (tick ~2,103,000) ARC FURNACE FORMED AND POWERED in the max room, x9225-9229 y44-48 z8-12 (front/hammer face north (9227,44,8)); DU pile at (9227,45,13) feeds it (port = back row y45 x9226-9228). Window: slots 0-11 input, 12-15 additive, 16-21 output, 22 slag, 23-25 electrodes. Recipe 9 fibre + 1 HOP dust -> 9 HOP ingots, 819,200 RF. 126 fibre were in M10u, 14 HOP dust in N2.
- The tough pickaxe BROKE at 2,094,000; h.hmine(p,tool) with the bronze pick works, PM.lift needs a tough pick. 9 tough alloy (alloy:1) were in M10u -> craft 2 picks (3 alloy + 2 sticks).
- world()/g.look only shows VISIBLE blocks: never use it as proof that a block is gone.

- *** (tick ~2,105,100) 126 HOP INGOTS MADE (IE material:19) and carried (= 42 diamond nuggets in the compactor, 3 -> 1). 2 tough picks carried. DU pile behind the arc furnace at (9227,45,13) still holds ~13M, furnace idle. NEXT: feed the compactor through several contacts at y44, load HOP ingots.

- *** (tick ~2,108,400) COMPACTOR POWERED STRUCTURE CONFIRMED: controller said 'High Impact Compactor' with 4 DU piles hung under magnets (9222,45,5),(9224,45,5),(9222,45,9),(9224,45,9) (piles at y44, up=out; placed by sneak-clicking the magnet's bottom face). All magnets active = 56k RF/t; ~62M RF was used up in ~1,400 ticks, piles now EMPTY. Status was 'Not enough energy!': the ENERGY HATCH (9223,46,8) is not fed by the magnets -> fill the hatch FIRST (south arm superconductor ducts duct_0:5), then power the magnets.
- 64 HOP ingots are in the input bus (window slot 36!), 62 carried. Way up: [9226,44,3] -> [9225,47,4] -> [9224,48,4]; controller is read from there (needs (9223,48,4) EMPTY); for the core top put wood at (9223,48,4) while standing at x 9224.7, then [9223,49,4] -> [9223,50,5] -> [9225,50,6]. Out of the input-bus hole via [9226,49,7].

- PLAN COMPACTOR ENERGY: (1) reactor on (48.6 % + 8 TBU), DU piles on the line at (9222,42,9),(9222,42,10) [sides 110101: down,up,south,east... n=in s=out] and (9222,43,9),(9222,43,10) [down=in]; ~11,500 ticks for 4 DUs. (2) hatch gets power only through duct_0:5 of the south arm (9223,47,9..13), all cased in: take casing (9223,46,12) out, hang a pile under the duct, fill the hatch, put the casing back. Permanent version: tunneltool (in M8 [9229,41,8]) on the wall (9223,47,14) and a pile outside at the max machine in the normal room. (3) hang DUs under the 4 magnets, run 21 crafts + 2.

- *** (tick ~2,110,300) HATCH FILLED: 21.4M RF went from a DU hung at (9223,46,12) (casing out, up=out) into the hatch line in ~50 ticks; casing put back. Reactor ON since 2,109,480 (8 TBU inside). DU row now (9222,42,9..12), all n=in s=out, the last one fills first. Wait until 3-4 are full, then hang them under the 4 magnets (y44) -> 21 nuggets, output bus (9221,47,7).

- *** (tick ~2,124,000) COMPACTOR RAN: 'Processing...' for ~200 ticks = ~10 nuggets, then 'Not enough energy!': the HATCH HOLDS ONLY ~2M RF (10 nugget crafts or 4 diamond crafts). Magnets need ~200-250 ticks after hanging 4 full DUs before the structure is valid, then burn 56k RF/t: TAKE THE PILES DOWN as soon as the crafts are done. All 5 DUs are ~empty again (one has 1.9M = enough for a hatch fill). Reactor OFF, 86.5 % + ~3 TBU left (~100M RF).
- casing (9223,46,12) of the south arm is OUT (its item fell to [9223.9,47,13.2] inside the arm); 2 spare casings in N2 [4098,42,4]. Permanent feed idea: tunneltool (M8) on wall (9223,47,14).

- *** (tick ~2,126,500) 9 diamond NUGGETS are in the input bus (next run makes the diamond), 1 nugget + 96 HOP ingots carried. The superconductor ring feeds the MAGNETS TOO, so power through the south arm runs everything. PLAN: elite pile (110101) charges at (9222,42,9); tunneltool (M8 [9229,41,8]) on wall (9223,47,14) behind duct (9223,47,13); elite outside on top of the max machine at (4101,43,3), down=out. OPEN covers: casings missing at (9221,49,7) and (9223,46,12); 2 in N2, loose ones at [9223.9,47,13.2] and [9222.7,47.7,7.9].

- *** (tick ~2,127,100) TUNNEL INSTALLED in the max-room wall (9223,47,14), machineside=UP, duct (9223,47,13) + arm casings back. Outside contact = (4101,43,3) in the normal room: the fluiduct duct_16:0 there was REMOVED (only needed for chemical reactor -> crystallizer solution; put it back for that). Place the elite there against the bottom face of (4101,44,3) or the west face of the crystallizer (4102,43,3).

- *** (tick ~2,136,800) Elite pile charged to 102.4M, lifted from (9222,42,9) and PLACED at (4101,43,3) in the normal room (outside contact of the tunnel); it fell to 90.3M right away. Input bus holds 9 diamond nuggets; next: read the controller from [9224,48,4], take the diamond from the output bus (slot 36), Q113. Reactor still ON (58% + 3 TBU).
- Carried for cryotheum: blizz rod, 8 snowballs, 12 redstone (cryotheum = 2 blizz dust + redstone + snowball; rod -> 2 dust by crafting). Q94 needs glowstone FLUID = neutrons (irradiator item came back EMPTY) -> after the escape. Q179 nether wart: witchwater = water barrel + ancient spores (item_material:3, sieve dirt with string mesh); soul sand = sand in witchwater barrel.

- *** (tick ~2,138,700) *** Q113 DIAMOND DONE *** (1 diamond carried). TUNNEL FEED WORKS: elite at (4101,43,3) in the normal room powers all 56 magnets + hatch. One start costs ~71M (magnet buffers) + 56k RF/t; the elite is EMPTY within ~700 ticks, magnets then live on their buffers. Input bus now holds 64 HOP ingots (= 21 nuggets), 32 more carried.
- /work/busjob.py (import as BJ after the star import): core_top(), open_bus('in'|'out'), window(side) (slot 36), close_bus(side), leave_top(), ctl(). OUT side: do not step into the shaft; if in it, leave via [9220,49,7]; close from the rim at z>=6.5, hit [.5,1,.85..95].
- NEXT RUN: elite back to (9222,42,9) (against (9222,42,8) south face), charge to full, place it outside again -> 21 nuggets; then during the SAME run open 'out', take them, take the leftover ingot out of 'in', load 18 nuggets, close -> 2 diamonds. 3 diamonds + 2 sticks = Q115.

- *** (tick ~2,139,700) Reactor had run DRY; 36 Th232 (N0) -> 4 TBU loaded, running again (4 TBU = ~106M RF, about one elite charge). Elite at (9222,42,9) charging from 18.3M at 8,880 RF/t (full at ~2,149,200). Thorium stock is now 2 Th232: punch walls with a STEEL pick (~8% nuclearcraft:dust:3), separator [4102,41,7] (stand [4099,41,5]) dust -> thorium:4, 9 -> 1 TBU, load into controller slot 0.

- (tick ~2,147,300) 23 thorium dust from one TF steel pick (thermalfoundation:tool.pickaxe_steel = 3 steel + 2 plain sticks, 400 hits, ~7,000 ticks) put into the separator [4102,41,7]; with the 2 Th232 in N0 = 2 TBU.

- *** (tick ~2,152,000) 21 nuggets made; 18 of them are IN the input bus (next start = 2 diamonds), 4 nuggets + 33 HOP ingots + 1 diamond + 2 leather carried. Elite EMPTY at (9222,42,9), needs ~100M = 4 TBU. Before core_top(): check for a cow/animal in the cell (9223,48,4) (it blocks the wood). BJ.core_top() returns True/False. When closing a bus from the rim walk only 1 tick at a time (2 ticks fell into the shaft).

- *** (tick ~2,157,400) STEEL = ARC FURNACE: 1 iron + 1 coke dust -> 1 steel, 204,800 RF (iron in slots 0-11, coke dust in 12). DU pile (17M, north=out) hangs at (9227,45,13). 14 steel carried. /work/thjob.py (import as TH): punch(hits), sep_cycle(), refuel() = thorium supply for the reactor; 1 TF steel pick ~ 23-32 dust ~ 3 TBU. Elite charging at (9222,42,9).

- (tick ~2,158,300) stored in max chest M10u [9229,42,10]: leather 2, 33 HOP ingots, wrench, IE hammer + cutters, tough alloy 3, 12 redstone, bronze pick, ~7 PSDs.

- *** (tick ~2,181,000) *** Q115 DONE (180 quests) ***: diamond pickaxe carried (unused). 33 HOP ingots (= 11 nuggets) are in the compactor INPUT bus, 4 nuggets carried. Elite charging at (9222,42,9), 2 spare TBU in the reactor. Outside contact (4101,43,3): anchor casing (4101,44,3) is GONE, hang the elite on the west face of the crystallizer (4102,43,3).
- PLAN: Q153 enchanting table (book = 3 paper + leather [2 leather carried], 2 nuggets, 4 obsidian of 7 in M8u) -> Unbreaking on diamond picks (bedrock chunk = 0.069 % per hit, 27 needed). XP: experience buckets in N2/N3 + tome in N1. Paper: 2 in M5 [9229,41,5]; 4 wood dust + water bucket -> 2 paper.
- Never close a bus with 0 casings in the bag (wood got placed instead); BJ.close_bus now refuses.

- *** (tick ~2,182,500) Q153 DONE (181). Enchanting table at max room [9226,41,7] (stand [9227,41,6]); lapis slot 1, item slot 0, g.configure(P,'enchant',n). Reroll offers = enchant a stone pick with option 1 (1 level). Diamond pick carried has UNBREAKING I (ench id 34). 12 levels left; tome (carried) stores XP: g.use() stores, g.use(sneak=True) gives back. With Unbreaking a diamond pick returns more nuggets (~32) than it costs (27).

- *** (tick ~2,190,900) Q104 bedrock chunk DONE (first chunk after 600 hits). Need 27 chunks + 2 diamonds for the bedrock pickaxe (Q5/Q93). Loop: LP.nr_punch('minecraft:diamond_pickaxe',n) ~14 ticks per hit, 1 % nuggets back; 9 nuggets -> diamond in the compactor, 3 diamonds + 2 sticks -> pick, enchant with Unbreaking.

- *** (tick ~2,243,500) FOOD: small room by hand works: stand [3075,41,4], loop h.grow(20)+h.harvest()+pick_up = 1 wheat per ~290 ticks, 0 health cost; 17 bread now. Health comes back quickly at food 20. Reactor running with 7 spare TBU; elite at (9222,42,9) 53M and charging. 33 diamond nuggets + 1 chunk carried; diamond pick Unbreaking I nearly worn. Compactor input bus still holds 33 HOP ingots (= 11 nuggets). Q165 (hard carbon pickaxe) is doable: 3 nuggets + 6 NC graphite dust + 2 sticks. NEVER punch without bread.

- *** (tick ~2,245,000) Q165 DONE (183 quests). ALLOY FURNACE [4103,42,4] is reachable from ABOVE: normal room [4098,43,4] -> [4101,43,3] -> [4101,43,4] -> [4101,44,3] (treated wood step placed at (4101,43,3)) -> [4102,45,3]. Slots 0,1 in, 2 out. 30 nuggets left. IDEA being tested: diamond picks in the small-room auto clickers (no food cost) for the bedrock chunks.

- *** (tick ~2,247,700) CLICKER PUNCHING WORKS: /work/smallfarm.py (import as SF): powered auto clicker B [3077,44,4] (DU pile [3077,44,3] full, 25.6M, 50 RF/t, speed 5 = 10 ticks per hit) punches with diamond picks for NO food; Unbreaking counts. SF.enter(); SF.load(SF.B); SF.run(ticks) = farm wheat + collect drops; SF.bake(). Clicker A [3077,43,4] has no power yet (pile at (3077,43,5) with north=out would do). DU/elite: hang on (9222,42,9) south face from [9223,41,12], 20 ticks fills a DU.

- *** (tick ~2,255,700) COMPACTOR RUN 2 OK: one full elite = 3 diamonds (27 nuggets) + 10 nuggets (30 HOP ingots) in ONE start. Bus = 1 slot (36). Order: load nuggets, close, lever OFF, elite -> (4101,43,3), wait for 'Missing input item!', take diamonds from 'out', load ingots in 'in', close, wait for 'Not enough energy!', take nuggets. New diamond pick crafted (0 wear); 13 nuggets, 1 chunk carried. ~3 HOP ingots left in the input bus. Elite back at (9222,42,9) charging from 13M, reactor on (~4 TBU left).

- *** (tick ~2,256,200) /work/enchjob.py (import as EJ): EJ.shovels(n) + EJ.unbreak(n) = reroll with wooden shovels (1 level each) until Unbreaking shows up for the plain diamond pick. New diamond pick has UNBREAKING I; 6 levels, 9 lapis left. It goes into clicker B (SF.load(SF.B)), ~31,000 ticks of punching.

- *** (tick 2,258,311) DIED in the small room: slain by the Click Machine. g.pick_up() walked onto the chest top [3073,43,4] in front of the FAST clicker. Fixed in smallfarm.py: SF.arm(False) before every pick-up (SF.collect()). RULE: never call g.pick_up()/move onto the chest top in the small room with clickers on 'left'. Corpse with the whole bag near [3073.3,43,4.3]; pick (Unbreaking I) is in clicker B. Recovery steps as always, disarm FIRST.

- *** (tick ~2269539) Corpse emptied, nothing lost. smallfarm.run() with disarm/collect/arm works.

- *** (tick ~2,288,200) /work/compjob.py (import as CJB): CJB.batch(('thermalfoundation:material',16),27) does a whole compactor batch (elite charged at (9222,42,9) needed, ~71M used, elite is taken back early with ~31M left). An animal in the cell (9223,48,4) blocks the wood step: g.attack it. 5 chunks, 3 diamonds. REACTOR IS OUT OF FUEL: thorium needed. PLAN: clicker A with TF steel picks (thorium dust) powered by a basic pile at (3077,43,5) north=out; clicker B diamond pick.

- *** (tick ~2,289,200) CLICKER A [3077,43,4] is powered too: basic pile (1.6M, north=out) at [3077,43,5] = ~32,000 ticks. It holds a TF steel pick (thorium dust, 400 hits). Second diamond pick (0 wear, NOT enchanted) carried; Unbreaking needs ~5 levels, I have 3 (experience buckets in N2/N3).

- *** (tick ~2,297,000) LESSON: g.configure needs an EMPTY hotbar slot; with a full bag the clickers stayed on 'right' for 5,000 ticks. SF.arm() now trashes junk + frees the hand, and run() stops if re-arming fails. Keep >= 5 free slots.

- *** (tick ~2,306,900) XP: 4 experience buckets poured into the transposer -> tome (36) -> g.use(sneak=True) = level 8. No experience buckets left. Separator has 40 thorium dust (8,000 RF buffer, no reactor power now: check it); 7 thorium:4 carried.

- *** (tick ~2,313,500) First Unbreaking pick used up in clicker B; second one (Unbreaking I) in clicker A at 277 wear. 5 chunks, 15 nuggets, 3 XP levels. Clicker B is free: next a TF steel pick (thorium). Steel: 2 left; 4 coke dust in M12u + 13 iron in M5u -> 4 steel in the arc furnace.

- *** (tick ~2,329,000) /work/pilejob.py (import as PJ): PJ.recharge() refills clicker A's basic pile (empty after ~32,000 ticks; check PJ.level() from SF.ST). Arc furnace made 4 steel (window from [9227,41,13]); NO coke dust left. Reactor on, 3 spare TBU, elite 84M. ROUTINE: SF.run -> SF.bake -> TH.sep_cycle -> TH.refuel -> CJB.batch at 27 nuggets -> craft diamond pick -> EJ.unbreak -> SF.load.

- *** (tick ~2,335,500) CJB.batch ran fully automatic (27 nuggets -> 3 diamonds, elite kept 50M). Third diamond pick being crafted; only 3 XP levels left. 5 chunks.

- *** (tick ~2,348,300) XP SOURCE: /work/xpjob.py (import as XP): smelt spare gold grit (1 XP) / silver grit (0.7 XP) in the normal-room furnaces, XP.unload() stores it in the tome (151 XP now), XP.give() returns it before enchanting. Grit stock: M12 gold 48, M3u gold 64, M5 gold 25; silver in M12, M10, M3.

- *** (tick ~2,356,500) 8 chunks, 3 diamonds, 8 nuggets; both clickers EMPTY (picks used up). Reactor on with ~4 spare TBU. Next: XP.unload(), craft pick, XP.give(), EJ.unbreak, SF.load(SF.B).

- *** (tick ~2,363,400) Diamond pick #4 (Unbreaking I) in clicker B at 301 wear; clicker A empty. 8 chunks, 15 nuggets, tome 162 XP. Next batch at 27 nuggets.

- *** (tick ~2,381,500) 10 chunks, 27 nuggets, elite full: diamond batch #4 now. Pick #4 in clicker B at 1058 wear. N4 is full (gold ingots carried).

- *** (tick ~2,416,000) 11 bedrock chunks, 11 nuggets. 8 coke -> 7 coke dust -> 7 steel (arc furnace pile 16.2M before), 3 TF steel picks punched with TH.punch(400) x3 (~6,500 ticks each, 32 dust per pick) = 96 thorium dust, going through the separator [4102,41,7]. Reactor was out of fuel. 10 gold ingots are in N2, 12 iron left in N4, coke oven is EMPTY (needs logs). CK.crush refuses when the hotbar is full: free a hotbar slot first.

- *** (tick ~2,447,000) 14 bedrock chunks, 10 nuggets after diamond batch #5 (elite 86M -> 30M). New diamond pick crafted, going to the enchanting table and then clicker A (both clickers were empty). Reactor has 7 TBU loaded. Furnace [4098,41,3] smelts 48 gold grit (needs a lava bucket in slot 1; an empty bucket there means NO fuel); tome 135 XP.

- *** (tick ~2,469,000) 15 bedrock chunks, 27 nuggets, tome 167 XP. MISTAKE: SF.JUNK contains LAPIS (dye:4), and trashing SF.JUNK threw away the ~310 lapis I carried, so the last pick went in unenchanted. RULE: keep lapis in N2 [4098,42,4], take 32 just before EJ.unbreak, store it again before any SF.run / junk trashing.

- *** (tick ~2,510,000) 18 bedrock chunks (= 2 of 3 bedrock), 26 nuggets, tome 127 XP. Unbreaking I pick in clicker A at wear 1332. REACTOR OUT OF FUEL again (51 depleted in the output), elite 47.7M. It keeps burning when the elite is full: only refuel shortly before a batch. Plan: 8 logs (M12u) -> charcoal -> coke -> coke dust -> steel (12 iron in N4) -> TF steel picks -> TH.punch -> TH.sep_cycle -> TH.refuel. Oven: h.oven_io(n,item,meta).

- *** (tick ~2,538,000) 18 chunks, 30 nuggets. 20 LOGS in the coke oven since tick 2,536,150 (900 ticks each -> charcoal ~2,554,000; take out and put back with h.oven_io -> coke 2000 each). 8 coke dust + 8 iron -> 8 steel -> 2 TF steel picks -> thorium. 4 iron left in N4, 9 in M5u. LP.nr_tree(want) = ~14 logs per 6,000 ticks; it can leave a SAPLING at (4100,42,5): always dig it up afterwards. Both clickers are disarmed ('right') and empty.

- *** (tick ~2,563,200) Diamond batch #7 done: new Unbreaking I pick -> clicker A. 18 chunks, 3 nuggets, tome 70 XP (gold grit left: M3u 16, M5 25; silver grit M12 = more XP), 26 thorium:4 carried, reactor refuelled with 4 TBU at 2,556,300. Coke oven: 6 charcoal put in at 2,556,265 (14 logs were not burnt yet; check whether they are carried or in the oven).

- *** (tick ~2,627,000) /work/cyc.py (import as CY): CY.runpick(limit_s) = punch with clicker A until its pick is used up, recharges pile A by itself, bakes at the end. 20 chunks, 24 nuggets, pick A was at wear 1296. Pile B [3077,44,3] only 6.5M left (feeds clicker B only). Elite 80.7M. 12 logs + 50 treated wood back in M12u / M8u. Coke oven: 6 coke should be ready.

- *** (tick ~2,636,600) 21 bedrock chunks, 31 nuggets, clicker A empty, 2 TBU worth of thorium being loaded, diamond batch #8 next. 6 more chunks needed (27 = 3 bedrock), then keep 2 diamonds and make the bedrock pickaxe (Q5/Q93).

- *** (tick ~2,639,000) RULES: (1) CJB.batch / BJ.core_top NEEDS treated wood CARRIED (step block): keep 30+ in the bag. (2) The coke oven stops when its creosote tank is full (12,000 mB): CK.drain(0) with 4-5 buckets carried and no lava bucket. Drained at 2,638,900; 6 charcoal inside -> 6 coke at ~2,651,000. Reactor got 6 TBU at 2,636,700. M8u has 32+ treated wood, 10 buckets.

- *** (tick ~2,685,000) CY.cycle(limit_s) = whole round: diamond batch (needs 27 nuggets, elite >= 82M, treated wood carried), craft + Unbreaking, load clicker A, punch until used up. Was 22 chunks, 39 nuggets, elite 102M, reactor empty before this round. 6 coke should be ready in the oven; iron 4 (N4) + 9 (M5u); 2 steel carried.

- *** (tick ~2,748,700) ELITE PILE MISSING after diamond batch #10 (batch reported elite 0): not carried, not at (9222,42,9), not at (4101,43,3). Clicker A's basic pile is CARRIED (empty), pick A at wear 46, clickers disarmed. 22 chunks, 12 nuggets. CY.runpick now stops when a recharge fails.

- *** (tick ~2,749,700) ELITE PILE LOST (searched every room and chest; it most likely lay on the floor after a failed pick-up and despawned). REPLACEMENT: DU piles, 3 in M5u [9229,42,5] (empty, 25.6M each) + one in the small room (6.5M) + one at the arc furnace; set north=in with IG.prep before hanging one at (9222,42,9), down must be out for the outside contact (4101,43,3). A cold compactor start costs ~54-71M, so 2-3 full DU one after the other; magnets keep their buffers. New elite recipe: [[1,2,1],[3,3,3],[1,4,1]], 1 = plateElite (nuclearcraft:part:3), 2 = Mg ingot, 3 = DU pile, 4 = copper ingot. RULE: after lifting a big pile check g.count at once and pick it up before doing anything else.

- *** (tick ~2,786,500) 23 chunks, 20 nuggets, clickers EMPTY; 7 nuggets short of the next diamond pick. DU pile hangs at (9222,42,9) charging (2M). INSIGHT: a diamond pick drops ~1,300 TINY COAL = 160 coal (8 -> 1) = 160 coke: DO NOT TRASH it any more, craft to coal, coke oven (1800 ticks each), use for steel (1 dust each) and HOP dust (8 dust each). HOP: 3 ingots = 1 nugget in the compactor; 3 ingots in N2, ~3 in the input bus. PLAN: ~120 coke dust from logs -> 15 HOP dust -> smelt -> 15 ingots -> 5 nuggets. 65 gold grit in L[6147,41,4] for XP.

- *** (tick ~2,830,000) REACTOR STOPS WHEN 64 DEPLETED FUEL FILL ITS OUTPUT: right-click [9221,42,3], transfer slot 1 out (64 stored in M10 [9229,41,10]). DU piles for the compactor: north=in (PJ.IG.prep(slot,{'north':'in'},DU) right after fis.enter_max) -> 80,000 RF/t at (9222,42,9); with north=out only 1,000 RF/t through the duct. CJB.VE=DU makes CJB.lift/hang work with DU piles. SF.JUNK no longer contains tiny coal (keep it for coke).

- *** (tick ~2,870,000) /work/ovenjob.py (import as OV): OV.tend() = empty/drain/reload the coke oven (carry 4 buckets). Reactor lever is OFF (3 TBU inside) to save fuel; 3 full DU piles (2 carried, 1 at (9222,42,9)) = 75M for the next batch. 48 logs + ~59 charcoal carried -> coke -> dust -> 15 HOP dust. Slow chip damage while waiting: keep food >= 18 (regeneration covers it).

- *** (tick ~3,199,500) SQUEEZER POWER: a DU pile (24-25M, down=out) now stands at (6150,43,3) in the large room. Place/lift it from ON TOP of the treated wood platform: g.move([6150,44,5]) works directly. 132 coke dust going through -> 16 HOP dust. Then: smelt to HOP ingots, 21 ingots + 20 nuggets = 27 nuggets -> next diamond pick. TAKE THE DU BACK before the compactor batch (it holds a third of the energy).

## tick 3,312,000: 27 of 27 bedrock chunks carried
- /work/dubatch.py (DB): batch(item,n) runs the compactor from several DU piles (carried); one batch uses about one pile (25M). grab_charging(), grab_squeezer(), dus().
- Plan: 27 nuggets -> 3 diamonds, reactor refuel (empty at tick 3,270,000), 27 chunks -> 3 bedrock, bedrock pickaxe (3 bedrock + 2 diamonds as sticks), Q5/Q93, Q92.
- hmine needs nuclearcraft:pickaxe_tough in the bag. DU pile for the IE squeezer: from [6150,44,5] against (6150,43,2) south, hit [.1,.1,1], sneak.
- *** (tick ~3,337,300) COLD START: 56 magnets take ~71M RF before the compactor runs; one DU pile is only enough while the magnets are still warm. A paused job is NOT lost: the 9 chunks were still in the input bus. PLAN: 3-4 full DU piles, all 27 chunks in one load, piles one right after another (DB.run). TJ.refuel crafts, so it must start in the normal room (fixed). Fuel: 9 thorium:4 = 1 TBU = 26M RF.
- *** (tick ~3,366,800) Every DU pile used at the compactor contact (4101,43,3) needs down=out (the arc furnace pile had down=in and gave nothing). DB.total() = energy of all carried piles (equal piles stack).
- *** (tick ~3,370,500) 2 BEDROCK MADE and carried, 9 chunks + 3 diamonds carried. 4 full DU piles (102M) gave 2 bedrock from cold. NEXT: ~3-4 full piles again, 9 chunks -> 3rd bedrock, then bedrock pickaxe [1,1,1],[0,2,0],[0,2,0] with 2 diamonds. Arc furnace pile was taken from (9227,45,13): put one back for steel. To set a DU pile down=out: hang it on (6150,43,10) north face in the large room, click from below.
- *** (tick ~3,376,700) ARC FURNACE needs its pile at (9227,45,13) with north=OUT (charging place needs north=IN): PJ.IG.prep(slot,{'north':'out'},DU) first. Reactor empty again (9 depleted inside). A failed lift at the charger drops the pile on the floor: collect at [9222,41,11] (DB.grab_charging does it now).
- *** (tick ~3,397,200) BEDROCK PICKAXE CRAFTED and carried (never lose it). Q5 -> Q93 -> Q92 (break a log, needs Q93 + Q66, Q66 done). 4 DU piles carried (~51M).
- *** (tick ~3,397,500) Ran /gamestage add @s freedom (link from the Q5 reward). 4 DU piles stored in M10u [9229,42,10]. NEXT: dig out of the shaft [771,123,258] with the bedrock pickaxe, break a log under the open sky (Q92).
- *** (tick ~3,398,100) SHAFT OPENED to the west: bedrock (770,123-124,258),(769,123-124,258) mined. Outside = open air, shaft hangs at y123, forest ground y76-83 (nearest logs (768,76,253),(783,77-79,263)). Way down: pour water at the opening and swim down the waterfall. Stage freedom is unlocked.
- *** (tick ~3,399,306) DIED outside: drowning damage in the 47-block waterfall (sinks 10 blocks per 100 ticks, air lasts 300) + creeper. CORPSE with the BEDROCK PICKAXE, diamond, 5 nuggets, tome, axe, PSDs lies near (768,70,261) in dim 0 below the shaft. Waterfall column (769,258) from y123 to y76 stays. RULES: arrive with full health, rest and eat on the treetop (y76) before walking down, watch for creepers.
- *** (tick ~3,401,000) *** ESCAPED: Q92 DONE, 186 quests completed ***. Everything recovered from the corpse at (773,69,294), dim 0. Bedrock pickaxe, 1 diamond, 2 bedrock, 5 nuggets, 5 PSDs, 2 water buckets carried. Outside: forest ground y69-70 below the shaft [771,123,258]; way down = waterfall column (769,258) (costs ~10 health, get out of the water at once, rest). Way back up: /teamislands myisland + advance 80. PSD enters the rooms from anywhere.
- NEXT: remaining quests, see the list printed from g.quests; pearl on the Q146 island now allowed (stage freedom).

## PLAN AFTER THE ESCAPE (tick ~3,401,420; Q1, Q5, Q92 done and claimed)
- Q177 pufferfish: fishing rod at open water. Q114 menril sapling = oak sapling in 1000 mB liquid ender (4 pearls: endermen at night); then Q117 (book + 2 menril chunks).
- Nether (portal: 10 obsidian + flint and steel): Q94 glowstone dust, Q179 nether wart (+4 iron, 4 obsidian), Q181 3 wither skulls -> Q182 nether star -> Q183. Q95 end stone = glowstone dust in a barrel fluid, or sandstone in the infuser.
- Q139 radaway (2 bioplastic, infuser), radaway_slow, golden apple (N0), golden carrot (8 gold nuggets + carrot). Q131 rocket workbench = 4 compressed steel, table, 2 levers, advanced wafer, redstone torch -> Q128 Moon, Q129 Venus, Q130 Mars.
- Q148 emerald block (9 emeralds, or 26 slime blocks + boron block). Q146: pearl from the hut roof. Ores can be mined normally now: iron, coal, redstone, diamond at y5-12.
- Danger: skeletons, zombies, spiders in the caves/dark forest to the west (x725-736).
- /work/outside.py (OUT.home()): from outside use this, NOT normal() (normal only works from the shaft or inside the rooms).
- *** (tick ~3,408,000) FISHING WORKS in the normal room pool: /work/fishing.py (FI.fish(ticks, ('minecraft:fish',3))), stand [4099,42,6], aim (4098,41,7), ~700 ticks per catch. Waiting for a pufferfish (Q177). Rod = 3 sticks + 2 string.
- *** (tick ~3,410,000) Q177 pufferfish DONE = 187 quests. Carried from fishing: saddle, cod, salmon (food), rod.
- NEXT: Q139 (radaway + radaway_slow + golden apple [N0] + golden carrot), then Nether portal for Q94/Q179/Q181.
