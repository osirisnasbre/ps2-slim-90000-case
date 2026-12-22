# Version with a hard drive bay

[Main guide](../README.md)

The same case, with a 2.5" drive bay screwed directly under the left side (the Memory Card side). It works upright or lying flat. Lying flat, two small removable feet level the right side.

![Version with the drive bay](images/hdd_version.png)

**It has not been printed, assembled or wired for real yet.** The fit has only been checked on the computer.

## Before you spend money
**1. The drive works only over USB, and the PS2's USB is slow.** Sony removed the internal drive interface from the 75000 models onwards. USB gives about 0.9 MB/s, and the disc drive needs about 2.2, so videos may stutter and loading can be slow. **An SSD does not fix this.** Test your games with a USB flash drive in the front port first. If that is not good enough, the network port is faster (SMB in Open PS2 Loader, or UDPBD with Neutrino), and needs no drive bay.

**2. You need a way to start homebrew.** Free MCBoot does not start by itself on many 90000s (boot ROM 2.30, from about date code 8C). FreeDVDBoot, a burned DVD-R with the console set to English, is listed for all slims. From there you can install OpenTuna on a Memory Card; back up the card first, because its installer deletes some folders. Get this working before you build anything.

**3. Power.** Sony does not publish the limit of the USB ports: assume 500 mA in total. A 2.5" hard drive needs about 1 A to start, and many SSDs reach 0.7 to 1 A in bursts. Plan for an adapter with its own 5 V input.

Sources: [Neutrino](https://github.com/rickgaiser/neutrino), [Open PS2 Loader](https://github.com/ps2homebrew/Open-PS2-Loader), [Free MCBoot FAQ](https://israpps.github.io/FreeMcBoot-Installer/test/6_FAQ.html), [FreeDVDBoot](https://github.com/CTurt/FreeDVDBoot), [OpenTuna](https://github.com/ps2homebrew/opentuna-installer).

**No soldering?** Use the normal case and plug the drive into a front port. The bay has no opening for a USB plug.

## What to buy
Everything, with pictures and sizes, is in the **[parts list](../PARTS.md)** (column *With drive*). Watch these:
- **Drive:** up to 9.5 mm thick, with 4 threaded holes **underneath**. Some thin SSDs do not have them: hold those with thin double-sided tape.
- **Adapter:** up to 66 × 36 × 9 mm, including the bend of the cable. Measure it first.
- **Cable:** up to 3 mm thick, flexible, with its outer jacket.
- **Drive screws:** M3 × 4 countersunk, never longer.

## Printing
Follow the [main guide](../README.md), with the folders in `hdd_version/3MF/`. The new files are:

| File | Supports | Notes |
|---|---|---|
| `hdd_body…__SUPPORTS` | everywhere | only the lip needs them |
| `hdd_drawer` | no | |

Files per folder: 30 (120), 21 (150), 12 (165), 10 (220), 8 (240 × 210 or larger). The bay comes in 2 pieces for beds under 165 mm, and the drawer only for beds under 150 mm.

If you already printed the normal case, you only need the bottom shell (`bottom`), the bay (`hdd_body`), the drawer (`hdd_drawer`) and the two removable feet (`support_1`, `support_2`). The bottom shell also works without the bay.

## Assembly
1. Screw the drive to the drawer with 4 M3 × 4 screws, connector towards the rear.
2. Take the console apart as in the main guide. Before fitting the electronics, pass the cable through the hole at the back of the bottom shell.
3. Inside, bring the cable **up at the back, then forward on top of the left edge of the motherboard**, over the heads of the two screws there, and then along the front to the USB port. Halfway, pass the left screw of the fan on the side **away** from the power supply. We could not check the space there on a real console: if the cable gets pinched, do not close the case. Fix it with tape, not under a screw. Keep the outer jacket on along the whole power supply, and make sure that the cable cannot touch the power supply board.
4. Solder and insulate the wires (see below), then assemble the console as usual. Underneath, use the original screws **only in the 2 middle holes**.
5. Covers: fit only **3, 6 and 7**. Keep 1, 2 and 8 for when you remove the bay, and 4 and 5 for when you remove the feet.
6. Plug the cable into the adapter. Leave about 110 mm of loose cable inside the bay, so that the drawer can open, and **fix the cable with a cable tie to one of the bars at the back of the bay**. Without it, opening the drawer pulls on the solder joints.
7. Place the bay against the case: its two small squares go where covers 1 and 2 would be. Tighten the 2 M3 × 30 screws and the 2 M3 × 8 in the lip.
8. Plug in the drive and close the drawer.
9. To use it lying flat, screw on the 2 removable feet with the M3 × 16 screws.

The long screws and the screws of the feet break a thin film the first time. That is intended.

**Upright:** stand it on its left side, with the bay at the bottom. This has not been tested for stability.

**To open the console:** close the drawer and take out the 2 long screws, the 2 lip screws, the feet, and the 2 middle screws. The cable stays soldered to the board: do not pull.

**To remove the bay for good:** put 4 original screws and the covers back, and close the cable hole with tape.

## Wiring
- 4 wires: 5 V, D−, D+ and ground, on the pins of **one** of the board's USB ports. Do not use that port from the outside at the same time.
- If the adapter has its own 5 V supply, connect only D+, D− and ground to the PS2, **not** the 5 V. Never take power from the internal power supply.
- Check every pin with a multimeter before soldering. This project has no tested wiring diagram.
- Read [Safety](../README.md#1-safety) before opening the console.

## Formatting the drive
exFAT, MBR, default allocation size, up to 2 TB. Copy the games one at a time to an empty drive. Use only copies of games you own, where the law allows it.

## Good to know
- The bay covers the grille in the floor of the case. Air comes in through the back of the bay: keep it clear. A 7 mm drive leaves more room for air than a 9.5 mm one. Real temperatures have not been measured.
- The outer size, the curved opening and the PS2 engraving are the ones of the original bay model: 105.9 × 145 × 18.2 mm. The engraving is a Sony trademark; this is a fan project.

## Generating it from the code
Run the commands of the main guide with the variable `PS2_HDD` set to `1`, and also `check_hdd.py`. The parts are in `src/hdd.py`.

```bash
export PS2_HDD=1
```

In Windows PowerShell: `$env:PS2_HDD="1"`.

The interactive model of this version, with the adapter and the route of the cable, is [viewer.html](viewer.html): download it and open it in a browser.
