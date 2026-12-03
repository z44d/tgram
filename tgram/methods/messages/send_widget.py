import tgram
from tgram.types import (
    ForceReply,
    InlineKeyboardMarkup,
    Message,
    MessageEntity,
    ParseMode,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove,
    ReplyParameters,
)
from tgram.utils import convert_to_inline_keyboard_markup, get_parse_mode


class SendWidget:
    async def send_widget(
        self: "tgram.TgBot",
        chat_id: int | str,
        html: str,
        message_thread_id: int | None = None,
        width: int | None = None,
        height: int | None = None,
        public_data: str | None = None,
        chat_data: str | None = None,
        caption: str | None = None,
        parse_mode: ParseMode = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        allow_queries: bool | None = None,
        is_shared: bool | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
        allow_paid_broadcast: bool | None = None,
        message_effect_id: str | None = None,
        reply_parameters: ReplyParameters = None,
        reply_markup: InlineKeyboardMarkup
        | ReplyKeyboardMarkup
        | ReplyKeyboardRemove
        | ForceReply = None,
    ) -> Message:
        """
        Use this method to send a message with an HTML widget. Currently, in the production environment,
        widgets can be sent only to private chats, and sent widgets automatically have protected content
        and therefore can't be forwarded.

        Telegram documentation: https://core.telegram.org/bots/api#sendwidget

        :param chat_id: Unique identifier for the target chat or username of the target supergroup in the format @username
        :type chat_id: :obj:`int` or :obj:`str`

        :param html: HTML code of the widget, 1-32768 bytes. The code must not exceed 4096 bytes when compressed
            by zlib with the maximum compression level.
        :type html: :obj:`str`

        :param message_thread_id: Unique identifier for the target message thread (topic) of a forum;
            for forum supergroups and private chats of bots with forum topic mode enabled only
        :type message_thread_id: :obj:`int`

        :param width: Width of the widget in logical pixels; omit if the widget must occupy the whole width
            of the message bubble. The width is clamped by the app to the range from 200 to the maximum width
            of the message bubble.
        :type width: :obj:`int`

        :param height: Height of the widget in logical pixels; omit if the height of the widget isn't fixed.
            The height is clamped by the app to the range 50-600.
        :type height: :obj:`int`

        :param public_data: Public data of the widget, 0-1024 bytes, which will be available wherever the widget
            is shown. If the widget is shared, then all messages with it will have the same public data.
        :type public_data: :obj:`str`

        :param chat_data: Data of the widget, which is specific to the message, 0-1024 bytes
        :type chat_data: :obj:`str`

        :param caption: Widget caption, 0-1024 characters after entities parsing
        :type caption: :obj:`str`

        :param parse_mode: Mode for parsing entities in the widget caption
        :type parse_mode: :obj:`str`

        :param caption_entities: A JSON-serialized list of special entities that appear in the caption;
            can be specified instead of parse_mode
        :type caption_entities: :obj:`list` of :class:`tgram.types.MessageEntity`

        :param show_caption_above_media: Pass True if the caption must be shown above the widget
        :type show_caption_above_media: :obj:`bool`

        :param allow_queries: Pass True to allow the widget to send queries to the bot
        :type allow_queries: :obj:`bool`

        :param is_shared: Pass True to create a shared widget, which can be sent again using the method
            sendSharedWidget
        :type is_shared: :obj:`bool`

        :param disable_notification: Sends the message silently. Users will receive a notification with no sound.
        :type disable_notification: :obj:`bool`

        :param protect_content: Protects the contents of the sent message from forwarding and saving
        :type protect_content: :obj:`bool`

        :param allow_paid_broadcast: Pass True to allow up to 1000 messages per second, ignoring broadcasting
            limits for a fee of 0.1 Telegram Stars per message.
        :type allow_paid_broadcast: :obj:`bool`

        :param message_effect_id: Unique identifier of the message effect to be added to the message;
            for private chats only
        :type message_effect_id: :obj:`str`

        :param reply_parameters: Description of the message to reply to
        :type reply_parameters: :class:`tgram.types.ReplyParameters`

        :param reply_markup: Additional interface options. A JSON-serialized object for an inline keyboard,
            custom reply keyboard, instructions to remove a reply keyboard or to force a reply from the user.
        :type reply_markup: :class:`tgram.types.InlineKeyboardMarkup` or :class:`tgram.types.ReplyKeyboardMarkup`
            or :class:`tgram.types.ReplyKeyboardRemove` or :class:`tgram.types.ForceReply`

        :return: On success, the sent Message is returned.
        :rtype: :class:`tgram.types.Message`
        """
        result = await self(
            "sendWidget",
            chat_id=chat_id,
            message_thread_id=message_thread_id,
            html=html,
            width=width,
            height=height,
            public_data=public_data,
            chat_data=chat_data,
            caption=caption,
            parse_mode=get_parse_mode(self, parse_mode),
            caption_entities=caption_entities,
            show_caption_above_media=show_caption_above_media,
            allow_queries=allow_queries,
            is_shared=is_shared,
            disable_notification=disable_notification,
            protect_content=protect_content
            if protect_content is not None
            else self.protect_content,
            allow_paid_broadcast=allow_paid_broadcast,
            message_effect_id=message_effect_id,
            reply_parameters=reply_parameters,
            reply_markup=convert_to_inline_keyboard_markup(reply_markup)
            if isinstance(reply_markup, list)
            else reply_markup,
        )
        return Message._parse(me=self, d=result.get("result", {}))
