from typing import Optional

import tgram

from .type_ import Type_


class EmojiTypeCustomEmoji(Type_):
    """
    A custom emoji.

    Telegram documentation: https://core.telegram.org/bots/api#emojitypecustomemoji

    :param type: Type of the emoji, always “custom_emoji”
    :type type: :obj:`str`

    :param custom_emoji_id: Identifier of the custom emoji. Use getCustomEmojiStickers to get full information about
        the sticker.
    :type custom_emoji_id: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.EmojiTypeCustomEmoji`
    """

    def __init__(
        self,
        type: "str | None" = None,
        custom_emoji_id: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.custom_emoji_id = custom_emoji_id

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.EmojiTypeCustomEmoji"]:
        return (
            EmojiTypeCustomEmoji(
                me=me,
                json=d,
                type=d.get("type"),
                custom_emoji_id=d.get("custom_emoji_id"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
