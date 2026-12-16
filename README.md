# Kanji catalogue

Words for my Kanji of the Day iPhone widget. The widget reads these files straight from this repo, so an edit here reaches the widget at its next update (about every 12 hours, or when I tap ↻ on a new day).

## catalog.json

- `start`: the date that shows the first root. Each day after it moves one root down the list, and the list wraps around at the end.
- `roots`: one block per day. Each block is a list of words. **The first word is the root kanji on its own**, and every other word should start with that kanji. Tapping ↻ steps through the block in order and back to the root.
- Each word is `[word, kana, romaji, han_viet, meaning, note]`. The note can be `""`.
- Words of up to 4 kanji lay out best. Up to 60 words per root are used.
- Keep the whole file under 512 KB, which is about 5,000 words.

Inserting a new root before today's shifts which root shows on which day. Adding roots at the end keeps the current order.

## parts.json

Meanings for the parts of each kanji, keyed by the part as KanjiVG names it: `"part": ["shown as", "meaning"]`. A part that isn't listed is left out of the breakdown.

## Sources

- Brush calligraphy: [AnimCJK](https://github.com/parsimonhi/animCJK) (Arphic Public License)
- Strokes and parts: [KanjiVG](https://github.com/KanjiVG/kanjivg) (CC BY-SA 3.0)
