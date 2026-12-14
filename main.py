import os

ENTRY = """FORMULA: Studio photo of [product + material/color] on [surface], [background + color palette], [lighting type/direction], [angle/composition], [lens/aperture], [style/mood], [supporting props], ultra-sharp detail, accurate color, clean negative space, no text, no hands, no logos, no clutter.
EXAMPLE: Studio photo of a brushed-steel travel kettle on dark walnut, deep teal seamless backdrop, soft diffused window light from the left with a gentle rim highlight, three-quarter hero angle with kettle right of center, 85mm lens at f/8, calm premium editorial mood, one linen napkin and two lemon slices as props, ultra-sharp detail, accurate color, clean negative space, no text, no hands, no logos, no clutter."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
