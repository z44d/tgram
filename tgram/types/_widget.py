from typing import Optional

import tgram

from .type_ import Type_


class Widget(Type_):
    """
    This object describes an HTML widget.

    Telegram Documentation: https://core.telegram.org/bots/api#widget

    :param id: Optional. Unique identifier of the shared widget, which can be used to send the widget again
        using the method sendSharedWidget; omitted if the widget isn't shared
    :type id: :obj:`str`

    :param width: Optional. Width of the widget in logical pixels; omitted if the widget must occupy the whole
        width of the message bubble
    :type width: :obj:`int`

    :param height: Optional. Height of the widget in logical pixels; omitted if the height of the widget isn't fixed
    :type height: :obj:`int`

    :param html: HTML code of the widget
    :type html: :obj:`str`

    :param public_data: Optional. Public data of the widget, which is available wherever the widget is shown.
        All messages with a shared widget have the same public data.
    :type public_data: :obj:`str`

    :param chat_data: Optional. Data of the widget, which is specific to the message
    :type chat_data: :obj:`str`

    :return: Instance of the class
    :rtype: :class:`tgram.types.Widget`
    """

    def __init__(
        self,
        id: "str | None" = None,
        width: "int | None" = None,
        height: "int | None" = None,
        html: "str | None" = None,
        public_data: "str | None" = None,
        chat_data: "str | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.id = id
        self.width = width
        self.height = height
        self.html = html
        self.public_data = public_data
        self.chat_data = chat_data

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.Widget"]:
        return (
            Widget(
                me=me,
                json=d,
                id=d.get("id"),
                width=d.get("width"),
                height=d.get("height"),
                html=d.get("html"),
                public_data=d.get("public_data"),
                chat_data=d.get("chat_data"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
