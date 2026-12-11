#!/usr/bin/env python3
"""Draw lip-sync mouth shapes (visemes) in the avatar's 600x640 coordinate space.
Writes avatar/mouths/<name>.svg (transparent, mouth only, same viewBox as the poses),
avatar/mouths/mouths.json (viseme map), and composed previews.
Compose into any pose by replacing <g id="mouth">...</g> with the fragment."""
import json, re, pathlib
root = pathlib.Path(__file__).parent
out = root / "mouths"; out.mkdir(exist_ok=True)
O, DK, TG, LIP = "#2A2024", "#7A2A33", "#E8697A", "#C9626B"
def S(w=4): return 'stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"' % (O, w)
sk, sk5, sk3 = S(4), S(5), S(3)

M = {
 "rest":  f'<path d="M272 338 Q300 354 328 338" fill="none" {sk}/>',
 "mbp":   f'<path d="M274 340 Q287 336 300 341 Q313 336 326 340" fill="none" {sk5}/>'
          f'<path d="M280 346 Q300 352 320 346" fill="none" stroke="{LIP}" stroke-width="4" stroke-linecap="round" opacity=".7"/>',
 "ee":    f'<path d="M266 334 Q300 342 334 334 Q326 356 300 358 Q274 356 266 334 Z" fill="{DK}" {sk}/>'
          f'<path d="M274 337 Q300 344 326 337 L324 343 Q300 349 276 343 Z" fill="#FFF"/>',
 "ah":    f'<path d="M274 330 Q300 324 326 330 Q334 358 300 366 Q266 358 274 330 Z" fill="{DK}" {sk}/>'
          f'<path d="M278 333 Q300 328 322 333 L320 339 Q300 335 280 339 Z" fill="#FFF"/>'
          f'<path d="M284 360 Q300 350 316 360 Q300 366 284 360 Z" fill="{TG}"/>',
 "oh":    f'<ellipse cx="300" cy="347" rx="15" ry="18" fill="{DK}" {sk}/>'
          f'<ellipse cx="300" cy="354" rx="8" ry="6" fill="{TG}"/>',
 "fv":    f'<path d="M270 334 Q300 330 330 334 Q300 352 270 334 Z" fill="#FFF" {sk}/>'
          f'<path d="M276 346 Q300 358 324 346 Q300 352 276 346 Z" fill="{LIP}" {sk3}/>',
 "th":    f'<path d="M268 334 Q300 342 332 334 Q326 354 300 356 Q274 354 268 334 Z" fill="{DK}" {sk}/>'
          f'<path d="M274 337 Q300 344 326 337 L324 342 Q300 348 276 342 Z" fill="#FFF"/>'
          f'<path d="M288 346 Q300 340 312 346 Q312 358 300 358 Q288 358 288 346 Z" fill="{TG}" {sk3}/>',
 "grin":  f'<path d="M262 330 Q300 376 338 330 Q300 344 262 330 Z" fill="{DK}" {sk}/>'
          f'<path d="M270 333 Q300 346 330 333 Q300 340 270 333 Z" fill="#FFF"/>'
          f'<path d="M284 350 Q300 344 318 350 Q312 362 300 362 Q288 362 284 350 Z" fill="{TG}"/>',
}
# viseme -> mouth shape (typical 8-shape set)
MAP = {"sil":"rest","M":"mbp","B":"mbp","P":"mbp","E":"ee","I":"ee","S":"ee","T":"ee","K":"ee","N":"ee",
       "A":"ah","H":"ah","O":"oh","U":"oh","W":"oh","Q":"oh","F":"fv","V":"fv","L":"th","TH":"th","smile":"grin"}

for k, g in M.items():
    (out / f"{k}.svg").write_text(
      f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 640" width="600" height="640">'
      f'<title>mouth: {k}</title><g id="mouth">{g}</g></svg>\n')
(out / "mouths.json").write_text(json.dumps({"shapes": list(M), "viseme_map": MAP,
    "viewBox": "0 0 600 640", "anchor": "centre x=300, y~345; replace <g id=\"mouth\"> in a pose svg"}, indent=2))

# composed previews on the point_up pose
base = (root / "poses" / "point_up.svg").read_text()
for k, g in M.items():
    svg = re.sub(r'<g id="mouth">.*?</g>\n', f'<g id="mouth">{g}</g>\n', base, flags=re.S, count=1)
    pass  # previews: write (out / f"_preview_{k}.svg") if needed
print(len(M), "mouths")
