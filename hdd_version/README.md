# Hard drive version

[Português](README.pt-BR.md) · [Back to the main project](../README.md)

The same case, with a 2.5" drive bay screwed directly under the left side (the Memory Card side). It works with the console upright or lying flat. Lying flat, two removable 18 mm supports level the right side.

![Version with the drive bay](images/hdd_version.png)

**It has not been printed or assembled for real yet.** The fit has only been checked on the computer.

## Read this first: the 90000 has no internal hard drive connection
Sony removed the IDE interface from the 75000 models onwards. On a 90000 the drive works **over USB**, with a USB–SATA adapter and Open PS2 Loader (OPL). The PS2's USB is slow (USB 1.1), so some in-game videos may stutter. How you start OPL depends on your console's version: check that before buying a drive.

## What to buy or reuse
**[Full list with pictures](../PARTS.md)**.

Nothing on this list comes out of the printer.

### From your PS2
| Part | Qty |
|---|---|
| **GH-072** motherboard, power supply, disc drive, fan, power button/remote board, flat cables and metal shields | 1 each |
| Original motherboard screws | 7 |
| Original power supply screw | 1 |

Of the 6 original case screws (13 mm), this version uses only 2, in the middle. Keep the other 4 for when you remove the bay or the supports.

### To buy for the case
| Part | Qty | Used for |
|---|---|---|
| M3 × 8 screw, pan head | 3 | 2 in the latch bracket, 1 in the lid |
| 2 mm steel pin, 18 mm long | 1 | hinge |
| 2 mm steel pin, 24 mm long | 1 | hinge |
| Ballpoint pen spring, cut to 6 mm | 1 | eject button |

### To buy for the drive and the supports
| Part | Qty | Used for |
|---|---|---|
| M3 × 35 screw, pan head (up to 6 mm) | 2 | go through the bay and hold bay and case together |
| M3 × 16 screw, pan head (up to 6 mm) | 2 | supports |
| M3 × 8 screw, pan head | 2 | lip of the bay |
| M3 × 4 screw, **countersunk** | 4 | drive to drawer. **Do not use longer ones**: they can damage the drive |
| 2.5" SATA drive, up to 9.5 mm thick | 1 | an SSD is the best choice: it draws less and does not vibrate |
| Small USB–SATA adapter | 1 | must fit in 38 × 70 × 12 mm, behind the drive |
| Thin USB cable, 4 wires, up to 4 mm, about 40 cm | 1 | adapter to motherboard |
| Insulating tape or heat-shrink | – | to protect the joints |

Optional: rubber feet **of the same thickness**, one on each support and four on the bay.

### Also not printable the usual way
- **Remote control window:** needs dark translucent filament. With ordinary filament the remote will not work.
- **PLA is not suitable:** the power supply gets warm inside the case. Use PETG or ASA.

## Printing
Pick **one** folder in `3MF/`, for your bed size, and open the files in order. Do not rotate the parts. Settings are the ones in the [main guide](../README.md). Every plate is drawn in `images/plates_<size>.png`.

- The bay body needs print supports only under its lip. The drawer and the two feet need none.
- If you already printed the normal case, only the bottom shell (`base`), the bay and the supports are different. Everything else is the same.

## Assembly
1. Screw the drive to the drawer with the 4 M3 × 4 screws, connector towards the rear.
2. Before fitting the power supply and the board, pass the cable through the hole in the floor of the base (4.6 × 13 mm, at the back). Inside the console, run the wires through the gap between the power supply and the board, to the front.
3. Assemble the console as usual. Underneath, use the original screws only in the 2 middle holes.
4. Connect the cable to the adapter and place the bay against the case. Its two small squares go where the screw covers would be.
5. Tighten the 2 M3 × 35 screws through the holes of the bay and the 2 M3 × 8 in the lip. The long screw breaks a thin film the first time: that is intended.
6. Plug the drive into the adapter and close the drawer. Leave enough slack in the cable for it to open.
7. To use it lying flat, screw on the 2 supports with the M3 × 16 screws.

**To use it upright:** stand it on its left side, with the bay at the bottom. If you remove the supports, put 2 original screws and covers 4 and 5 in their place.

**To open the console:** remove the bay first. It is held by its 4 screws.

## Wiring
- 4 wires: 5 V, D−, D+ and ground, on the pins of **one** of the board's USB ports. Do not use that port from the outside at the same time.
- Check every pin with a multimeter before soldering. This project has no tested wiring diagram.
- A USB port usually supplies up to 500 mA. A mechanical drive can ask for about 1 A when it starts: in that case use a separate 5 V supply with a common ground, or prefer a low-power SSD.
- The internal power supply carries mains voltage and holds a charge. Unplug it and wait a few minutes before opening.

## Changes from the original bay model
- The outer size is the same: 105.9 × 145 × 18.2 mm. So are the curved opening and the engraving.
- The body gained two posts for the long screws, two holes in the lip and air openings at the back.
- The drawer is now a single part. The three loose pieces had 0.3 mm gaps between them and 0.9 mm walls.
- The drawer gained holes for the drive, a slot to pull it with a finger, and two click stops.
- The bay covers the grille in the floor of the case. Air now comes in through the back of the bay. The right-hand grille does not change.

## Generating it from the code
From `src/`, set `PS2_HDD=1` before each command of the main guide, and also run `check_hdd.py`:

```bash
PS2_HDD=1 python check_hdd.py
```

The new parts are in `src/hdd.py`.
