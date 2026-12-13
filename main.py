import os

TEXT = """Inspired-by BR540 blend (original, not the commercial formula) - 10 ml, 18%
Buy materials from Perfumer's Apprentice, Creating Perfume or Pell Wall. Stocks 10% in DPG unless stated; 20 drops = 1 ml.
Concentrate, 36 drops = 1.8 ml: ambroxan 10% 10, amberwood accord 6, ambergris accord 4, ethyl maltol 5% (sugar cane) 3, fir balsam absolute 3, cedarwood 3, saffron absolute 10% 3, jasmine sambac absolute 10% 2, low-atranol oakmoss 10% 2.
Order: in an amber vial add ambroxan, amberwood, ambergris, oakmoss, fir, cedar, ethyl maltol; swirl, then jasmine, saffron last (keeps its leathery glow bright). Cap 48 h.
Dilute with 8.2 ml perfumer's alcohol (190-proof) to 10 ml. Macerate dark/cool 3-4 weeks, shaking daily week 1; settled when saffron stops biting and amber-sugar drydown lasts 6+ h on a blotter. Chill/filter only if cloudy.
Wear 1-2 sprays; store capped, dark, away from heat/flame. Patch-test inner elbow 24 h; follow supplier IFRA limits, avoid eyes/broken skin, stop if irritated."""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
