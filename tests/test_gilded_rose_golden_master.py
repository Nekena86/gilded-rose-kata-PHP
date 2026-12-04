from pathlib import Path

from gilded_rose import GildedRose, Item


ITEM_NAMES = (
    "+5 Dexterity Vest",
    "Elixir of the Mongoose",
    "Aged Brie",
    "Sulfuras, Hand of Ragnaros",
    "Backstage passes to a TAFKAL80ETC concert",
    "Conjured Mana Cake",
)
SELL_IN_VALUES = range(-20, 21)
QUALITY_VALUES = (-5, -1, 0, 1, 2, 3, 10, 20, 45, 48, 49, 50, 51, 80, 100)
DAYS = 3
SCENARIO_COUNT = len(ITEM_NAMES) * len(SELL_IN_VALUES) * len(QUALITY_VALUES)
GOLDEN_MASTER = (
    Path(__file__).parent
    / "approved_files"
    / "gilded_rose_3690_scenarios.approved.txt"
)


def _actual_results():
    cases = []
    for name in ITEM_NAMES:
        for sell_in in SELL_IN_VALUES:
            for quality in QUALITY_VALUES:
                cases.append(
                    (
                        name,
                        sell_in,
                        quality,
                        Item(name, sell_in, quality),
                        [],
                    )
                )

    shop = GildedRose([case[3] for case in cases])
    for _ in range(DAYS):
        shop.update_quality()
        for case in cases:
            item = case[3]
            case[4].append((item.sell_in, item.quality))

    lines = []
    for name, initial_sell_in, initial_quality, _, daily_states in cases:
        fields = [name, str(initial_sell_in), str(initial_quality)]
        for sell_in, quality in daily_states:
            fields.extend((str(sell_in), str(quality)))
        lines.append("\t".join(fields))
    return lines


def test_gilded_rose_matches_golden_master_for_3690_scenarios():
    expected = GOLDEN_MASTER.read_text(encoding="utf-8").splitlines()
    actual = _actual_results()

    assert len(expected) == SCENARIO_COUNT
    assert len(actual) == SCENARIO_COUNT
    assert actual == expected
