# MASS SWAP

[Play MASS SWAP](https://kdalwala1.github.io/mass-swap/mass-swap/)

Nothing grows unless something else shrinks. Become Tiny to slip under obstacles and Giant to push, smash and rescue. The transformation runs on its own clock. Every objective has a separate deadline.

| Level | Objective | Tiny / Giant |
| --- | --- | --- |
| The Giant Desk | Find the paperclip and tip the mug to release a pencil bridge | 18s / 14s |
| Kitchen Catastrophe | Turn the tap, cross the ducks and open the cookie tin | 17s / 13s |
| The Lost Garden | Build a bridge and rescue Pip | 20s / 15s |
| Windmill Orchard | Collect apples, find the low hedge passage and restart the mill | 16s / 13s |
| Firefly Sanctuary | Jump for moonstones, link the lanterns and relight the beacon | 15s / 11s |

## Controls

- Move with WASD or the arrow keys. Look with the mouse, scroll to zoom and press Space to jump.
- Hold F to grab or catch, G to push or turn, and E to operate or rescue. Tap R three times to smash.
- P pauses. M toggles audio, N toggles music and L toggles mouse look.
- On touchscreens, drag the joystick to move and swipe to look. Use the action button when it lights up. Gyroscope support depends on device permission.

Each level awards 20 points for objectives and up to nine collectible points. Earn silver at 23 and gold at 27. High scores and unlocked chapters are stored in this browser.

## Development

From the repository root, run `python -m http.server 8000` and open [the local game](http://localhost:8000/mass-swap/). The full 3D game uses WebGL. If the browser disables WebGL, a software renderer draws the same 3D scene with simplified lighting and materials. Three.js r160 is bundled under its MIT license.

Run the scripted campaign tests from the repository root with Python and Playwright installed. Install Chromium with `python -m playwright install chromium`, then run `python tests/campaign.py` and `python tests/touch.py`. They use accelerated simulation time and skip frame drawing. The touch simulation stubs pointer capture and cannot verify physical sensors.

## Previous project

[The Last Train](https://kdalwala1.github.io/mass-swap/) remains at the root of this repository.
