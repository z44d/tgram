from typing import Optional

import tgram

from .type_ import Type_


class RichMessageButton(Type_):
    """
    This object represents a button in a RichMessage. Exactly one of the fields other than text and style
    must be used to specify the type of the button.

    Telegram Documentation: https://core.telegram.org/bots/api#richmessagebutton

    :param text: Text of the button. May contain only plain text, RichTextCustomEmoji and RichTextDateTime entities
    :type text: :class:`tgram.types.RichText`

    :param style: Optional. Style of the button. Must be one of "danger", "success", "primary", or "link"
        (the button is shown as a regular link without borders). Apps may use theme-specific colors for the button
        background and text based on the style. The style "link" is allowed only for callback buttons.
    :type style: :obj:`str`

    :param url: Optional. HTTP or tg:// URL to be opened when the button is pressed. Links tg://user?id=<user_id>
        can be used to mention a user by their identifier without using a username, if this is allowed by their
        privacy settings.
    :type url: :obj:`str`

    :param callback_data: Optional. Data to be sent in a callback query to the bot when the button is pressed, 1-64 bytes
    :type callback_data: :obj:`str`

    :param web_app: Optional. Description of the Web App that will be launched when the user presses the button.
        The Web App will be able to send an arbitrary message on behalf of the user using the method
        answerWebAppQuery. Available only in private chats between a user and the bot. Not supported for messages
        sent on behalf of a business account.
    :type web_app: :class:`tgram.types.WebAppInfo`

    :param login_url: Optional. An HTTPS URL used to automatically authorize the user. Can be used as a replacement
        for the Telegram Login Widget. Not supported for ephemeral messages.
    :type login_url: :class:`tgram.types.LoginUrl`

    :param switch_inline_query: Optional. If set, pressing the button will prompt the user to select one of their
        chats, open that chat and insert the bot's username and the specified inline query in the input field.
        May be empty, in which case just the bot's username will be inserted. Not supported for messages sent in
        channel direct messages chats and on behalf of a business account.
    :type switch_inline_query: :obj:`str`

    :param switch_inline_query_current_chat: Optional. If set, pressing the button will insert the bot's username
        and the specified inline query in the current chat's input field. May be empty, in which case only the bot's
        username will be inserted. Not supported in channels and for messages sent in channel direct messages chats
        and on behalf of a business account.
    :type switch_inline_query_current_chat: :obj:`str`

    :param switch_inline_query_chosen_chat: Optional. If set, pressing the button will prompt the user to select one
        of their chats of the specified type, open that chat and insert the bot's username and the specified inline
        query in the input field. Not supported for messages sent in channel direct messages chats and on behalf of
        a business account.
    :type switch_inline_query_chosen_chat: :class:`tgram.types.SwitchInlineQueryChosenChat`

    :param copy_text: Optional. A button that copies the specified text to the clipboard
    :type copy_text: :class:`tgram.types.CopyTextButton`

    :param disabled: Optional. If set, then the button is disabled and does nothing
    :type disabled: :class:`tgram.types.DisabledButton`

    :return: Instance of the class
    :rtype: :class:`tgram.types.RichMessageButton`
    """

    def __init__(
        self,
        text: "tgram.types.RichText" = None,
        style: "str | None" = None,
        url: "str | None" = None,
        callback_data: "str | None" = None,
        web_app: "tgram.types.WebAppInfo" = None,
        login_url: "tgram.types.LoginUrl" = None,
        switch_inline_query: "str | None" = None,
        switch_inline_query_current_chat: "str | None" = None,
        switch_inline_query_chosen_chat: "tgram.types.SwitchInlineQueryChosenChat" = None,
        copy_text: "tgram.types.CopyTextButton" = None,
        disabled: "tgram.types.DisabledButton" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.text = text
        self.style = style
        self.url = url
        self.callback_data = callback_data
        self.web_app = web_app
        self.login_url = login_url
        self.switch_inline_query = switch_inline_query
        self.switch_inline_query_current_chat = switch_inline_query_current_chat
        self.switch_inline_query_chosen_chat = switch_inline_query_chosen_chat
        self.copy_text = copy_text
        self.disabled = disabled

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.RichMessageButton"]:
        return (
            RichMessageButton(
                me=me,
                json=d,
                text=tgram.utils.rich_text_parse(me, d.get("text"))
                if d.get("text")
                else None,
                style=d.get("style"),
                url=d.get("url"),
                callback_data=d.get("callback_data"),
                web_app=tgram.types.WebAppInfo._parse(me=me, d=d.get("web_app"))
                if d.get("web_app")
                else None,
                login_url=tgram.types.LoginUrl._parse(me=me, d=d.get("login_url"))
                if d.get("login_url")
                else None,
                switch_inline_query=d.get("switch_inline_query"),
                switch_inline_query_current_chat=d.get(
                    "switch_inline_query_current_chat"
                ),
                switch_inline_query_chosen_chat=tgram.types.SwitchInlineQueryChosenChat._parse(
                    me=me, d=d.get("switch_inline_query_chosen_chat")
                )
                if d.get("switch_inline_query_chosen_chat")
                else None,
                copy_text=tgram.types.CopyTextButton._parse(me=me, d=d.get("copy_text"))
                if d.get("copy_text")
                else None,
                disabled=tgram.types.DisabledButton._parse(me=me, d=d.get("disabled")),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
