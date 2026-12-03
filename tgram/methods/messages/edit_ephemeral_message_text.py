import tgram
from tgram.types import (
    InlineKeyboardMarkup,
    InputRichMessage,
    LinkPreviewOptions,
    Message,
    MessageEntity,
    ParseMode,
)
from tgram.utils import convert_to_inline_keyboard_markup, get_parse_mode


class EditEphemeralMessageText:
    async def edit_ephemeral_message_text(
        self: "tgram.TgBot",
        chat_id: int | str,
        receiver_user_id: int,
        ephemeral_message_id: int,
        text: str | None = None,
        parse_mode: ParseMode = None,
        entities: list[MessageEntity] | None = None,
        rich_message: InputRichMessage = None,
        link_preview_options: LinkPreviewOptions = None,
        reply_markup: InlineKeyboardMarkup = None,
    ) -> Message | bool:
        """
        Use this method to edit an ephemeral text or rich message. Note that it is not guaranteed that the user
        will receive the message edit event, especially if they are offline. On success, True is returned.

        Telegram documentation: https://core.telegram.org/bots/api#editephemeralmessagetext

        :param chat_id: Unique identifier for the target chat or username of the target supergroup in the format @username
        :type chat_id: :obj:`int` or :obj:`str`

        :param receiver_user_id: Identifier of the user who received the message
        :type receiver_user_id: :obj:`int`

        :param ephemeral_message_id: Identifier of the ephemeral message to edit
        :type ephemeral_message_id: :obj:`int`

        :param text: New text of the message, 1-4096 characters after entity parsing; required if rich_message isn't specified
        :type text: :obj:`str`

        :param parse_mode: Mode for parsing entities in the message text
        :type parse_mode: :obj:`str`

        :param entities: A JSON-serialized list of special entities that appear in message text; can be specified instead of parse_mode
        :type entities: :obj:`list` of :class:`tgram.types.MessageEntity`

        :param rich_message: New rich content of the message; required if text isn't specified
        :type rich_message: :class:`tgram.types.InputRichMessage`

        :param link_preview_options: Link preview generation options for the message
        :type link_preview_options: :class:`tgram.types.LinkPreviewOptions`

        :param reply_markup: A JSON-serialized object for an inline keyboard
        :type reply_markup: :class:`tgram.types.InlineKeyboardMarkup`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "editEphemeralMessageText",
            chat_id=chat_id,
            receiver_user_id=receiver_user_id,
            ephemeral_message_id=ephemeral_message_id,
            text=text,
            parse_mode=get_parse_mode(self, parse_mode),
            entities=entities,
            rich_message=rich_message,
            link_preview_options=link_preview_options or self.link_preview_options,
            reply_markup=convert_to_inline_keyboard_markup(reply_markup)
            if isinstance(reply_markup, list)
            else reply_markup,
        )
        parsed = result.get("result", {})
        return Message._parse(me=self, d=parsed) if isinstance(parsed, dict) else parsed
