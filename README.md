# PS2 Slim SCPH-90000 case for 3D printing

Replica of the original case (230 × 152 × 28 mm with feet), without logos. It takes the original board, power supply, disc drive and fan.

[Versão em português](README.pt-BR.md)

![Original console on the left, model on the right](images/original_vs_model.png)

**[Download everything as a ZIP](https://github.com/osirisnasbre/ps2-slim-90000-case/releases/latest)**

There is also a **[version with a hard drive bay](hdd_version/README.md)**.

**It has not been printed or assembled for real yet.** Fit and assembly have only been checked on the computer. Print the test plate first.

## What is in here
| Folder | Contents |
|---|---|
| `3MF/` | plates ready to print, one folder per printer size |
| `STL/` | single parts; `STL/split/` has the ones cut for small beds |
| `STEP/` | for editing in FreeCAD, Fusion 360, SolidWorks etc. |
| `hdd_version/` | the version with a hard drive bay, with its own files and guide |
| `images/` | drawing of every plate, and comparisons |
| `src/` | Python (CadQuery) code that generates everything |
| `viewer.html` | interactive 3D model: download it and open it in a browser, works offline |

## Check your board first
This case is for the **GH-072** board (the code is printed in orange on the left edge). The 90000 series also shipped with the **GH-070**, which has a different outline and different screw holes, so this base does not fit it. The GH-071 has not been checked.

## Accuracy
| Part | Source | Expected error |
|---|---|---|
| Outside | 4 photos, scaled with Sony's official dimensions | 0.2 to 0.4 mm in general, up to 1 mm in places |
| Disc bay | 1 small photo | about 1 mm |
| GH-072 holes and outline | 3 photos, with chip and USB pins as rulers (standard pitch) | 0.3 to 0.7 mm |
| USB ports | measured from inside and outside, in different photos | the two agree within 0.3 mm |
| Drive mounts | photo, with the board holes as a ruler | about 0.5 mm |
| Fan (NMB BM5913) | maker's part code: 59 × 13 mm; length checked in a photo | about 0.5 mm in size; 1 mm in mounting height |
| Power supply, from above | two photos | up to 0.8 mm |
| Inner heights (drive, power supply) | estimated from photos | 1 to 2 mm |

Only calipers on a real console can remove this error (see [Correcting measurements](#correcting-measurements)).

## Printing: one file per plate
Open the files in order. Every part is already in place and facing the right way: **do not rotate them or use auto-arrange**.
Find your bed size and use **only one folder** from `3MF/`:

| Your bed (width × depth, mm) | Folder | Files | How the case is printed |
|---|---|---|---|
| 120 × 120 to 149 | bed_120x120 | 26 | bottom and upper in 6 pieces each, lid in 4 |
| 150 × 150 to 179 | bed_150x150 | 17 | bottom and upper in 4 pieces each, lid in 2 |
| 180 × 180 to 219 (also 200 × 200) | bed_180x180 | 10 | bottom and upper in 2 pieces each |
| 220 × 220 to 249 (also 235 × 235) | bed_220x220 | 8 | bottom and upper in 2 pieces each |
| 250 × 210 to 255 | bed_250x210 | 6 | in one piece |
| 256 × 256 to 299 | bed_256x256 | 6 | in one piece |
| 300 × 300 to 349 | bed_300x300 | 6 | in one piece |
| 350 × 350 to 399 | bed_350x350 | 6 | in one piece |
| 400 × 400 or more | bed_400x400 | 6 | in one piece |

- If yours is not listed, use the largest folder that fits in **both** directions. What counts is the printable area, not the size of the plate. Height needed: 30 mm.
- `images/plates_<size>.png` shows every plate, with part names and whether it needs supports. Follow what is written there.
- "With supports and a raft": that piece barely touches the bed. Turn the raft on for it, or it will come loose.
- Small parts and IR window: 5 mm brim. Print the window in dark translucent filament.
- Fewer pieces means a stronger and cleaner case. If you can print it in one piece, do that.

**Gluing the pieces:** dry-fit first, with the part upside down on a flat surface. Glue with epoxy (PETG), or epoxy or ASA cement (ASA), and let it dry under a light weight. Join front to back first, then the sides. The floor of the disc bay is thin (0.7 to 1.1 mm): there the dovetail only aligns, and the glue does the holding. The seam shows on the outside as a thin line; sand and paint to hide it.

Print only the test first (files with `test` in the name). If it comes in pieces, join them before using it. Place the board, power supply and drive on it, and continue only if the holes line up.
Parts marked "spare" are copies of the ones most likely to break. The rings (0.5, 1.0 and 1.5 mm) set the disc height: start with the 1.0 ones.

## Slicer settings
| Setting | Value |
|---|---|
| Material | ASA or PETG. **Not PLA**: the power supply is inside and gets warm |
| Nozzle / layer | 0.4 mm / 0.2 mm |
| Walls | 4 |
| Top and bottom | 5 layers |
| Infill | 25%, gyroid |
| Detect thin walls, or the Arachne wall generator | on |
| Elephant foot compensation | 0.15 mm |
| Supports | normal (not tree), everywhere, from 45° |
| Support Z gap | 0.2 mm, with 3 interface layers |
| Brim on large parts | 5 mm |
| ASA | enclosed printer, to avoid warping |

- The upper shell prints upside down. Its left panel lies on the bed: a smooth plate makes it glossy, a textured one makes it matte.
- The floor of the disc bay rests on supports and comes out rough. Sand it (220, then 400). It only shows with the lid open.
- The lid prints with its outer face on the bed. A textured plate imitates the original.
- Check the layer preview before printing: nothing should start in mid-air.

## Other parts you need
**[Full list with pictures, sizes and models](PARTS.md)**. In short:
- 6 case screws: the originals (13 mm), if the 2.5 mm hole suits them (try it on the coupon), or M3 × 12.
- The original board and power supply screws.
- 2 steel pins, 2 mm in diameter: one 18 mm long and one 24 mm long (hinge).
- 3 M3 × 8 screws: 2 for the latch bracket and 1 for the lid.
- 1 ballpoint pen spring cut to about 6 mm (eject).

## Assembly
1. Base: 1 mm rings on the four drive posts. Then the board, power supply, fan and drive.
2. IR window and power board in the right corner.
3. Upper shell, upside down, in this order:
   - Memory Card doors: push the pins into their slots, from the inside towards the front;
   - buttons, also from the inside;
   - latch, with the spring already in the bracket: fit both together and tighten the 2 screws.
4. Close it, tighten the 6 screws from below and fit the square covers. If one is loose, use double-sided tape.
5. Lid: line it up and insert the pins from the right, the 18 mm one first, then the 24 mm one. A drop of glue at the end keeps the last one in.
6. The M3 screw under the lid, in the front right corner, presses the "lid closed" switch. Adjust its height until the switch only triggers with the lid closed.

## Differences from the original
- Pin hinge instead of a sprung arm.
- The Memory Card doors close by their own weight, without a spring. They also swing a little higher, so the card can pass.
- The holes on the left side, next to the power supply, are only cosmetic. It was not possible to confirm which ones are open on the original.
- Only one hook on the lid. The second is just the cut-out.
- Letters and symbols are slightly thicker, for a 0.4 mm nozzle. The eject symbol is solid.
- The text of the laser label was not copied: only its recess is there.
- The floor of the disc bay has cut-outs for the fan and the lens motor.

## Safety
The internal power supply carries mains voltage and holds a charge after it is switched off. Unplug it and wait a few minutes before touching anything. Never power it with the case open. Before playing the first disc, spin one by hand and check that it does not rub.

## Modifying it
The simplest way is to open the `STEP/` files in your CAD program. To change it through the code (tested with Python 3.12):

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
python viewer.py           # generates the viewer
python parts.py            # generates the parts list
```

On Windows, activate with `.venv\Scripts\activate`. Run one command at a time; the first run is the slowest. Dimensions are in `src/parameters.py` and the shapes are in `src/case.py`. `build.py` deletes and recreates `3MF/` and `STL/split/`.

The `measure_*.py`, `overlay.py` and `render.py` scripts were used to measure and compare against photos. The photos are not in the repository; see the credits for the sources.

Printed it, or measured your console? Open an issue and say what fitted and what did not.

## Correcting measurements
Measure with calipers, in this order of importance:
1. Height of the seated disc above the motherboard.
2. Height of the top of the power supply board and of the top of the fan.
3. Height of the drive rubbers.
4. Position of the disc centre relative to the leftmost front board screw.
5. Thickness of the memory card and height of its slot.

Create `src/measured.json`, for example `{"disc_center": [101.5, 9.8]}`, using names from `src/parameters.py`. Then run the commands above again. For the disc height alone, just swap the rings (0.5 / 1.0 / 1.5 mm).

## Credits
Exterior photos (also in the comparison image): Evan-Amos, Wikimedia Commons, public domain. Interior photos: iFixit. Board photos: [atherismods/PS2-Motherboard-Photos](https://github.com/atherismods/PS2-Motherboard-Photos). Official outer dimensions: Sony SCPH-90000CB manual.

## License
[MIT](LICENSE): use, modify and distribute it, keeping the copyright notice. No warranty.

Fan project, not affiliated with Sony. PlayStation and PS2 are trademarks of Sony Interactive Entertainment.
