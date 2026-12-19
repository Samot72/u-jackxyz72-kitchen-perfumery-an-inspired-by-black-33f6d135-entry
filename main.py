"""Midnight Espresso Bloom: beginner DIY perfume recipe entry."""

import os

ENTRY = """Midnight Espresso Bloom \u2014 30.0g at 15%
Weigh on 0.1g scale: vanilla absolute 1.2g; coffee absolute 0.9g; jasmine absolute 0.6g; orange blossom absolute 0.5g; pear accord 0.4g; patchouli oil 0.4g; cedarwood oil 0.3g; pink pepper oil 0.2g; perfumer's alcohol 25.5g (total 30.0g).
Mix: in clean glass bottle swirl vanilla, patchouli, cedar. Add coffee, jasmine, orange blossom, then pear + pink pepper last to keep the sparkling top. Pour in alcohol slowly, cap, shake gently 30 sec, label/date.
Macerate 3\u20134 weeks cool and dark: shake gently daily week 1, then weekly. If sediment forms, chill overnight, coffee-filter, cure 1 more week. Arc: pear/pink pepper \u2192 coffee/white flowers \u2192 vanilla, patchouli, cedar. Coffee too harsh? Add 0.2g vanilla absolute, rest 5 days.
Safety: obey each supplier's IFRA skin limit (lower any ingredient over it). Patch-test 1 spray inside elbow, wait 24h; stop if red/itchy. Avoid eyes/broken skin; flammable\u2014no heat/flames; never ingest; keep from children."""


def main() -> None:
    # Gate guard: the recipe must stay within the 1000-character cap.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
