from typing import Optional

import tgram

from .type_ import Type_


class InputWidgetMessageContent(Type_):
    """
    Represents the content of a message with an HTML widget to be sent as the result of an inline query.
    Currently, widgets can't be sent in response to inline queries in the production environment.

    Telegram Documentation: https://core.telegram.org/bots/api#inputwidgetmessagecontent

    :param html: HTML code of the widget, 1-32768 bytes. The code must not exceed 4096 bytes when compressed
        by zlib with the maximum compression level.
    :type html: :obj:`str`

    :param width: Optional. Width of the widget in logical pixels; omit if the widget must occupy the whole
        width of the message bubble. The width is clamped by the app to the range from 200 to the maximum
        width of the message bubble.
    :type width: :obj:`int`

    :param height: Optional. Height of the widget in logical pixels; omit if the height of the widget isn't
        fixed. The height is clamped by the app to the range 50-600.
    :type height: :obj:`int`

    :param public_data: Optional. Public data of the widget, 0-1024 bytes, which will be available wherever
        the widget is shown. If the widget is shared, then all messages with it will have the same public data.
    :type public_data: :obj:`str`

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

    :param allow_queries: Optional. Pass True to allow the widget to send queries to the bot
    :type allow_queries: :obj:`bool`

    :param is_shared: Optional. Pass True to create a shared widget. Each message sent from the result creates
        a separate shared widget, whose identifier is received by the bot only in the field widget_id of queries
        from the widget. To send an existing shared widget in response to an inline query, use
        InputSharedWidgetMessageContent instead.
    :type is_shared: :obj:`bool`

    :return: Instance of the class
    :rtype: :class:`tgram.types.InputWidgetMessageContent`
    """

    def __init__(
        self,
        html: "str | None" = None,
        width: "int | None" = None,
        height: "int | None" = None,
        public_data: "str | None" = None,
        chat_data: "str | None" = None,
        caption: "str | None" = None,
        parse_mode: "str | None" = None,
        caption_entities: list["tgram.types.MessageEntity"] | None = None,
        show_caption_above_media: "bool | None" = None,
        allow_queries: "bool | None" = None,
        is_shared: "bool | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.html = html
        self.width = width
        self.height = height
        self.public_data = public_data
        self.chat_data = chat_data
        self.caption = caption
        self.parse_mode = parse_mode
        self.caption_entities = caption_entities
        self.show_caption_above_media = show_caption_above_media
        self.allow_queries = allow_queries
        self.is_shared = is_shared

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.InputWidgetMessageContent"]:
        return (
            InputWidgetMessageContent(
                me=me,
                json=d,
                html=d.get("html"),
                width=d.get("width"),
                height=d.get("height"),
                public_data=d.get("public_data"),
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
                allow_queries=d.get("allow_queries"),
                is_shared=d.get("is_shared"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
