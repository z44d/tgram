from typing import Optional

import tgram

from .type_ import Type_


class ChatShareThemeEmoji(Type_):
    """
    The theme with emoji placed on a background.

    Telegram documentation: https://core.telegram.org/bots/api#chatsharethemeemoji

    :param type: Type of the theme, always “emoji”
    :type type: :obj:`str`

    :param emojis: The emoji; 0-6 regular or custom emoji
    :type emojis: :obj:`list` of :class:`tgram.types.EmojiType`

    :param background_backdrop_id: Optional. Identifier of the backdrop used as the background; omitted if the default
        background is used. Use getChatShareThemeBackdrops to get details about the backdrop.
    :type background_backdrop_id: :obj:`int`

    :return: Instance of the class
    :rtype: :class:`tgram.types.ChatShareThemeEmoji`
    """

    def __init__(
        self,
        type: "str | None" = None,
        emojis: list["tgram.types.EmojiType"] | None = None,
        background_backdrop_id: "int | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.type = type
        self.emojis = emojis
        self.background_backdrop_id = background_backdrop_id

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.ChatShareThemeEmoji"]:
        return (
            ChatShareThemeEmoji(
                me=me,
                json=d,
                type=d.get("type"),
                emojis=[
                    tgram.types.EmojiTypeEmoji._parse(me=me, d=i)
                    if i.get("type") == "emoji"
                    else tgram.types.EmojiTypeCustomEmoji._parse(me=me, d=i)
                    for i in d.get("emojis")
                ]
                if d.get("emojis")
                else None,
                background_backdrop_id=d.get("background_backdrop_id"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
