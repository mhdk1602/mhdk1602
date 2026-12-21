# Engine

This directory draws every panel on the profile page. No panel depends on a third-party widget service.

| File | Job |
|---|---|
| `fractal.c` | Escape-time sampler for the Mandelbrot set and for Julia sets. It returns a smooth iteration count, a distance estimate, and the escape angle. |
| `render.py` | Renders the hero zoom layers and the sigils. Needs a C compiler and Pillow. |
| `panels.py` | SVG builders. Standard library only. |
| `build.py` | Writes the static panels into `assets/`. |
| `live.py` | Fetches public activity and writes the signal panel. Standard library only. |
| `profile.json` | Name, links, featured repositories, stack, and the counts shown in the signal panel. |
| `fonts/` | Chakra Petch under the SIL Open Font License 1.1, with a table of glyph widths for text layout. |

## Commands

```sh
python3 engine/build.py              # every static panel, into assets/
python3 engine/render.py check       # the loop test described below
python3 engine/live.py --out out/signal.svg   # needs GH_TOKEN or GITHUB_TOKEN
```

## The loop

The banner zooms into the Mandelbrot set at the Misiurewicz point M(4,1), which is `c = -0.1010963638 + 0.9562865108i`. The critical orbit of that parameter lands on a repelling fixed point after four steps. Tan Lei (1990) proved that the set is asymptotically self-similar about such a point under multiplication by the multiplier of the cycle.

The multiplier here is `-0.6552 + 1.1555i`. Its cube is a magnification of 2.3438 with a turn of 1.34 degrees. `render.py` renders three rasters, one for each factor of 1.3283, and `panels.py` stacks nineteen scaled copies of them. A CSS animation scales the whole stack by 2.3438 over twenty seconds. The last frame equals the first, so the loop has no seam.

Every shading term is either a pixel width or a periodic function of the iteration count. Two rasters related by the self-similarity therefore shade the same way. Line widths shrink toward the center with the layers, and that shrinkage is what makes the picture read as a tunnel.

`render.py check` runs two tests. The composed frame at the end of a loop must equal the composed frame at the start. A composed frame must also match a direct render of the same view, scored away from the filaments where the color field is smooth.

## The sigils

Each featured repository gets a Julia set. `render.py` hashes the repository name to an angle and uses the angle to pick a point on the boundary of the Mandelbrot set. It then moves the parameter outward until the critical orbit escapes slowly, because parameters just outside the boundary give the most filigree.

## The signal panel

The workflow in `.github/workflows/live.yml` runs `live.py` once a day and commits `signal.svg` to the `live` branch. The page on `main` points at that file, so the job never touches `main`. If the GitHub API fails, the job writes nothing and the published panel stays in place.

The panel threads 256 days and 256 weeks of contribution counts along an order-4 Hilbert curve. Count is encoded twice, by lightness within one hue and by node size, so the reading does not depend on color alone.

## References

Tan Lei (1990). Similarity between the Mandelbrot set and Julia sets. *Communications in Mathematical Physics*, 134, 587–617.
