# Deep Field: Asteroids as line art

[< Back Home](/)

![Gameplay from Deep Field](/images/asteroids-gameplay.webp)

A vector Asteroids game in pygame, also playable in a browser from the same source through pygbag. I wanted the look of a plotter drawing an arcade cabinet: thin outlines on a graded deep field, no fills, no glow filters.

[Play it in your browser](https://gelogabz.github.io/asteroids-py/)

## What it does

Thrust, turn, brake, and fire, all with momentum and drag. The ship drifts like a body in space instead of sliding like a cursor.

Clear a wave and the next one arrives faster, with more rocks and quicker spawns. Every cleared field pays a bonus. A shot splits a rock into two smaller and faster ones, and the smallest rocks vanish entirely, so the field gets harder as it empties.

You get three ships. A collision costs one life, and the respawned ship blinks through a few seconds of invulnerability so you are not killed on arrival. Hits shake the screen and spray line particles tinted by the rock that broke.

There is a title card with the controls, `Esc` pauses, and the game over card shows the run's score next to your best. The best score is written to `highscore.txt` on desktop. In the browser the sandbox has no file to write, so it lives in memory.

## The look

The palette gives each color a job. Ivory is line art and text. Amber is score and the middle rock size. Cyan is shots and the smallest rocks. Coral is reserved for danger: the largest rock and the game-over word. Marcellus carries the title; JetBrains Mono carries every number, because score and wave want tabular figures.

Rocks are drawn as irregular line polygons that spin as they drift, not as circles. That single choice does most of the work.

## Stack

Python 3.13, pygame 2.6 on desktop, pygbag 0.9 to ship CPython 3.12 on WebAssembly for the browser build. Six sound effects generated with a small tool and encoded to Ogg/Opus with ffmpeg. Ten `unittest` cases.

![The same build running in a browser](/images/asteroids-browser.webp)
