# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/fahrimoh004-stack/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/fahrimoh004-stack/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summarising the world news of 27 November 2026, built for the
make.fun News Image bounty. The image is a 1024×1024 PNG covering five
stories: a Thanksgiving storm in the United States that postponed the
Macy's parade for the first time in 100 years and left more than 900,000
homes without power; a drone attack in Kuwait that killed two Italian
technicians; the diesel tanker Med Emre capsizing off Ibiza with one crew
member dead; Hamas considering its response after Israeli strikes killed
at least ten people in Gaza; and UK net migration falling to 77,000, the
lowest since 1997 outside the pandemic years.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output node main.ts
```

`main.ts` (Node 22, standard library only) validates `entry.png` (a PNG
of exactly 1024×1024) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.
The image is deterministic: running the program twice produces
byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=htq958hk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
