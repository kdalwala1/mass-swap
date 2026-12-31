# MASS SWAP

[Play MASS SWAP](https://kdalwala1.github.io/mass-swap/mass-swap/)

## Restart and saves

Choose **Restart** on the main menu to play Chapter 1 again without erasing completed chapters, high scores, Wing badges or valley seeds.

The published game checks the public IP with ipify at launch. The service sees the public IP. Scores and collectibles stay in browser storage. A browser-specific salted digest selects the save, and the game does not store the raw IP. The first successful lookup inherits the existing browser save. A new public IP starts at Chapter 1 with empty progress. Return to a previous IP and reload in the same browser to resume its save.

Switching Wi-Fi, mobile networks or VPNs can change your IP. People sharing a browser and IP share progress. Saves do not sync between devices. If the lookup fails, the game starts a temporary session. Reload when connected to recover saved records. Local development uses the original offline save keys.

## Free roam in Bloom Valley

Select **Free Roam · Bloom Valley** on the title screen. Four trails link Toadstool Wood, Prism Ridge, Sunwheel Fields and Blossom Ruins in one continuous area. Follow the compass to a nearby seed for your current size or use the map to choose another route. Sizes swap automatically. There is no deadline.

- As Tiny, run out from the crossroads onto a mint flower. Keep moving and press Jump in the air to glide through the floating seed.
- As Giant, chase the moving orange flower. Press Jump twice so you land inside its ring while it shines gold. Each turnaround allows one hit. Follow it to the opposite end for the next opening. Toadstool Wood takes one hit, Prism Ridge and Sunwheel Fields take two each, and Blossom Ruins takes three. Hits survive size swaps. Completed seeds save when you leave.
- Collect all eight seeds to grow the flower at the crossroads. Seed progress saves separately in this browser. Pause and choose Return to Trail to get back to the starting path.

## Timed campaign

Nothing grows unless something else shrinks. Become Tiny to slip under obstacles and Giant to push, smash and rescue. The transformation runs on its own clock. Every objective has a separate deadline.

![The garden keeper in the new window light](mass-swap/keeper-1.5.jpg)

*Version 1.5 character close-up captured in the game engine with the menu hidden. The title screen uses depth of field on supported desktop GPUs. Gameplay keeps distant obstacles in focus.*

| Level | Objective | Tiny / Giant |
| --- | --- | --- |
| The Giant Desk | Find the paperclip and tip the mug to release a pencil bridge | 15s / 11s |
| Kitchen Catastrophe | Turn the tap, cross the ducks and open the cookie tin | 13s / 10s |
| The Lost Garden | Build a bridge and rescue Pip | 12s / 9s |
| Windmill Orchard | Collect apples, find the low hedge passage and restart the mill | 13s / 10s |
| Firefly Sanctuary | Jump for moonstones, link the lanterns and relight the beacon | 15s / 11s |

Each task must be completed by the end of the next matching form. Move toward your next target while waiting for the automatic swap. Red dots on the minimap mark clockwork beetles. As Tiny, jump or dodge to avoid losing up to two seconds in the first two chapters and three seconds later. As Giant, step on beetles to disable them for five seconds.

Jump directly over a moving beetle as Tiny and land safely to earn a shield. It survives automatic swaps and blocks the next beetle time penalty. You can carry one shield at a time and earn one per beetle per run. The results screen shows how much time you saved.

## Movement and tricks

Start on the Giant Desk. Find the paperclip under the keyboard and hold F or GRAB. Walk to the mug while the swap clock runs. As Giant, hold G or TIP MUG to lower the pencil bridge. Follow the marker across to the eraser.

Tiny accelerates and brakes quickly. Giant needs more stopping room. Both forms keep momentum through jumps. Double-tap Jump or Space for a quick trick, or delay the second press to choose your timing. A low ceiling can block the trick. Each character uses the same gravity with a different launch speed.

- Press jump again once airborne as Tiny to open the leaf glider. Steer while descending and press jump again to drop.
- Press jump again in midair as Giant to slam down. The shockwave disables nearby beetles for ten seconds. Land within striking range during a smash task to score one strike.
- Collect two stars within six seconds to attract nearby stars for five seconds. Each star still counts once.

## Wing badges

Each chapter has one optional badge. After opening the bridge, line up with the gold arrows as Tiny. Jump, then press Jump again in the air to glide through the hoop. At the smash objective, jump as Giant and press Jump again to slam onto the target. Finish the chapter to save your badge. Badges are separate from your 29-point record and add no time to the clock.

## Controls

- Move with WASD or the arrow keys. Look with the mouse, scroll to zoom and press Space to jump.
- Hold F to grab or catch, G to push or turn, and E to operate or rescue. Tap R three times to smash.
- P pauses. M toggles audio, N toggles music and L toggles mouse look.
- On touchscreens, drag the joystick to move and swipe to look. Use the action button when it lights up. Gyroscope support depends on device permission.

Each level awards 20 points for objectives and up to nine collectible points. Earn silver at 23 and gold at 27. High scores and unlocked chapters are stored in this browser.

## Development

From the repository root, run `python -m http.server 8000` and open [the local game](http://localhost:8000/mass-swap/). The full 3D game uses WebGL. If the browser disables WebGL, a software renderer draws the same 3D scene with simplified lighting and materials. Three.js r160 is bundled under its MIT license.

Run the scripted campaign tests from the repository root with Python and Playwright installed. Install Chromium with `python -m playwright install chromium`, then run `python tests/campaign.py`, `python tests/touch.py`, `python tests/beetle_vault.py`, `python tests/tricks.py`, `python tests/valley.py`, `python tests/gait.py` and `python tests/profiles.py`. They use accelerated simulation time and skip frame drawing. The touch simulation stubs pointer capture and cannot verify physical sensors.

## Previous project

[The Last Train](https://kdalwala1.github.io/mass-swap/) remains at the root of this repository.
