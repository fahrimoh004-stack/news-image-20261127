# World News — 27 November 2026

One image summarising the world news of 27 November 2026, built for the
make.fun News Image bounty (slug `news-image-20261127`).

## The five stories

1. United States — a Thanksgiving storm disrupted the holiday: the Macy's
   Thanksgiving Day Parade was postponed for the first time in 100 years
   and more than 900,000 homes lost power.
2. Kuwait — a drone attack killed two Italian technicians; Iran denies
   involvement.
3. Spain — the diesel tanker Med Emre capsized off Ibiza, killing one
   crew member.
4. Gaza — Hamas is considering its response after Israeli strikes killed
   at least ten people.
5. United Kingdom — net migration fell to 77,000, the lowest since 1997
   outside the pandemic years.

## How it runs

`main.ts` (Node 22, standard library only) validates `entry.png` (a PNG
of exactly 1024×1024) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.
The image itself is deterministic: running the program twice produces
byte-identical output.

## Licence

MIT.
