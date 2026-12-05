from typing import Optional

import tgram

from .type_ import Type_


class InputSharedWidgetMessageContent(Type_):
    """
    Represents the content of a message with a shared widget to be sent as the result of an inline query.
    Currently, widgets can't be sent in response to inline queries in the production environment.

    Telegram Documentation: https://core.telegram.org/bots/api#inputsharedwidgetmessagecontent

    :param widget_id: Unique identifier of the shared widget created by the bot
    :type widget_id: :obj:`str`

    :param chat_data: Optional. Data of the widget, which is specific to the message, 0-1024 bytes
    :type chat_data: :obj:`str`

    :param caption: Optional. Widget caption, 0-1024 characters after entities parsing
    :type caption: :obj:`str`

    :param parse_mode: Optional. Mode for parsing entities in the widget caption
    :type parse_mode: :obj:`str`

    :param caption_entities: Optional. List of special entities that appear in the caption; can be specified
        instead of parse_mode
    :type caption_entities: :obj:`list` of :class:`tgram.types.MessageEntity`

    :param show_caption_above_media: Optional. Pass True if the caption must be shown above the widget
    :type show_caption_above_media: :obj:`bool`

    :return: Instance of the class
    :rtype: :class:`tgram.types.InputSharedWidgetMessageContent`
    """

    def __init__(
        self,
        widget_id: "str | None" = None,
        chat_data: "str | None" = None,
        caption: "str | None" = None,
        parse_mode: "str | None" = None,
        caption_entities: list["tgram.types.MessageEntity"] | None = None,
        show_caption_above_media: "bool | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.widget_id = widget_id
        self.chat_data = chat_data
        self.caption = caption
        self.parse_mode = parse_mode
        self.caption_entities = caption_entities
        self.show_caption_above_media = show_caption_above_media

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.InputSharedWidgetMessageContent"]:
        return (
            InputSharedWidgetMessageContent(
                me=me,
                json=d,
                widget_id=d.get("widget_id"),
                chat_data=d.get("chat_data"),
                caption=d.get("caption"),
                parse_mode=d.get("parse_mode"),
                caption_entities=[
                    tgram.types.MessageEntity._parse(me=me, d=i)
                    for i in d.get("caption_entities")
                ]
                if d.get("caption_entities")
                else None,
                show_caption_above_media=d.get("show_caption_above_media"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
