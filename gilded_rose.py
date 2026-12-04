# -*- coding: utf-8 -*-

AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"

MAX_QUALITY = 50
MIN_QUALITY = 0
QUALITY_STEP = 1
SELL_IN_STEP = 1
TEN_DAYS_OR_LESS = 11
FIVE_DAYS_OR_LESS = 6
EXPIRED_SELL_IN = 0


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            self._update_item(item)

    def _update_item(self, item):
        self._update_quality(item)
        self._update_sell_in(item)
        self._update_expired_item_if_needed(item)

    def _update_quality(self, item):
        if item.name == AGED_BRIE:
            self._increase_quality(item)
        elif item.name == BACKSTAGE_PASSES:
            self._update_backstage_pass_quality(item)
        elif item.name != SULFURAS:
            self._decrease_quality(item)

    def _update_expired_item_if_needed(self, item):
        if item.sell_in < EXPIRED_SELL_IN:
            self._update_expired_item(item)

    def _update_backstage_pass_quality(self, item):
        self._increase_quality(item)

        if item.sell_in < TEN_DAYS_OR_LESS:
            self._increase_quality(item)

        if item.sell_in < FIVE_DAYS_OR_LESS:
            self._increase_quality(item)

    def _update_sell_in(self, item):
        if item.name != SULFURAS:
            item.sell_in -= SELL_IN_STEP

    def _update_expired_item(self, item):
        if item.name == AGED_BRIE:
            self._increase_quality(item)
        elif item.name == BACKSTAGE_PASSES:
            item.quality = MIN_QUALITY
        elif item.name != SULFURAS:
            self._decrease_quality(item)

    def _increase_quality(self, item):
        if item.quality < MAX_QUALITY:
            item.quality += QUALITY_STEP

    def _decrease_quality(self, item):
        if item.quality > MIN_QUALITY:
            item.quality -= QUALITY_STEP


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
