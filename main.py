import os

TEXT = """Sweet Iris, an original inspired-by La Vie Est Belle (public notes only)
Makes 50.00 g at 20%. Weigh oils/accords on a 0.01 g scale into a clean glass bottle:
Top: blackcurrant 0.80 g, pear 1.20 g.
Heart: iris (orris) 1.00 g, jasmine 1.40 g, orange blossom 1.10 g.
Base: praline accord 1.60 g, vanilla 1.40 g, patchouli 0.70 g, tonka bean 0.80 g.
Concentrate total: 10.00 g. Add perfumer's alcohol 40.00 g; finished total 50.00 g.
Mix: add base first, then heart, then top; swirl 1 minute. Pour in alcohol, cap, shake 30 seconds.
Macerate: keep capped in a dark cupboard 14 days, shaking gently once daily; rest 2 more days before use. Filter through a coffee filter only if cloudy.
Safety: patch-test a drop on the inner elbow and wait 24 hours; do not use if it itches, burns or reddens.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
