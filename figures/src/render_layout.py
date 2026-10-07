# Layout plot of the final GDS: physical layers in process order with KLayout's default
# colors, cropped to the die plus 10 um; prints the macro bounding boxes for frame_macros.py
#   klayout -b -r render_layout.py -rd gds=<RVSoC9108.gds> -rd out=layout_raw.png -rd size=1600 > macros.txt
import pya

# physical layers, bottom to top; KLayout draws later list entries on top
STACK = ["1/0", "5/0", "6/0", "8/0", "19/0", "10/0", "29/0", "30/0", "49/0", "50/0",
         "125/0", "126/0"]

px = int(size)
box = pya.DBox(-10, -10, 2110, 2110)
lv = pya.LayoutView()
lv.load_layout(gds, 0)
lv.max_hier()

# keep KLayout's default style for each layer
style = {}
it = lv.begin_layers()
while not it.at_end():
    n = it.current()
    style[n.source.split("@")[0]] = (n.fill_color, n.frame_color, n.dither_pattern, n.width)
    it.next()

lv.clear_layers()
for src in STACK:
    lp = pya.LayerPropertiesNode()
    lp.source = src
    if src in style:
        lp.fill_color, lp.frame_color, lp.dither_pattern, lp.width = style[src]
    lv.insert_layer(lv.end_layers(), lp)

lv.set_config("background-color", "#ffffff")
lv.set_config("grid-visible", "false")
lv.set_config("text-visible", "false")
lv.zoom_box(box)
lv.save_image_with_options(out, px, px, 0, 0, 0, box, False)

ly = lv.cellview(0).layout()
for inst in ly.top_cell().each_inst():
    if "RM_IHPSG13" in inst.cell.name or "delay_line" in inst.cell.name:
        b = inst.dbbox()
        print("MACRO", b.left, b.bottom, b.right, b.top)
