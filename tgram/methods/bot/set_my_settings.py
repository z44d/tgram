import tgram
from tgram.types import CallbackQueryMode


class SetMySettings:
    async def set_my_settings(
        self: "tgram.TgBot",
        supports_inline_queries: bool | None = None,
        inline_query_placeholder: str | None = None,
        needs_inline_query_location: bool | None = None,
        inline_feedback_share_denominator: int | None = None,
        can_join_groups: bool | None = None,
        can_read_all_group_messages: bool | None = None,
        can_connect_to_business: bool | None = None,
        can_manage_bots: bool | None = None,
        supports_guest_queries: bool | None = None,
        supports_join_request_queries: bool | None = None,
        has_topics_enabled: bool | None = None,
        allows_users_to_create_topics: bool | None = None,
        has_topic_sidebar: bool | None = None,
        can_communicate_with_bots: bool | None = None,
        callback_query_mode: CallbackQueryMode = None,
    ) -> bool:
        """
        Use this method to change the settings of the bot. Settings that aren't specified remain unchanged.
        Returns True on success.

        Telegram documentation: https://core.telegram.org/bots/api#setmysettings

        :param supports_inline_queries: Pass True to enable inline mode for the bot or False to disable it
        :type supports_inline_queries: :obj:`bool`

        :param inline_query_placeholder: New placeholder for inline queries, which is shown in the input field after
            the bot's username. Pass an empty string to use the default placeholder.
        :type inline_query_placeholder: :obj:`str`

        :param needs_inline_query_location: Pass True to request the location of the user with every inline query to
            the bot or False to stop requesting it
        :type needs_inline_query_location: :obj:`bool`

        :param inline_feedback_share_denominator: Denominator of the share of chosen inline results received by the
            bot; the bot receives 1 out of inline_feedback_share_denominator chosen results. Must be one of 1, 10, 100,
            or 1000. Pass 0 to stop receiving chosen inline results.
        :type inline_feedback_share_denominator: :obj:`int`

        :param can_join_groups: Pass True to allow adding the bot to groups or False to disallow it
        :type can_join_groups: :obj:`bool`

        :param can_read_all_group_messages: Pass True to disable privacy mode for the bot or False to enable it
        :type can_read_all_group_messages: :obj:`bool`

        :param can_connect_to_business: Pass True to allow connecting the bot to user accounts to manage them or False
            to disallow it
        :type can_connect_to_business: :obj:`bool`

        :param can_manage_bots: Pass True to allow creating other bots that will be controlled by the bot or False to
            disallow it
        :type can_manage_bots: :obj:`bool`

        :param supports_guest_queries: Pass True to allow guest queries to the bot from chats it isn't a member of or
            False to disallow them
        :type supports_guest_queries: :obj:`bool`

        :param supports_join_request_queries: Pass True to allow assigning the bot to process join request queries or
            False to disallow it
        :type supports_join_request_queries: :obj:`bool`

        :param has_topics_enabled: Pass True to enable forum topic mode in private chats with the bot or False to
            disable it
        :type has_topics_enabled: :obj:`bool`

        :param allows_users_to_create_topics: Pass True to allow users to create and delete topics in private chats
            with the bot or False to disallow it
        :type allows_users_to_create_topics: :obj:`bool`

        :param has_topic_sidebar: Pass True to show topics in private chats with the bot in a sidebar or False to stop
            showing them in a sidebar
        :type has_topic_sidebar: :obj:`bool`

        :param can_communicate_with_bots: Pass True to allow the bot to communicate with other bots in groups, private
            chats, and through business accounts or False to disallow it
        :type can_communicate_with_bots: :obj:`bool`

        :param callback_query_mode: Mode in which the bot receives callback queries from buttons in messages sent by
            the bot. Must be one of “default” (the field message is always used and contains an InaccessibleMessage if
            the message is inaccessible to the bot), “auto” (the field inline_message_id is used instead of the field
            message if the message is inaccessible to the bot; the field message can still contain an inaccessible
            message if the message has just been deleted), or “inline” (the field inline_message_id is always used
            instead of the field message).
        :type callback_query_mode: :obj:`str`

        :return: On success, True is returned.
        :rtype: :obj:`bool`
        """
        result = await self(
            "setMySettings",
            supports_inline_queries=supports_inline_queries,
            inline_query_placeholder=inline_query_placeholder,
            needs_inline_query_location=needs_inline_query_location,
            inline_feedback_share_denominator=inline_feedback_share_denominator,
            can_join_groups=can_join_groups,
            can_read_all_group_messages=can_read_all_group_messages,
            can_connect_to_business=can_connect_to_business,
            can_manage_bots=can_manage_bots,
            supports_guest_queries=supports_guest_queries,
            supports_join_request_queries=supports_join_request_queries,
            has_topics_enabled=has_topics_enabled,
            allows_users_to_create_topics=allows_users_to_create_topics,
            has_topic_sidebar=has_topic_sidebar,
            can_communicate_with_bots=can_communicate_with_bots,
            callback_query_mode=callback_query_mode,
        )
        return result.get("result", {})
