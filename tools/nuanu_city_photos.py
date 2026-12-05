# Records which downloaded photos (nuanu.com, proedschool.com, oshombali.com, press) were used for each facility card.
# Source downloads are not kept in the repo; output: media/img/nc/*.webp + tools/nuanu_city_photos.json
# Map facility -> source images; writes media/img/nc/<slug>-<n>.webp (1600px) and -t.webp (thumb 360x240)
import json, os, re, sys
from PIL import Image
NU="/tmp/claude-0/dl/nu/"; EX="/tmp/claude-0/dl/ext/"; OW="/tmp/claude-0/dl/ow/"; RP="media/img/"
M = {
 "ProEd Global School Nuanu": [EX+"proed-nu2.img", EX+"proed-Nuanu-Primary-4.webp", EX+"proed-Nuanu-Primary-5.webp", EX+"proed-Nuanu-Secondary-4.webp"],
 "Nuanu Kids Academy": [NU+"education__venue__nuanu-kids-academy__education-venue-nuanu-kids-academy-1.webp", NU+"education__venue__nuanu-kids-academy__education-venue-nuanu-kids-academy-4.webp", NU+"education__venue__nuanu-kids-academy__education-venue-nuanu-kids-academy-5.webp", NU+"education__venue__nuanu-kids-academy__education-venue-nuanu-kids-academy-6.webp"],
 "Family activities": [NU+"education__venue__pacha-alpaca__education-venue-pacha-alpaca-2.webp", NU+"education__venue__alpha-wolf__education-venue-alpha-wolf-2.webp", NU+"education__venue__magic-garden__education-venue-magic-garden-4.webp", NU+"education__new-education-page-3.jpg"],
 "Earth Sentinels": [EX+"sentinels-nu.img", NU+"arts__nuanu-art-earth-sentinels-2.webp", NU+"arts__nuanu-art-earth-sentinels-3.webp"],
 "Aurora Media Park": [NU+"arts__nuanu-art-aurora-media-park-1.webp", NU+"arts__nuanu-art-aurora-media-park-2.webp", NU+"arts__nuanu-art-aurora-media-park-3.webp", NU+"arts__nuanu-art-collaboration-3.webp"],
 "THK Tower": [NU+"arts__nuanu-art-thk-tower-1.webp", EX+"thk-nu.img", NU+"invest__why-4.jpeg"],
 "Labyrinth Art Museum & Gallery": [NU+"arts__nuanu-art-labyrinth-3.webp", NU+"education__venue__labyrinth-art__education-venue-labyrinth-art-1.webp", NU+"education__venue__labyrinth-art__education-venue-labyrinth-art-4.webp", NU+"arts__nuanu-art-eugene-museum-1.webp"],
 "The Dome": [NU+"education__venue__labyrinth-dome__education-venue-labyrinth-dome-1.webp", NU+"education__venue__labyrinth-dome__education-venue-labyrinth-dome-2.webp", NU+"education__venue__labyrinth-dome__education-venue-labyrinth-dome-3.jpg"],
 "Nusantara LongHouse": [NU+"arts__nuanu-art-longhouse-1.webp", NU+"arts__nuanu-art-longhouse-3.webp"],
 "Workshops & studios": [NU+"education__venue__horizon-glasswork__education-venue-horizon-2.webp", NU+"education__venue__horizon-glasswork__education-venue-horizon-3.jpg", NU+"education__venue__labyrinth-art__education-venue-labyrinth-art-3.webp", NU+"education__new-education-page-2.jpg"],
 "Green city": [EX+"oshom-landscape.jpg", EX+"visit-hero.img", NU+"arts__nuanu-art-aurora-media-park-2.webp"],
 "Magic Garden": [NU+"education__venue__magic-garden__education-venue-magic-garden-1.webp", NU+"education__venue__magic-garden__education-venue-magic-garden-3.webp", NU+"education__venue__magic-garden__education-venue-magic-garden-6.webp"],
 "Alpha Wolf Lodge": [NU+"education__venue__alpha-wolf__education-venue-alpha-wolf-1.webp", NU+"education__venue__alpha-wolf__education-venue-alpha-wolf-3.webp", NU+"education__venue__alpha-wolf__education-venue-alpha-wolf-5.webp"],
 "Pacha Alpaca": [NU+"education__venue__pacha-alpaca__education-venue-pacha-alpaca-1.webp", NU+"education__venue__pacha-alpaca__education-venue-pacha-alpaca-4.webp", NU+"education__venue__pacha-alpaca__education-venue-pacha-alpaca-5.webp"],
 "Mangrove forest": [EX+"oshom-treehouse.jpg", EX+"oshom-gal-16.jpg", EX+"oshom-gal-14.jpg"],
 "Nyanyi Beach": [OW+"ow-OSHOM-Aerial-6-scaled.jpg", EX+"oshom-landscape.jpg", EX+"oshom-gal-9.jpg"],
 "Oshom Wellness Studio": [OW+"ow-Oshom-Bali-Yoga.jpg", OW+"ow-Retreat-Oshom-Bali.jpg", OW+"ow-Wellness-scaled-scaled.webp"],
 "Luna Beach Club": [EX+"ms-6fb52fbd-920b-43e2-8693-e66f1d438755.webp", EX+"tn-1.webp", EX+"bc-image-1761470588894-5.jpg", EX+"bc-image-1761470588894-1.jpg"],
 "Restaurant 369": [EX+"luna-hero.img", EX+"luna-w2.webp", EX+"luna-w3.webp", EX+"luna-w4.webp"],
 "Oshom restaurants": [EX+"oshom-dining-3.jpg", EX+"oshom-gal-2.jpg", EX+"oshom-dining-a.jpg"],
 "Lumeira": [EX+"lumeira-nu.img", EX+"lumeira-IMG_1109.avif", EX+"lumeira-IMG_1113.avif", EX+"lumeira-IMG_1117.avif"],
 "Oshom Bali": [NU+"stay__04.OshomBali__oshom-3.jpg", EX+"oshom-gal-15.jpg", EX+"oshom-oceansuite.webp", NU+"stay__04.OshomBali__oshom-2.jpg"],
 "Domes Music Camp & Party Suites": [EX+"suites-nu.img", NU+"stay__01.NuanuSuites__nuanu-stay-party-suites-2.webp", NU+"stay__05.LabyrinthResidence__nuanu-stay-music-camp-1.webp", NU+"stay__05.LabyrinthResidence__nuanu-stay-music-camp-4.webp"],
 "Alpaca Lodge & Wolf Lodge": [NU+"stay__06.AlpacaLodge__alpaca-lodge-img.jpg", NU+"stay__06.AlpacaLodge__alpaca-1.jpg", NU+"education__venue__alpha-wolf__education-venue-alpha-wolf-1.webp"],
 "Gated city": [EX+"boxoffice-nu.img"],
 "Sustainability": [NU+"home__nuanu-impact-2025.webp", NU+"invest__com-4.jpeg"],
 "Events all year": [NU+"invest__why-1.jpeg", NU+"invest__why-5.jpeg", EX+"kecak.img", NU+"event__event-6.jpg"],
 "Sutala": [NU+"invest__sutala-1.webp", NU+"invest__sutala-2.webp"],
 "Genius City": [EX+"genius-1.webp", NU+"invest__nuanu-retreat-centre-details-1.webp", EX+"genius-2.webp"],
 "X Hotel": [RP+"xhotel_1.webp", RP+"xhotel_2.webp", RP+"xhotel_3.webp"],
 "New residences": [RP+"luna-residences_6.webp", RP+"biom_1.webp", RP+"origins_1.webp", RP+"the-pavilions_1.webp"],
}
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
os.makedirs(RP+"nc", exist_ok=True)
out = {}; tot = 0
for name, files in M.items():
    s = slug(name); lst = []
    for i, f in enumerate(files, 1):
        if not os.path.exists(f): print("MISSING", f); continue
        im = Image.open(f).convert("RGB")
        big = im.copy(); big.thumbnail((1400, 1400), Image.LANCZOS)
        fb = f"{RP}nc/{s}-{i}.webp"; big.save(fb, "WEBP", quality=72, method=6)
        w, h = im.size; r = 3/2
        if w/h > r: nw = int(h*r); box = ((w-nw)//2, 0, (w-nw)//2+nw, h)
        else: nh = int(w/r); box = (0, (h-nh)//2, w, (h-nh)//2+nh)
        th = im.crop(box).resize((264, 176), Image.LANCZOS)
        ft = f"{RP}nc/{s}-{i}-t.webp"; th.save(ft, "WEBP", quality=66, method=6)
        tot += os.path.getsize(fb) + os.path.getsize(ft)
        lst.append([f"{s}-{i}", big.size[0], big.size[1]])
    out[name] = lst
json.dump(out, open("tools/nuanu_city_photos.json", "w"), indent=1)
print("total MB", round(tot/1e6, 2), sum(len(v) for v in out.values()), "photos")
