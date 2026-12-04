# -*- coding: utf-8 -*-

AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"
CONJURED = "Conjured Mana Cake"

MAX_QUALITY = 50
MIN_QUALITY = 0
QUALITY_STEP = 1
SELL_IN_STEP = 1
TEN_DAYS_THRESHOLD = 10
FIVE_DAYS_THRESHOLD = 5
EXPIRED_SELL_IN = 0
CONJURED_QUALITY_CHANGE = -2 * QUALITY_STEP


class ItemUpdater:
    def __init__(
        self,
        quality_change=-QUALITY_STEP,
        sell_in_change=SELL_IN_STEP,
        quality_after_expiration=None,
        clamp_quality_to_minimum=False,
    ):
        self.quality_change = quality_change
        self.sell_in_change = sell_in_change
        self.quality_after_expiration = quality_after_expiration
        self.clamp_quality_to_minimum = clamp_quality_to_minimum

    def update(self, item):
        if self.clamp_quality_to_minimum:
            item.quality = max(MIN_QUALITY, item.quality)

        quality_change = self._quality_change(item)
        self._change_quality(item, quality_change)
        item.sell_in -= self.sell_in_change

        if item.sell_in < EXPIRED_SELL_IN:
            self._update_expired_quality(item, quality_change)

    def _quality_change(self, item):
        return self.quality_change

    def _update_expired_quality(self, item, quality_change):
        if self.quality_after_expiration is not None:
            item.quality = self.quality_after_expiration
        else:
            self._change_quality(item, quality_change)

    @staticmethod
    def _change_quality(item, change):
        for _ in range(abs(change)):
            if change > 0 and item.quality < MAX_QUALITY:
                item.quality += QUALITY_STEP
            elif change < 0 and item.quality > MIN_QUALITY:
                item.quality -= QUALITY_STEP


class BackstagePassUpdater(ItemUpdater):
    def __init__(self):
        super().__init__(quality_after_expiration=MIN_QUALITY)

    def _quality_change(self, item):
        change = QUALITY_STEP
        if item.sell_in <= TEN_DAYS_THRESHOLD:
            change += QUALITY_STEP
        if item.sell_in <= FIVE_DAYS_THRESHOLD:
            change += QUALITY_STEP
        return change


class GildedRose:
    _default_updater = ItemUpdater()
    _updaters = {
        AGED_BRIE: ItemUpdater(quality_change=QUALITY_STEP),
        BACKSTAGE_PASSES: BackstagePassUpdater(),
        CONJURED: ItemUpdater(
            quality_change=CONJURED_QUALITY_CHANGE,
            clamp_quality_to_minimum=True,
        ),
        SULFURAS: ItemUpdater(quality_change=0, sell_in_change=0),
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
