import tgram


class EditMessageWidgetData:
    async def edit_message_widget_data(
        self: "tgram.TgBot",
        chat_id: int | str | None = None,
        message_id: int | None = None,
        inline_message_id: str | None = None,
        public_data: str | None = None,
        chat_data: str | None = None,
    ) -> bool:
        """
        Use this method to edit data of a widget in a message sent by the bot or via the bot (for inline bots).
        Public data of a shared widget can be changed at most once per second. On success, True is returned.

        Telegram documentation: https://core.telegram.org/bots/api#editmessagewidgetdata

        :param chat_id: Required if inline_message_id is not specified. Unique identifier for the target chat
            or username of the target supergroup in the format @username
        :type chat_id: :obj:`int` or :obj:`str`

        :param message_id: Required if inline_message_id is not specified. Identifier of the message with the widget.
        :type message_id: :obj:`int`

        :param inline_message_id: Required if chat_id and message_id are not specified. Identifier of the inline message.
        :type inline_message_id: :obj:`str`

        :param public_data: New public data of the widget, 0-1024 bytes; pass an empty string to remove the public data.
            If omitted, then the public data isn't changed.
        :type public_data: :obj:`str`

        :param chat_data: New data of the widget, which is specific to the message, 0-1024 bytes; pass an empty string
            to remove the data. If omitted, then the data isn't changed.
        :type chat_data: :obj:`str`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "editMessageWidgetData",
            chat_id=chat_id,
            message_id=message_id,
            inline_message_id=inline_message_id,
            public_data=public_data,
            chat_data=chat_data,
        )
        return result.get("result", {})
