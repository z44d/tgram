from typing import Optional

import tgram

from .type_ import Type_


class ChatShareThemeBackdrop(Type_):
    """
    This object describes a backdrop, which can be used as the background of a theme of the screen for sharing a link
    to a user or a chat.

    Telegram documentation: https://core.telegram.org/bots/api#chatsharethemebackdrop

    :param id: Unique identifier of the backdrop
    :type id: :obj:`int`

    :param name: Name of the backdrop
    :type name: :obj:`str`

    :param colors: Colors of the backdrop
    :type colors: :class:`tgram.types.UniqueGiftBackdropColors`

    :return: Instance of the class
    :rtype: :class:`tgram.types.ChatShareThemeBackdrop`
    """

    def __init__(
        self,
        id: "int | None" = None,
        name: "str | None" = None,
        colors: "tgram.types.UniqueGiftBackdropColors" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.id = id
        self.name = name
        self.colors = colors

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.ChatShareThemeBackdrop"]:
        return (
            ChatShareThemeBackdrop(
                me=me,
                json=d,
                id=d.get("id"),
                name=d.get("name"),
                colors=tgram.types.UniqueGiftBackdropColors._parse(
                    me=me, d=d.get("colors")
                ),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
