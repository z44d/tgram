from typing import Optional

import tgram

from .type_ import Type_


class ChatShareThemeUniqueGift(Type_):
    """
    The theme based on a unique gift owned by the user or the chat.

    Telegram documentation: https://core.telegram.org/bots/api#chatsharethemeuniquegift

    :param type: Type of the theme, always “unique_gift”
    :type type: :obj:`str`

    :param gift: The gift
    :type gift: :class:`tgram.types.UniqueGift`

    :return: Instance of the class
    :rtype: :class:`tgram.types.ChatShareThemeUniqueGift`
    """

    def __init__(
        self,
        type: "str | None" = None,
        gift: "tgram.types.UniqueGift" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.gift = gift

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.ChatShareThemeUniqueGift"]:
        return (
            ChatShareThemeUniqueGift(
                me=me,
                json=d,
                type=d.get("type"),
                gift=tgram.types.UniqueGift._parse(me=me, d=d.get("gift")),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
