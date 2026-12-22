# PS2 Slim SCPH-90000 case for 3D printing

Replica of the original case (230 × 152 × 28 mm with feet), without Sony logos. It takes the original motherboard, power supply, disc drive and fan.

![Original console on the left, model on the right](images/original_vs_model.png)

**It has not been printed or assembled for real yet.** Fit and assembly have only been checked on the computer. Print the test first.

**[Download](https://github.com/osirisnasbre/ps2-slim-90000-case/releases/latest)**: one small ZIP for each bed size.

## 1. Safety
- The power supply inside the console carries mains voltage and can hold a dangerous charge after it is unplugged. **Unplug it, wait at least 10 minutes, and even then do not touch the power supply board or its solder side.**
- Never power the console with the case open, or on the test plate.
- Two case screws pass through the power supply board. Use only the listed length and head size, without washers, and fit the covers over them.
- Ordinary PETG, ASA and ABS can burn, and this case has no electrical safety certification. V-0 (flame retardant) filament is safer. Do not leave the console on unattended, and keep every vent clear.

If you are not used to opening equipment that plugs into the mains, ask someone who is.

## 2. Is your console the right one?
1. The label underneath must say **SCPH-9000x**.
2. The board must be a **GH-072**. The code is printed in orange on its left edge, so you have to open the console to read it (see Safety).

The 90000 was also sold with the **GH-070** board, which does not fit. The GH-071 has not been checked.

## 3. Which version?
| Version | For whom |
|---|---|
| **Normal** (this page) | Choose this one if you are unsure |
| [**With a hard drive bay**](hdd_version/README.md) | You can solder, and you accept that the wiring has not been tested |

## 4. What you need
- About 300 g of PETG or ASA for the case and the test (estimate), and a few grams of dark translucent filament. **Not PLA**: it softens with the heat of the power supply.
- Screws, one steel rod and one pen spring: **[full list with pictures and sizes](PARTS.md)**.

## 5. Choose your files
What counts is the printable area. Use **one** folder only.

| Your bed (mm) | Folder in `3MF/` | Files | The case comes out |
|---|---|---|---|
| 120 to 149 | `bed_120x120` | 26 | bottom and upper in 6 pieces each, lid in 4 |
| 150 to 164 | `bed_150x150` | 18 | bottom and upper in 4 pieces each, lid in 2 |
| 165 to 219 | `bed_165x165` | 10 | bottom and upper in 2 pieces each |
| 220 to 239 | `bed_220x220` | 8 | bottom and upper in 2 pieces each |
| 240 × 210 or larger | `bed_240x210_or_larger` | 6 | in one piece |
| Round, 200 / 220 to 289 / 290 or more | `150x150` / `165x165` / `240x210_or_larger` | | |

| Printer | Folder |
|---|---|
| Voron 0 | 120x120 |
| Sovol Zero | 150x150 |
| Bambu A1 mini, Prusa MINI, Kingroon KP3S, Ender-2 Pro, QIDI X-Smart 3 | 165x165 |
| Ender-3 V2 / V3 SE / V3 KE, K1, Kobra 2, Sovol SV06, Adventurer 5M / AD5X, Neptune 4 | 220x220 |
| Bambu A1 / P1 / P2S / X1 / H2, Prusa MK4 / CORE One / XL, K1 Max, K2, Kobra 3 / S1, Centauri Carbon, Artillery X4 Pro, QIDI Q1 Pro / Q2, Sovol SV08, Neptune 4 Max | 240x210_or_larger |

<sub>Printable areas taken from the printer profiles of OrcaSlicer. Only the plate sizes were compared: nothing was printed on these machines.</sub>

Fewer pieces means a stronger and cleaner case.

## 6. Slicer settings
Open one file at a time. The files hold **shapes and positions, not settings**. If the slicer says it will load only the geometry, accept. Do not rotate or auto-arrange. If the plate is not centred, select everything and centre it as a group.

| Setting | Value |
|---|---|
| Nozzle / layer | 0.4 mm / 0.2 mm |
| Walls / top and bottom | 4 / 5 layers |
| Infill | 25%, gyroid |
| Thin walls | on (or Arachne wall generator) |
| Elephant foot compensation | 0.15 mm |
| Brim | 5 mm, except where the next table says otherwise |
| Skirt | off: the brim replaces it, and some plates have no room for it |
| Supports, when used | normal (not tree), from 45°, Z gap 0.2 mm, 3 interface layers |
| ASA | closed printer, to avoid warping |

**The file name says what is special about it:**

| File | Supports | Notes |
|---|---|---|
| `test`, `test_coupon` | no | the large test plate needs no brim |
| `bottom…` | no | |
| `bottom…__SUPPORTS` | **only from the bed** | "On build plate only": the side holes must stay clean |
| `upper…__SUPPORTS` | everywhere | slow first layer |
| `upper…__SUPPORTS_RAFT` | everywhere | **turn on the raft, no brim**: this piece barely touches the bed |
| `lid` | no | |
| `small_parts` | no | slow (20 to 30 mm/s). Keep the brim off the thin pins of the Memory Card doors if you can |
| `ir_window` | no | dark translucent filament |

`images/plates_<size>.png` shows where every part sits. Before printing, look at the layer preview: nothing should start in mid-air.

## 7. Print the test first
Print only the files with `test` in the name.

**Coupon** (small block with numbered holes)
- Try an original motherboard screw in **1.8** and a case screw in **2.5**. These are the sizes used in the case.
- Good: it turns in by hand with a screwdriver, holds, and nothing cracks.
- Too tight: when you assemble, open the holes of the case with a drill bit, turned by hand, of the size that worked.
- Too loose: your printer is leaving the holes large. Check the flow and print the coupon again.

**Joint test** (two small plates, only for beds under 240 mm): they should slide together from above with light pressure. If they do not, increase the elephant foot compensation.

**Fit template** (if it comes in pieces, fit them together without glue)
- Good: the motherboard lies flat, its 7 screw holes are centred on the posts, the power supply sits on its posts and the drive on its four.
- Slightly tight: clean the hole or the pin with a drill bit or sandpaper.
- Off by more than about 0.5 mm: **stop**. Check that the board is a GH-072 and that a 100 mm part comes out of your printer with 100 mm. If both are right, [open an issue](https://github.com/osirisnasbre/ps2-slim-90000-case/issues) with a photo.

The template does not test the ports, the buttons or the lid.

## 8. Print the rest
- **Upper shell:** prints upside down. A smooth plate makes the left panel glossy, a textured one makes it matte. The floor of the disc bay rests on supports and comes out rough: sand it (220, then 400).
- **Small parts:** "spare" are copies of the ones most likely to break. The rings (0.6, 1.0 and 1.4 mm) set the disc height.
- **If the case comes in pieces:** dry-fit first, upside down on a flat surface. Glue with epoxy, front to back first and then the sides, and let it dry under a light weight. The seam shows as a thin line; sand and paint to hide it.

## 9. Assembly
Take a photo of every cable before you unplug it, and keep the screws sorted by place.

![Where the electronics go](images/electronics.png)

**Take the original apart**
1. Remove the disc and the memory cards. Take out the 6 case screws (some are under the square feet and under the seal) and release the clips.
2. Take out the power supply screw, then the power supply, holding it by the edges, and its plug.
3. Unplug the power button board and the fan. The fan has 3 small screws.
4. Unplug the two front cables of the drive, lift it, and unplug the laser cable. Do not touch the lens.
5. Take out the 7 motherboard screws and lift the board by its rear edge. **Keep the metal shield on it.** If you separate them, you need a new thermal pad.

**Build the new one**
1. Put a 1.0 mm ring on each of the four drive posts of the bottom shell.
2. Motherboard with its shield, front connectors first. 7 screws, without force: if a screw sticks out more than 2.5 mm below the board, do not use it.
3. Drive: hold it tilted, plug in the laser cable, seat the four rubber mounts, plug in the two front cables.
4. Fan: 3 screws, then the cable.
5. Remote control window, then the power button board and its cable.
6. Power supply: plug first, then seat it, then its screw.
7. Upper shell, upside down on a cloth:
   - Memory Card doors: push the pins into their slots from the inside. If they do not go in, open the slot a little with a file;
   - buttons, from the inside;
   - latch, with the pen spring (about 10 mm) on the two small round pins, one on the latch and one on its bracket, slightly compressed, and 2 M3 × 8 screws. Press the eject button: it must come back by itself.
8. Hold the power button with a piece of tape on the outside. Turn the shell over and close the case without pinching any cable.
9. Case screws: start all 6 loosely, then tighten them.
10. Lid: clean the hinge holes with a 2 mm drill bit. Line up the lid, push the rod in from the right, and put a drop of glue on the right end only.
11. Square covers, by number:

![Position of the square covers, seen from below](images/covers.png)

Covers 7 and 8 have no screw behind them: they are only feet. The orange ones are those used with the drive bay and its feet; without the bay, use all 8.

![Case with the lid open](images/lid_open.png)

## 10. First use
1. **Lid switch.** The M3 × 5 screw under the front right corner of the lid presses the switch that tells the console the lid is closed. Turn it until the switch clicks just before the lid closes. **The position of this switch is the least certain measurement of the project**: if the screw misses it, the console will act as if the lid were open. Please open an issue with a photo.
2. **Disc height.** With the console unplugged, put in a disc and spin it by hand. It must not touch the bay or the closed lid. If it touches below, use thicker rings; above, thinner ones. All four must be equal.
3. Turn it on. During the first hour, watch for heat, smell or softening.
4. To open the lid, hold the eject button and lift it. There is no spring pushing it up.

## Differences from the original
- The lid turns on a rod instead of a sprung arm, and has one hook (the second is only the cut-out).
- The Memory Card doors close by their own weight and swing a little higher.
- The holes on the left side, next to the power supply, are closed on purpose, because mains voltage is right behind them. On a real console at least part of that area seems to be an open vent, so watch the temperature.
- Letters are slightly thicker, for a 0.4 mm nozzle. RESET may still fill in. The eject symbol is solid.
- The text of the laser label was not copied.
- The floor of the disc bay has cut-outs for the fan and the lens motor.

## Accuracy
| Part | Source | Expected error |
|---|---|---|
| Outside | 4 photos, scaled with Sony's official size (about 230 × 152 × 28 mm). Compared with a stand made from a real console [1]: height equal, widths within 1 mm, base depth 1.3 mm shorter here | up to about 1 mm |
| Disc bay | 1 small photo | about 1 mm |
| GH-072 holes and outline | 3 photos, with chip and USB pins as rulers. Checked on a picture of another GH-072 board [2], using the 1 mm grid under its main chip: 12 distances agree within 0.7 mm | 0.3 to 0.7 mm |
| USB ports | measured from inside and outside | the two agree within 0.3 mm |
| Drive mounts | photo, with the board holes as a ruler | about 0.5 mm |
| Laser and its rail | maker's drawing (Mitsumi PVR-802W) [3]: disc 7.9 mm above the rail, lens 21.5 mm from the rail | exact for that part, which sellers and users list for the 9000x drive; its height in the case is estimated |
| Fan (NMB BM5913) | part code (13 mm thick) and photo. No maker's drawing found | 0.5 mm in size, 1 mm in height |
| Power supply, from above | two photos | up to 0.8 mm |
| Inner heights (drive, power supply) | estimated from photos | 1 to 2 mm |
| Lid switch | two photos that disagree, and no published measurement found | 2 to 4 mm |

Only the outside size comes from Sony. We found no service manual or drawing for the SCPH-90000 case or board, so nothing here replaces calipers on a real console. The least certain items are the inner heights and the lid switch.

[1] [PS2 Slim stand](https://github.com/xenomachina/3d-models/tree/HEAD/ps2-slim-stand) by xenomachina. The SCPH number is not stated; the photo shows a 9000x. [2] [Board pictures](https://bitbuilt.net/forums/threads/board-scan-ps2-90006-90010.4340/) by Mister M, see `src/measure_scan.py`. [3] [Mitsumi PVR-802W datasheet](https://archive.org/details/pvr-802-w-datasheet).

## Folders
| Folder | Contents |
|---|---|
| `3MF/` | plates ready to slice |
| `STL/` | single parts, already in printing position. `split/` has the cut ones (`2x1` = 2 columns × 1 row). Print 4 of the ring you use |
| `STEP/` | for FreeCAD, Fusion 360, SolidWorks. Parts are in their place in the console. `electronics_reference.step` has the simplified electronics |
| `hdd_version/` | the version with a hard drive bay |
| `viewer.html` | interactive 3D model with every part, including the spring, screws and cables: download it and open it in a browser |
| `src/` | the Python code that generates everything |

## Modifying it
The simplest way is to open the `STEP/` files in your CAD program. To change it through the code (Python 3.12 to 3.14; tested with 3.12 on Linux):

```bash
git clone https://github.com/osirisnasbre/ps2-slim-90000-case.git
cd ps2-slim-90000-case
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd src
python check.py            # fit between parts and electronics
python check_assembly.py   # can it be assembled?
python build.py            # generates STL, 3MF, STEP and plate drawings
python check_split.py      # joints of the split parts
python check_plates.py     # does everything fit on the beds?
python extras.py           # spring, small screws and cables shown in the viewer: any clash?
python viewer.py           # generates the viewer
python parts.py            # generates the parts list
python pack.py             # generates the ZIPs of the release
```

- On Windows, activate with `.venv\Scripts\activate`. The engraved texts use the Liberation Sans font: without it, another font is used.
- Run one command at a time; the first one is the slowest. `build.py` deletes and recreates `3MF/`, `STL/` and `STEP/`.
- Dimensions are in `src/parameters.py`, shapes in `src/case.py`.
- `measure_*.py`, `overlay.py` and `render.py` were used to measure from photos, which are not in the repository.

**Correcting a measurement:** run `python parameters.py` to see every name with the value in use. Create `src/measured.json` with the ones you measured, for example `{"disc_center": [100.0, 9.6]}`, and run the commands again. The origin is the leftmost front screw hole of the motherboard, and height 0 is the top of the board. The most useful ones: `psu_top_z`, `fan_z`, `damper_top_z`, `disc_center`. For the disc height, just change the rings.

Printed it, or measured your console? [Open an issue](https://github.com/osirisnasbre/ps2-slim-90000-case/issues) and say what fitted and what did not.

## Credits
Exterior photos (also in the comparison image): Evan-Amos, Wikimedia Commons, public domain. Interior photos and disassembly: iFixit. Board photos: [atherismods/PS2-Motherboard-Photos](https://github.com/atherismods/PS2-Motherboard-Photos). GH-072 board pictures: Mister M, BitBuilt. Measured stand: xenomachina. Laser drawing: Mitsumi. Official dimensions: Sony SCPH-90000CB manual.

## License
[MIT](LICENSE): use, modify and distribute it, keeping the copyright notice. No warranty.

Fan project, not affiliated with Sony. PlayStation and PS2 are trademarks of Sony Interactive Entertainment.
