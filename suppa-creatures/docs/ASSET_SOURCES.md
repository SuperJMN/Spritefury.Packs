# Asset Sources

## Generated Creature Sprites

The creature sprites were generated with PixelLab as original designs for this pack. The source prompts intentionally avoid existing franchise characters.

Arena battle sprites use PixelLab diagonal rotations: `south-west` for `front.png` so the upper-right opponent faces the lower-left player, and `north-east` for `back.png` so the lower-left player faces the upper-right opponent.

PixelLab 8-direction object IDs:

- Mochibun: `7bfa76ad-76f9-4da5-baf3-732871f3d365`
- Spriggle: `9f9ab0e8-c5b2-469c-bec4-9b8ad4f90e7e`
- Puddlefin: `a1380654-6e89-4eee-8159-b765a0c28311`
- Emberkit: `058497a5-8f97-48a4-bfaa-950dd3398a4f`
- Nimbat: `dba12c08-7fc0-4671-86a9-bfc6377e4019`
- Frostnip: `4e7f3025-12a8-4edd-b6c6-cc3b32d0fbbb`
- Thornjaw: `42876308-7724-4ac0-b9a5-3e65819a0e7e`
- Ironhowl: `5abd7bd3-5865-4705-bc8a-0a7e600526c5`

PixelLab long idle animation groups:

- Mochibun battle idle: `f768d973-a357-4c9b-942c-1dcd6fb60952`
- Spriggle battle idle: `4a05dfff-2b63-48d8-804b-1490104eefe0`
- Puddlefin battle idle: `c84da3d4-f0ec-458a-b3b9-fb0e1e91065e`
- Emberkit battle idle: `b294a915-fc02-4b83-82fb-9a80e474f6bb`
- Nimbat battle idle: `ff02efd6-225d-4cee-baa6-6c5a4f9ebd30`
- Frostnip battle idle: `4bc2c3e4-0279-4b73-af9c-86402cfc316c`
- Thornjaw battle idle: `d8bd4bd0-53b0-4f40-ac5a-f019f7f90a16`
- Ironhowl battle idle: `c7224c1c-d740-4998-81df-90c72a3d13a5`

The idle sheets are exported as Arena `spriteSheetAnimation` assets using the same battle directions as the static sprites. Each sheet has 17 frames at 170x170 with a 100 ms default frame duration.

## Audio

### Music

- `fight.ogg`: battle music by Ville Nousiainen (http://soundcloud.com/mutkanto). It matches "Fast fight / battle music" (https://opengameart.org/content/fast-fight-battle-music) in file name and author notice, and that track is listed as CC0. Credit is optional.
- `tower-theme.mp3`: Battle Tower music by Alexandr Zhelanov (https://soundcloud.com/alexandr-zhelanov), free music. Keep this credit. The title of the track and its exact licence are not recorded here.

### Sound Effects

All bundled audio effects are from CC0 OpenGameArt packages.

- `attack-swish-light.wav`, `attack-swish-heavy.wav`: Battle Sound Effects by artisticdude, submitted by Ogrebane, CC0 option. Source: https://opengameart.org/content/battle-sound-effects
- `projectile-swish.wav`, `cute-swish.wav`: Swishes Sound Pack by artisticdude, CC0. Source: https://opengameart.org/content/swishes-sound-pack
- `impact-soft.mp3`, `impact-heavy.wav`: Thwack Sounds by Jordan Irwin / AntumDeluge, CC0. Source: https://opengameart.org/content/thwack-sounds
- `creature-cry-small.wav`, `creature-cry-large.wav`: Monster Sound Effects Pack by Ogrebane, CC0. Source: https://opengameart.org/content/monster-sound-effects-pack

## Backgrounds

The five tower floor backgrounds in `assets/background/` are AI-generated. The emblems of floors 00, 01, 02 and 04 were removed or repainted afterwards.

## Shaders

The five shaders in `assets/shaders/` are AI-generated.
