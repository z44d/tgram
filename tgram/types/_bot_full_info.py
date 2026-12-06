from typing import Optional

import tgram

from .type_ import Type_


class BotFullInfo(Type_):
    """
    This object contains full information about the bot itself.

    Telegram Documentation: https://core.telegram.org/bots/api#botfullinfo

    :param id: Unique identifier for this bot. This number may have more than 32 significant bits and some
        programming languages may have difficulty/silent defects in interpreting it. But it has at most 52
        significant bits, so a 64-bit integer or double-precision float type is safe for storing this identifier.
    :type id: :obj:`int`

    :param is_bot: Always True
    :type is_bot: :obj:`bool`

    :param first_name: Bot's first name
    :type first_name: :obj:`str`

    :param username: Optional. Bot's username
    :type username: :obj:`str`

    :param active_usernames: Optional. If non-empty, the list of all active usernames of the bot
    :type active_usernames: :obj:`list` of :obj:`str`

    :param can_join_groups: True, if the bot can be added to groups
    :type can_join_groups: :obj:`bool`

    :param can_read_all_group_messages: True, if privacy mode is disabled for the bot
    :type can_read_all_group_messages: :obj:`bool`

    :param supports_guest_queries: True, if the bot supports guest queries from chats it is not a member of
    :type supports_guest_queries: :obj:`bool`

    :param supports_inline_queries: True, if the bot supports inline queries
    :type supports_inline_queries: :obj:`bool`

    :param inline_query_placeholder: Optional. Placeholder for inline queries, which is shown in the input field
        after the bot's username; omitted if the default placeholder is used
    :type inline_query_placeholder: :obj:`str`

    :param needs_inline_query_location: True, if the bot requests the location of the user with every inline query
    :type needs_inline_query_location: :obj:`bool`

    :param can_connect_to_business: True, if the bot can be connected to a user account to manage it
    :type can_connect_to_business: :obj:`bool`

    :param has_main_web_app: True, if the bot has a main Web App
    :type has_main_web_app: :obj:`bool`

    :param has_topics_enabled: True, if the bot has forum topic mode enabled in private chats
    :type has_topics_enabled: :obj:`bool`

    :param allows_users_to_create_topics: True, if the bot allows users to create and delete topics in private chats
    :type allows_users_to_create_topics: :obj:`bool`

    :param has_topic_sidebar: True, if topics in private chats with the bot are shown in a sidebar
    :type has_topic_sidebar: :obj:`bool`

    :param can_manage_bots: True, if other bots can be created to be controlled by the bot
    :type can_manage_bots: :obj:`bool`

    :param supports_join_request_queries: True, if the bot supports join request queries and can be assigned to
        process them
    :type supports_join_request_queries: :obj:`bool`

    :return: Instance of the class
    :rtype: :class:`tgram.types.BotFullInfo`
    """

    def __init__(
        self,
        id: "int | None" = None,
        is_bot: "bool | None" = None,
        first_name: "str | None" = None,
        username: "str | None" = None,
        active_usernames: list["str"] | None = None,
        can_join_groups: "bool | None" = None,
        can_read_all_group_messages: "bool | None" = None,
        supports_guest_queries: "bool | None" = None,
        supports_inline_queries: "bool | None" = None,
        inline_query_placeholder: "str | None" = None,
        needs_inline_query_location: "bool | None" = None,
        can_connect_to_business: "bool | None" = None,
        has_main_web_app: "bool | None" = None,
        has_topics_enabled: "bool | None" = None,
        allows_users_to_create_topics: "bool | None" = None,
        has_topic_sidebar: "bool | None" = None,
        can_manage_bots: "bool | None" = None,
        supports_join_request_queries: "bool | None" = None,
        me: "tgram.TgBot" = None,
        json: "dict | None" = None,
    ):
        super().__init__(me=me, json=json)
        self.id = id
        self.is_bot = is_bot
        self.first_name = first_name
        self.username = username
        self.active_usernames = active_usernames
        self.can_join_groups = can_join_groups
        self.can_read_all_group_messages = can_read_all_group_messages
        self.supports_guest_queries = supports_guest_queries
        self.supports_inline_queries = supports_inline_queries
        self.inline_query_placeholder = inline_query_placeholder
        self.needs_inline_query_location = needs_inline_query_location
        self.can_connect_to_business = can_connect_to_business
        self.has_main_web_app = has_main_web_app
        self.has_topics_enabled = has_topics_enabled
        self.allows_users_to_create_topics = allows_users_to_create_topics
        self.has_topic_sidebar = has_topic_sidebar
        self.can_manage_bots = can_manage_bots
        self.supports_join_request_queries = supports_join_request_queries

    @staticmethod
    def _parse(
        me: "tgram.TgBot" = None, d: dict | None = None, force: bool | None = None
    ) -> Optional["tgram.types.BotFullInfo"]:
        return (
            BotFullInfo(
                me=me,
                json=d,
                id=d.get("id"),
                is_bot=d.get("is_bot"),
                first_name=d.get("first_name"),
                username=d.get("username"),
                active_usernames=d.get("active_usernames"),
                can_join_groups=d.get("can_join_groups"),
                can_read_all_group_messages=d.get("can_read_all_group_messages"),
                supports_guest_queries=d.get("supports_guest_queries"),
                supports_inline_queries=d.get("supports_inline_queries"),
                inline_query_placeholder=d.get("inline_query_placeholder"),
                needs_inline_query_location=d.get("needs_inline_query_location"),
                can_connect_to_business=d.get("can_connect_to_business"),
                has_main_web_app=d.get("has_main_web_app"),
                has_topics_enabled=d.get("has_topics_enabled"),
                allows_users_to_create_topics=d.get("allows_users_to_create_topics"),
                has_topic_sidebar=d.get("has_topic_sidebar"),
                can_manage_bots=d.get("can_manage_bots"),
                supports_join_request_queries=d.get("supports_join_request_queries"),
            )
            if d and (force or me and __class__.__name__ not in me._custom_types)
            else None
            if not d
            else Type_._custom_parse(
                __class__._parse(me=me, d=d, force=True),
                me._custom_types.get(__class__.__name__),
            )
        )
