PIXEL TILESET: MEADOW AND POND (16 x 16, top-down)

CONTENTS
- tileset_sheet.png: all 40 tiles in one sheet, 8 columns x 5 rows, 128 x 80 px
- tiles/: the same 40 tiles as single 16 x 16 px PNG files
- preview.png: a sample scene of 12 x 8 tiles
- LICENSE.txt: the license
- README.txt: this file

TILE SIZE
16 x 16 px. Tile n sits at column (n-1) mod 8 and row (n-1) div 8 in the sheet.

PALETTE
15 colours plus transparency. Hex codes:
#1B1A2E #2E5E3A #4E8F4A #8CC46A #5E3F28 #8F6240 #D9B572 #24507A
#3F86B8 #A6DCEB #565A68 #8A8FA0 #C7CBD6 #D9476B #F2D04B

HOW TO USE
- Import tileset_sheet.png into your engine or map editor as a tileset with
  16 x 16 tiles, 8 columns. Use nearest-neighbour filtering and no mipmaps,
  so the pixels stay sharp.
- Edge and corner tiles 09 to 20 join grass to water. Path tiles 21 to 27
  join to each other. Place a shore tile on the side where the water is.
- Props (29 to 36, 39, 40) have a transparent background. Place them on
  grass tiles.
- The tree is two tiles: put the canopy (34) directly above the trunk (35).

AI DISCLOSURE
The tile art was drawn by Python code (Pillow). The tile list, the colour
palette and the drawing code were written by an AI assistant, and the code
places every pixel. No image generation model was used to create the
artwork. [CONFIRM BEFORE PUBLISHING]

Seller contact: [SELLER CONTACT, to be added before publishing]
