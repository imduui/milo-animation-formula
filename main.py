#!/usr/bin/env python3
"""Milo Animation Formula - writes the formula to /output/entry.txt."""
import os

FORMULA = (
    "MILO FORMULA: Milo and the Rain Lantern\n"
    "CAT LOCK (verbatim every prompt): Milo, small orange tabby, cream belly, dark forehead stripes, ringed tail tip, green eyes, pink nose, red collar, brass bell; big head, short legs.\n"
    "LOOK LOCK: warm amber, volumetric rain light, shallow depth, 2.5D storybook, 16:9.\n"
    "SOUND LOCK: rain bed -18 dB, paw steps, lantern hum 220 Hz -24 dB, sparse piano, no dialogue.\n"
    "TEMPLATE: '[CAT LOCK] in [scene], [action], [LOOK LOCK], [camera], [SOUND LOCK], slow, smooth motion.'\n"
    "WORKFLOW: 1 Lock blocks. 2 Character sheet front/side/back, reuse seed. 3 Storyboard 6 scenes. 4 Image-to-video 24 fps 1024x576, 5 s/shot. 5 Upscale, denoise, amber LUT. 6 Mix locked bed. 7 Frame-check; re-render drift same seed.\n"
    "TOOLS: Kling/Runway image-to-video, seed-locked, CFG 7.\n"
    "SCENES: 1 Rainy street, Milo under awning. 2 Lantern glowing down the alley. 3 Puddles, bell jingling. 4 Nose to lantern glass. 5 Light warms fur, rain softens. 6 Curled beside it, glow fills frame, hum rises.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
