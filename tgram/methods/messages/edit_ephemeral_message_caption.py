import tgram
from tgram.types import (
    InlineKeyboardMarkup,
    Message,
    MessageEntity,
    ParseMode,
)
from tgram.utils import convert_to_inline_keyboard_markup, get_parse_mode


class EditEphemeralMessageCaption:
    async def edit_ephemeral_message_caption(
        self: "tgram.TgBot",
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        caption: str | None = None,
        parse_mode: ParseMode = None,
        caption_entities: list[MessageEntity] | None = None,
        show_caption_above_media: bool | None = None,
        reply_markup: InlineKeyboardMarkup = None,
    ) -> Message | bool:
        """
        Use this method to edit the caption of an ephemeral message. Note that it is not guaranteed that the user
        will receive the message edit event, especially if they are offline. On success, True is returned.

        Telegram documentation: https://core.telegram.org/bots/api#editephemeralmessagecaption

        :param chat_id: Unique identifier for the target chat or username of the target supergroup in the format @username
        :type chat_id: :obj:`int` or :obj:`str`

        :param receiver_user_id: Identifier of the user who received the message
        :type receiver_user_id: :obj:`int`

        :param ephemeral_message_id: Identifier of the ephemeral message to edit
        :type ephemeral_message_id: :obj:`int`

        :param caption: New caption of the message, 0-1024 characters after entities parsing
        :type caption: :obj:`str`

        :param parse_mode: Mode for parsing entities in the message caption
        :type parse_mode: :obj:`str`

        :param caption_entities: A JSON-serialized list of special entities that appear in the caption; can be specified instead of parse_mode
        :type caption_entities: :obj:`list` of :class:`tgram.types.MessageEntity`

        :param show_caption_above_media: Pass True if the caption must be shown above the message media.
            Supported only for animation, live photo, photo and video messages.
        :type show_caption_above_media: :obj:`bool`

        :param reply_markup: A JSON-serialized object for an inline keyboard
        :type reply_markup: :class:`tgram.types.InlineKeyboardMarkup`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "editEphemeralMessageCaption",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
            caption=caption,
            parse_mode=get_parse_mode(self, parse_mode),
            caption_entities=caption_entities,
            show_caption_above_media=show_caption_above_media,
            reply_markup=convert_to_inline_keyboard_markup(reply_markup)
            if isinstance(reply_markup, list)
            else reply_markup,
        )
        parsed = result.get("result", {})
        return Message._parse(me=self, d=parsed) if isinstance(parsed, dict) else parsed
