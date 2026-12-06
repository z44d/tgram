from typing import Optional

import tgram

from .type_ import Type_


class ChatShareThemeBackdrops(Type_):
    """
    This object contains a list of backdrops, which can be used as the background of a theme of the screen for sharing
    a link to a user or a chat.

    Telegram documentation: https://core.telegram.org/bots/api#chatsharethemebackdrops

    :param backdrops: The list of backdrops
    :type backdrops: :obj:`list` of :class:`tgram.types.ChatShareThemeBackdrop`

    :return: Instance of the class
    :rtype: :class:`tgram.types.ChatShareThemeBackdrops`
    """

    def __init__(
        self,
        backdrops: list["tgram.types.ChatShareThemeBackdrop"] | None = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.backdrops = backdrops

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.ChatShareThemeBackdrops"]:
        return (
            ChatShareThemeBackdrops(
                me=me,
                json=d,
                backdrops=[
                    tgram.types.ChatShareThemeBackdrop._parse(me=me, d=i)
                    for i in d.get("backdrops")
                ]
                if d.get("backdrops")
                else None,
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
