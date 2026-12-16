# Lead notes: drawing the pack (phase 2d)

The lead drew the tiles with build.py, following spec.md. Deviations from spec.md, made on purpose:
1. Water band depth is 5 px for edges, outer corners and inner corners alike (the spec said 6 x 6 for inner corners). This keeps the seams aligned: the inner corner and the edge tile next to it meet on the same row.
2. A dark grass line (P1) sits behind the foam line on the shore tiles, so the bank reads at 1x.
3. Path tiles: the P4 border runs to the tile edge. Each path tile has 2 P6 pebbles and 3 P4 dots, spaced apart.
4. Tree: the canopy tile has a short trunk stub at the bottom, and the trunk tile is shorter (rows 0 to 7 with a shadow row), so the tree is not a long stick.
5. Scene: the vertical path runs from the top edge (x3, y0 to y5), and the east end turns south off the map (26 and 22). The sign post moved to x10 y7. Result: the scene has no dead ends.
6. README AI line reworded. The tile list and palette were written by an AI assistant, not chosen by the seller. It still has [CONFIRM BEFORE PUBLISHING].

Technical checks: check_pack.py checks 40 tiles of 16 x 16, the sheet matching the single tiles, 15 colours all from the palette, alpha only 0 or 255, opaque ground tiles, transparent props, and scene seams. All pass (run on 2026-12-16).

Not checked by code: whether it looks good to a buyer.
