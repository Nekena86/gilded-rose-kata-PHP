# -*- coding: utf-8 -*-
import unittest

from gilded_rose import Item, GildedRose


class GildedRoseTest(unittest.TestCase):
    def assert_item_states(self, item, expected_states):
        gilded_rose = GildedRose([item])

        for expected_sell_in, expected_quality in expected_states:
            gilded_rose.update_quality()
            with self.subTest(sell_in=expected_sell_in):
                self.assertEqual(expected_sell_in, item.sell_in)
                self.assertEqual(expected_quality, item.quality)

    def test_normal_item_quality_decreases_faster_after_sell_by_date(self):
        self.assert_item_states(
            Item("Elixir of the Mongoose", 2, 10),
            [(1, 9), (0, 8), (-1, 6), (-2, 4)],
        )

    def test_conjured_item_quality_decreases_twice_as_fast(self):
        self.assert_item_states(
            Item("Conjured Mana Cake", 2, 10),
            [(1, 8), (0, 6), (-1, 2), (-2, 0)],
        )

    def test_conjured_item_quality_never_drops_below_zero(self):
        self.assert_item_states(
            Item("Conjured Mana Cake", 0, 3),
            [(-1, 0), (-2, 0)],
        )

    def test_conjured_item_with_negative_quality_is_clamped_to_zero(self):
        self.assert_item_states(
            Item("Conjured Mana Cake", 2, -3),
            [(1, 0)],
        )

    def test_aged_brie_quality_increases_twice_after_sell_by_date(self):
        self.assert_item_states(
            Item("Aged Brie", 1, 48),
            [(0, 49), (-1, 50), (-2, 50)],
        )

    def test_sulfuras_does_not_change(self):
        self.assert_item_states(
            Item("Sulfuras, Hand of Ragnaros", -1, 80),
            [(-1, 80), (-1, 80)],
        )

    def test_backstage_passes_gain_quality_as_concert_approaches(self):
        self.assert_item_states(
            Item("Backstage passes to a TAFKAL80ETC concert", 11, 20),
            [(10, 21), (9, 23), (8, 25), (7, 27), (6, 29), (5, 31)],
        )

    def test_backstage_pass_quality_drops_to_zero_after_concert(self):
        self.assert_item_states(
            Item("Backstage passes to a TAFKAL80ETC concert", 0, 20),
            [(-1, 0), (-2, 0)],
        )

        
if __name__ == '__main__':
    unittest.main()
