# -*- coding: utf-8 -*-

AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"
CONJURED = "Conjured Mana Cake"

MAX_QUALITY = 50
MIN_QUALITY = 0
QUALITY_STEP = 1
SELL_IN_STEP = 1
TEN_DAYS_OR_LESS = 11
FIVE_DAYS_OR_LESS = 6
EXPIRED_SELL_IN = 0


class ItemUpdater:
    def update(self, item):
        self.update_quality(item)
        item.sell_in -= SELL_IN_STEP
        if item.sell_in < EXPIRED_SELL_IN:
            self.update_expired_quality(item)

    def update_quality(self, item):
        self._decrease_quality(item)

    def update_expired_quality(self, item):
        self._decrease_quality(item)

    @staticmethod
    def _increase_quality(item):
        if item.quality < MAX_QUALITY:
            item.quality += QUALITY_STEP

    @staticmethod
    def _decrease_quality(item):
        if item.quality > MIN_QUALITY:
            item.quality -= QUALITY_STEP


class AgedBrieUpdater(ItemUpdater):
    def update_quality(self, item):
        self._increase_quality(item)

    def update_expired_quality(self, item):
        self._increase_quality(item)


class BackstagePassUpdater(ItemUpdater):
    def update_quality(self, item):
        self._increase_quality(item)

        if item.sell_in < TEN_DAYS_OR_LESS:
            self._increase_quality(item)

        if item.sell_in < FIVE_DAYS_OR_LESS:
            self._increase_quality(item)

    def update_expired_quality(self, item):
        item.quality = MIN_QUALITY


class ConjuredUpdater(ItemUpdater):
    def update(self, item):
        item.quality = max(MIN_QUALITY, item.quality)
        super().update(item)

    def update_quality(self, item):
        self._decrease_quality(item)
        self._decrease_quality(item)

    def update_expired_quality(self, item):
        self._decrease_quality(item)
        self._decrease_quality(item)


class SulfurasUpdater(ItemUpdater):
    def update(self, item):
        pass


class GildedRose(object):
    _default_updater = ItemUpdater()
    _updaters = {
        AGED_BRIE: AgedBrieUpdater(),
        BACKSTAGE_PASSES: BackstagePassUpdater(),
        CONJURED: ConjuredUpdater(),
        SULFURAS: SulfurasUpdater(),
    }

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            updater = self._updaters.get(item.name, self._default_updater)
            updater.update(item)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
