from io import BytesIO as _BytesIo
from pathlib import Path as _Path
from typing import Literal as _Literal
from typing import Union as _Union

from ._accepted_gift_types import AcceptedGiftTypes
from ._affiliate_info import AffiliateInfo
from ._animation import Animation
from ._audio import Audio
from ._background_fill import BackgroundFill
from ._background_fill_freeform_gradient import BackgroundFillFreeformGradient
from ._background_fill_gradient import BackgroundFillGradient
from ._background_fill_solid import BackgroundFillSolid
from ._background_type import BackgroundType
from ._background_type_chat_theme import BackgroundTypeChatTheme
from ._background_type_fill import BackgroundTypeFill
from ._background_type_pattern import BackgroundTypePattern
from ._background_type_wallpaper import BackgroundTypeWallpaper
from ._birthdate import Birthdate
from ._bot_access_settings import BotAccessSettings
from ._bot_command import BotCommand
from ._bot_command_scope import BotCommandScope
from ._bot_command_scope_all_chat_administrators import (
    BotCommandScopeAllChatAdministrators,
)
from ._bot_command_scope_all_group_chats import BotCommandScopeAllGroupChats
from ._bot_command_scope_all_private_chats import BotCommandScopeAllPrivateChats
from ._bot_command_scope_chat import BotCommandScopeChat
from ._bot_command_scope_chat_administrators import BotCommandScopeChatAdministrators
from ._bot_command_scope_chat_member import BotCommandScopeChatMember
from ._bot_command_scope_default import BotCommandScopeDefault
from ._bot_description import BotDescription
from ._bot_full_info import BotFullInfo
from ._bot_name import BotName
from ._bot_short_description import BotShortDescription
from ._bot_subscription_updated import BotSubscriptionUpdated
from ._business_connection import BusinessConnection
from ._business_intro import BusinessIntro
from ._business_location import BusinessLocation
from ._business_messages_deleted import BusinessMessagesDeleted
from ._business_opening_hours import BusinessOpeningHours
from ._business_opening_hours_interval import BusinessOpeningHoursInterval
from ._callback_game import CallbackGame
from ._callback_query import CallbackQuery
from ._chat import Chat
from ._chat_administrator_rights import ChatAdministratorRights
from ._chat_background import ChatBackground
from ._chat_boost import ChatBoost
from ._chat_boost_added import ChatBoostAdded
from ._chat_boost_removed import ChatBoostRemoved
from ._chat_boost_source import ChatBoostSource
from ._chat_boost_source_gift_code import ChatBoostSourceGiftCode
from ._chat_boost_source_giveaway import ChatBoostSourceGiveaway
from ._chat_boost_source_premium import ChatBoostSourcePremium
from ._chat_boost_updated import ChatBoostUpdated
from ._chat_full_info import ChatFullInfo
from ._chat_invite_link import ChatInviteLink
from ._chat_join_request import ChatJoinRequest
from ._chat_location import ChatLocation
from ._chat_member import ChatMember
from ._chat_member_administrator import ChatMemberAdministrator
from ._chat_member_banned import ChatMemberBanned
from ._chat_member_left import ChatMemberLeft
from ._chat_member_member import ChatMemberMember
from ._chat_member_owner import ChatMemberOwner
from ._chat_member_restricted import ChatMemberRestricted
from ._chat_member_updated import ChatMemberUpdated
from ._chat_owner_changed import ChatOwnerChanged
from ._chat_owner_left import ChatOwnerLeft
from ._chat_permissions import ChatPermissions
from ._chat_photo import ChatPhoto
from ._chat_share_theme_backdrop import ChatShareThemeBackdrop
from ._chat_share_theme_backdrops import ChatShareThemeBackdrops
from ._chat_share_theme_emoji import ChatShareThemeEmoji
from ._chat_share_theme_unique_gift import ChatShareThemeUniqueGift
from ._chat_shared import ChatShared
from ._check_list import Checklist
from ._check_list_task import ChecklistTask
from ._check_list_tasks_added import ChecklistTasksAdded
from ._checklist_tasks_done import ChecklistTasksDone
from ._chosen_inline_result import ChosenInlineResult
from ._community import Community
from ._community_chat_added import CommunityChatAdded
from ._community_chat_joined import CommunityChatJoined
from ._community_chat_removed import CommunityChatRemoved
from ._contact import Contact
from ._copy_text_button import CopyTextButton
from ._dice import Dice
from ._direct_message_price_changed import DirectMessagePriceChanged
from ._direct_messages_topic import DirectMessagesTopic
from ._disabled_button import DisabledButton
from ._document import Document
from ._emoji_type_custom_emoji import EmojiTypeCustomEmoji
from ._emoji_type_emoji import EmojiTypeEmoji
from ._encrypted_credentials import EncryptedCredentials
from ._encrypted_passport_element import EncryptedPassportElement
from ._ephemeral_message_parameters import EphemeralMessageParameters
from ._external_reply_info import ExternalReplyInfo
from ._file import File
from ._force_reply import ForceReply
from ._forum_topic import ForumTopic
from ._forum_topic_closed import ForumTopicClosed
from ._forum_topic_created import ForumTopicCreated
from ._forum_topic_edited import ForumTopicEdited
from ._forum_topic_reopened import ForumTopicReopened
from ._game import Game
from ._game_high_score import GameHighScore
from ._general_forum_topic_hidden import GeneralForumTopicHidden
from ._general_forum_topic_unhidden import GeneralForumTopicUnhidden
from ._gift import Gift
from ._gift_background import GiftBackground
from ._gift_info import GiftInfo
from ._gifts import Gifts
from ._giveaway import Giveaway
from ._giveaway_completed import GiveawayCompleted
from ._giveaway_created import GiveawayCreated
from ._giveaway_winners import GiveawayWinners
from ._inaccessible_message import InaccessibleMessage
from ._inline_keyboard_button import InlineKeyboardButton
from ._inline_keyboard_markup import InlineKeyboardMarkup
from ._inline_query import InlineQuery
from ._inline_query_result_article import InlineQueryResultArticle
from ._inline_query_result_audio import InlineQueryResultAudio
from ._inline_query_result_cached_audio import InlineQueryResultCachedAudio
from ._inline_query_result_cached_document import InlineQueryResultCachedDocument
from ._inline_query_result_cached_gif import InlineQueryResultCachedGif
from ._inline_query_result_cached_mpeg4_gif import InlineQueryResultCachedMpeg4Gif
from ._inline_query_result_cached_photo import InlineQueryResultCachedPhoto
from ._inline_query_result_cached_sticker import InlineQueryResultCachedSticker
from ._inline_query_result_cached_video import InlineQueryResultCachedVideo
from ._inline_query_result_cached_voice import InlineQueryResultCachedVoice
from ._inline_query_result_contact import InlineQueryResultContact
from ._inline_query_result_document import InlineQueryResultDocument
from ._inline_query_result_game import InlineQueryResultGame
from ._inline_query_result_gif import InlineQueryResultGif
from ._inline_query_result_location import InlineQueryResultLocation
from ._inline_query_result_mpeg4_gif import InlineQueryResultMpeg4Gif
from ._inline_query_result_photo import InlineQueryResultPhoto
from ._inline_query_result_venue import InlineQueryResultVenue
from ._inline_query_result_video import InlineQueryResultVideo
from ._inline_query_result_voice import InlineQueryResultVoice
from ._inline_query_results_button import InlineQueryResultsButton
from ._input_checklist import InputChecklist
from ._input_checklist_task import InputChecklistTask
from ._input_contact_message_content import InputContactMessageContent
from ._input_invoice_message_content import InputInvoiceMessageContent
from ._input_location_message_content import InputLocationMessageContent
from ._input_media_animation import InputMediaAnimation
from ._input_media_audio import InputMediaAudio
from ._input_media_document import InputMediaDocument
from ._input_media_link import InputMediaLink
from ._input_media_live_photo import InputMediaLivePhoto
from ._input_media_location import InputMediaLocation
from ._input_media_photo import InputMediaPhoto
from ._input_media_sticker import InputMediaSticker
from ._input_media_venue import InputMediaVenue
from ._input_media_video import InputMediaVideo
from ._input_media_voice_note import InputMediaVoiceNote
from ._input_message_content import InputMessageContent
from ._input_paid_media_live_photo import InputPaidMediaLivePhoto
from ._input_paid_media_photo import InputPaidMediaPhoto
from ._input_paid_media_video import InputPaidMediaVideo
from ._input_poll_media import InputPollMedia
from ._input_poll_option import InputPollOption
from ._input_poll_option_media import InputPollOptionMedia
from ._input_profile_photo import InputProfilePhotoAnimated, InputProfilePhotoStatic
from ._input_rich_block import InputRichBlock
from ._input_rich_block_anchor import InputRichBlockAnchor
from ._input_rich_block_animation import InputRichBlockAnimation
from ._input_rich_block_audio import InputRichBlockAudio
from ._input_rich_block_block_quotation import InputRichBlockBlockQuotation
from ._input_rich_block_buttons import InputRichBlockButtons
from ._input_rich_block_collage import InputRichBlockCollage
from ._input_rich_block_details import InputRichBlockDetails
from ._input_rich_block_divider import InputRichBlockDivider
from ._input_rich_block_document import InputRichBlockDocument
from ._input_rich_block_expandable_block_quotation import (
    InputRichBlockExpandableBlockQuotation,
)
from ._input_rich_block_footer import InputRichBlockFooter
from ._input_rich_block_list import InputRichBlockList
from ._input_rich_block_list_item import InputRichBlockListItem
from ._input_rich_block_map import InputRichBlockMap
from ._input_rich_block_mathematical_expression import (
    InputRichBlockMathematicalExpression,
)
from ._input_rich_block_paragraph import InputRichBlockParagraph
from ._input_rich_block_photo import InputRichBlockPhoto
from ._input_rich_block_preformatted import InputRichBlockPreformatted
from ._input_rich_block_pull_quotation import InputRichBlockPullQuotation
from ._input_rich_block_section_heading import InputRichBlockSectionHeading
from ._input_rich_block_slideshow import InputRichBlockSlideshow
from ._input_rich_block_table import InputRichBlockTable
from ._input_rich_block_table_cell import InputRichBlockTableCell
from ._input_rich_block_thinking import InputRichBlockThinking
from ._input_rich_block_video import InputRichBlockVideo
from ._input_rich_block_voice_note import InputRichBlockVoiceNote
from ._input_rich_message import InputRichMessage
from ._input_rich_message_content import InputRichMessageContent
from ._input_rich_message_media import InputRichMessageMedia
from ._input_shared_widget_message_content import InputSharedWidgetMessageContent
from ._input_sticker import InputSticker
from ._input_story_content import InputStoryContentPhoto, InputStoryContentVideo
from ._input_text_message_content import InputTextMessageContent
from ._input_venue_message_content import InputVenueMessageContent
from ._input_widget_message_content import InputWidgetMessageContent
from ._invoice import Invoice
from ._keyboard_button import KeyboardButton
from ._keyboard_button_poll_type import KeyboardButtonPollType
from ._keyboard_button_request_chat import KeyboardButtonRequestChat
from ._keyboard_button_request_managed_bot import KeyboardButtonRequestManagedBot
from ._keyboard_button_request_users import KeyboardButtonRequestUsers
from ._labeled_price import LabeledPrice
from ._link import Link
from ._link_preview_options import LinkPreviewOptions
from ._listener import Listener
from ._live_photo import LivePhoto
from ._location import Location
from ._location_address import LocationAddress
from ._login_url import LoginUrl
from ._managed_bot_created import ManagedBotCreated
from ._managed_bot_updated import ManagedBotUpdated
from ._mask_position import MaskPosition
from ._menu_button import MenuButton
from ._menu_button_commands import MenuButtonCommands
from ._menu_button_default import MenuButtonDefault
from ._menu_button_web_app import MenuButtonWebApp
from ._message import Message
from ._message_auto_delete_timer_changed import MessageAutoDeleteTimerChanged
from ._message_entity import MessageEntity
from ._message_generation_stopped import MessageGenerationStopped
from ._message_id import MessageId
from ._message_origin_channel import MessageOriginChannel
from ._message_origin_chat import MessageOriginChat
from ._message_origin_hidden_user import MessageOriginHiddenUser
from ._message_origin_user import MessageOriginUser
from ._message_reaction_count_updated import MessageReactionCountUpdated
from ._message_reaction_updated import MessageReactionUpdated
from ._order_info import OrderInfo
from ._owned_gifts import OwnedGiftRegular, OwnedGifts, OwnedGiftUnique
from ._paid_media_info import PaidMediaInfo
from ._paid_media_live_photo import PaidMediaLivePhoto
from ._paid_media_photo import PaidMediaPhoto
from ._paid_media_preview import PaidMediaPreview
from ._paid_media_purchased import PaidMediaPurchased
from ._paid_media_video import PaidMediaVideo
from ._paid_message_price_changed import PaidMessagePriceChanged
from ._paid_messages_waived import PaidMessagesWaived
from ._passport_data import PassportData
from ._passport_element_error import PassportElementError
from ._passport_element_error_data_field import PassportElementErrorDataField
from ._passport_element_error_file import PassportElementErrorFile
from ._passport_element_error_files import PassportElementErrorFiles
from ._passport_element_error_front_side import PassportElementErrorFrontSide
from ._passport_element_error_reverse_side import PassportElementErrorReverseSide
from ._passport_element_error_selfie import PassportElementErrorSelfie
from ._passport_element_error_translation_file import (
    PassportElementErrorTranslationFile,
)
from ._passport_element_error_translation_files import (
    PassportElementErrorTranslationFiles,
)
from ._passport_element_error_unspecified import PassportElementErrorUnspecified
from ._passport_file import PassportFile
from ._photo_size import PhotoSize
from ._poll import Poll
from ._poll_answer import PollAnswer
from ._poll_media import PollMedia
from ._poll_option import PollOption
from ._poll_option_added import PollOptionAdded
from ._poll_option_deleted import PollOptionDeleted
from ._pre_checkout_query import PreCheckoutQuery
from ._prepared_inline_message import PreparedInlineMessage
from ._prepared_keyboard_button import PreparedKeyboardButton
from ._proximity_alert_triggered import ProximityAlertTriggered
from ._reaction_count import ReactionCount
from ._reaction_type_custom_emoji import ReactionTypeCustomEmoji
from ._reaction_type_emoji import ReactionTypeEmoji
from ._reaction_type_paid import ReactionTypePaid
from ._refunded_payment import RefundedPayment
from ._reply_keyboard_markup import ReplyKeyboardMarkup
from ._reply_keyboard_remove import ReplyKeyboardRemove
from ._reply_parameters import ReplyParameters
from ._response_parameters import ResponseParameters
from ._revenue_withdrawal_state_failed import RevenueWithdrawalStateFailed
from ._revenue_withdrawal_state_pending import RevenueWithdrawalStatePending
from ._revenue_withdrawal_state_succeeded import RevenueWithdrawalStateSucceeded
from ._rich_block_anchor import RichBlockAnchor
from ._rich_block_animation import RichBlockAnimation
from ._rich_block_audio import RichBlockAudio
from ._rich_block_block_quotation import RichBlockBlockQuotation
from ._rich_block_buttons import RichBlockButtons
from ._rich_block_caption import RichBlockCaption
from ._rich_block_collage import RichBlockCollage
from ._rich_block_details import RichBlockDetails
from ._rich_block_divider import RichBlockDivider
from ._rich_block_document import RichBlockDocument
from ._rich_block_expandable_block_quotation import RichBlockExpandableBlockQuotation
from ._rich_block_footer import RichBlockFooter
from ._rich_block_list import RichBlockList
from ._rich_block_list_item import RichBlockListItem
from ._rich_block_map import RichBlockMap
from ._rich_block_mathematical_expression import RichBlockMathematicalExpression
from ._rich_block_paragraph import RichBlockParagraph
from ._rich_block_photo import RichBlockPhoto
from ._rich_block_preformatted import RichBlockPreformatted
from ._rich_block_pull_quotation import RichBlockPullQuotation
from ._rich_block_section_heading import RichBlockSectionHeading
from ._rich_block_slideshow import RichBlockSlideshow
from ._rich_block_table import RichBlockTable
from ._rich_block_table_cell import RichBlockTableCell
from ._rich_block_thinking import RichBlockThinking
from ._rich_block_video import RichBlockVideo
from ._rich_block_voice_note import RichBlockVoiceNote
from ._rich_message import RichMessage
from ._rich_message_button import RichMessageButton
from ._rich_text_anchor import RichTextAnchor
from ._rich_text_anchor_link import RichTextAnchorLink
from ._rich_text_bank_card_number import RichTextBankCardNumber
from ._rich_text_bold import RichTextBold
from ._rich_text_bot_command import RichTextBotCommand
from ._rich_text_button import RichTextButton
from ._rich_text_cashtag import RichTextCashtag
from ._rich_text_code import RichTextCode
from ._rich_text_custom_emoji import RichTextCustomEmoji
from ._rich_text_date_time import RichTextDateTime
from ._rich_text_email_address import RichTextEmailAddress
from ._rich_text_hashtag import RichTextHashtag
from ._rich_text_italic import RichTextItalic
from ._rich_text_marked import RichTextMarked
from ._rich_text_mathematical_expression import RichTextMathematicalExpression
from ._rich_text_mention import RichTextMention
from ._rich_text_phone_number import RichTextPhoneNumber
from ._rich_text_reference import RichTextReference
from ._rich_text_reference_link import RichTextReferenceLink
from ._rich_text_spoiler import RichTextSpoiler
from ._rich_text_strikethrough import RichTextStrikethrough
from ._rich_text_subscript import RichTextSubscript
from ._rich_text_superscript import RichTextSuperscript
from ._rich_text_text_mention import RichTextTextMention
from ._rich_text_ton_address import RichTextTonAddress
from ._rich_text_underline import RichTextUnderline
from ._rich_text_url import RichTextUrl
from ._sent_guest_message import SentGuestMessage
from ._sent_web_app_message import SentWebAppMessage
from ._shared_user import SharedUser
from ._shared_widget_query import SharedWidgetQuery
from ._shipping_address import ShippingAddress
from ._shipping_option import ShippingOption
from ._shipping_query import ShippingQuery
from ._star_amount import StarAmount
from ._star_transaction import StarTransaction
from ._star_transactions import StarTransactions
from ._sticker import Sticker
from ._sticker_set import StickerSet
from ._story import Story
from ._story_area import (
    AreaPosition,
    StoryArea,
    StoryAreaPosition,
    StoryAreaTypeLink,
    StoryAreaTypeLocation,
    StoryAreaTypeSuggestedReaction,
    StoryAreaTypeUniqueGift,
    StoryAreaTypeWeather,
)
from ._successful_payment import SuccessfulPayment
from ._suggested_post import (
    SuggestedPostApprovalFailed,
    SuggestedPostApproved,
    SuggestedPostDeclined,
    SuggestedPostInfo,
    SuggestedPostPaid,
    SuggestedPostParameters,
    SuggestedPostPrice,
    SuggestedPostRefunded,
)
from ._switch_inline_query_chosen_chat import SwitchInlineQueryChosenChat
from ._text_quote import TextQuote
from ._ton_nft import TonNft
from ._ton_nft_attribute import TonNftAttribute
from ._ton_wallet_card import TonWalletCard
from ._ton_wallet_card_sticker import TonWalletCardSticker
from ._ton_wallet_transfer import TonWalletTransfer
from ._transaction_partner_affiliate_program import TransactionPartnerAffiliateProgram
from ._transaction_partner_chat import TransactionPartnerChat
from ._transaction_partner_fragment import TransactionPartnerFragment
from ._transaction_partner_other import TransactionPartnerOther
from ._transaction_partner_telegram_ads import TransactionPartnerTelegramAds
from ._transaction_partner_telegram_api import TransactionPartnerTelegramApi
from ._transaction_partner_user import TransactionPartnerUser
from ._unique_gift_colors import UniqueGiftColors
from ._unique_gifts import (
    UniqueGift,
    UniqueGiftBackdrop,
    UniqueGiftBackdropColors,
    UniqueGiftInfo,
    UniqueGiftModel,
    UniqueGiftSymbol,
)
from ._update import Update
from ._user import User
from ._user_chat_boosts import UserChatBoosts
from ._user_profile_audios import UserProfileAudios
from ._user_profile_photos import UserProfilePhotos
from ._user_rating import UserRating
from ._users_shared import UsersShared
from ._venue import Venue
from ._video import Video
from ._video_chat_ended import VideoChatEnded
from ._video_chat_participants_invited import VideoChatParticipantsInvited
from ._video_chat_scheduled import VideoChatScheduled
from ._video_chat_started import VideoChatStarted
from ._video_note import VideoNote
from ._video_quality import VideoQuality
from ._voice import Voice
from ._web_app_data import WebAppData
from ._web_app_info import WebAppInfo
from ._webhook_info import WebhookInfo
from ._widget import Widget
from ._widget_query import WidgetQuery
from ._widget_query_type_data import WidgetQueryTypeData
from ._widget_query_type_sent_transaction import WidgetQueryTypeSentTransaction
from ._widget_query_type_sign_data import WidgetQueryTypeSignData
from ._widget_query_wallet import WidgetQueryWallet
from ._write_access_allowed import WriteAccessAllowed

ChatShareTheme = _Union["ChatShareThemeEmoji", "ChatShareThemeUniqueGift"]

EmojiType = _Union["EmojiTypeEmoji", "EmojiTypeCustomEmoji"]

InlineQueryResult = _Union[
    "InlineQueryResultCachedAudio",
    "InlineQueryResultCachedDocument",
    "InlineQueryResultCachedGif",
    "InlineQueryResultCachedMpeg4Gif",
    "InlineQueryResultCachedPhoto",
    "InlineQueryResultCachedSticker",
    "InlineQueryResultCachedVideo",
    "InlineQueryResultCachedVoice",
    "InlineQueryResultArticle",
    "InlineQueryResultAudio",
    "InlineQueryResultContact",
    "InlineQueryResultGame",
    "InlineQueryResultDocument",
    "InlineQueryResultGif",
    "InlineQueryResultLocation",
    "InlineQueryResultMpeg4Gif",
    "InlineQueryResultPhoto",
    "InlineQueryResultVenue",
    "InlineQueryResultVideo",
    "InlineQueryResultVoice",
]

InputFile = _Union["bytes", "_Path", "str", "_BytesIo"]

InputMedia = _Union[
    "InputMediaAnimation",
    "InputMediaAudio",
    "InputMediaDocument",
    "InputMediaLivePhoto",
    "InputMediaPhoto",
    "InputMediaVideo",
    "InputMediaVoiceNote",
]

InputPaidMedia = _Union[
    "InputPaidMediaLivePhoto", "InputPaidMediaPhoto", "InputPaidMediaVideo"
]

MaybeInaccessibleMessage = _Union["InaccessibleMessage", "Message"]

MessageOrigin = _Union[
    "MessageOriginUser",
    "MessageOriginHiddenUser",
    "MessageOriginChat",
    "MessageOriginChannel",
]

PaidMedia = _Union[
    "PaidMediaLivePhoto", "PaidMediaPreview", "PaidMediaPhoto", "PaidMediaVideo"
]

ReactionType = _Union[
    "ReactionTypeCustomEmoji", "ReactionTypeEmoji", "ReactionTypePaid"
]

RevenueWithdrawalState = _Union[
    "RevenueWithdrawalStatePending",
    "RevenueWithdrawalStateSucceeded",
    "RevenueWithdrawalStateFailed",
]

TransactionPartner = _Union[
    "TransactionPartnerFragment",
    "TransactionPartnerUser",
    "TransactionPartnerOther",
    "TransactionPartnerTelegramAds",
    "TransactionPartnerAffiliateProgram",
    "TransactionPartnerChat",
]

WidgetQueryType = _Union[
    "WidgetQueryTypeData",
    "WidgetQueryTypeSignData",
    "WidgetQueryTypeSentTransaction",
]

ParseMode = _Literal["Markdown", "MarkdownV2", "HTML", "Disable"]
CallbackQueryMode = _Literal["default", "auto", "inline"]
ChatType = _Literal["private", "group", "supergroup", "channel"]
ChatMemberStatus = _Literal[
    "creator", "administrator", "member", "restricted", "left", "kicked"
]
MessageEntityType = _Literal[
    "mention",
    "hashtag",
    "cashtag",
    "bot_command",
    "url",
    "email",
    "phone_number",
    "bank_card_number",
    "ton_address",
    "bold",
    "italic",
    "underline",
    "strikethrough",
    "spoiler",
    "blockquote",
    "expandable_blockquote",
    "code",
    "pre",
    "text_link",
    "text_mention",
    "custom_emoji",
]

InputStoryContent = _Union["InputStoryContentPhoto", "InputStoryContentVideo"]

RichBlock = _Union[
    "RichBlockParagraph",
    "RichBlockSectionHeading",
    "RichBlockPreformatted",
    "RichBlockFooter",
    "RichBlockDivider",
    "RichBlockMathematicalExpression",
    "RichBlockAnchor",
    "RichBlockList",
    "RichBlockBlockQuotation",
    "RichBlockButtons",
    "RichBlockExpandableBlockQuotation",
    "RichBlockPullQuotation",
    "RichBlockCollage",
    "RichBlockSlideshow",
    "RichBlockTable",
    "RichBlockDetails",
    "RichBlockMap",
    "RichBlockAnimation",
    "RichBlockAudio",
    "RichBlockDocument",
    "RichBlockPhoto",
    "RichBlockVideo",
    "RichBlockVoiceNote",
    "RichBlockThinking",
]

RichText = _Union[
    "RichTextBold",
    "RichTextItalic",
    "RichTextUnderline",
    "RichTextStrikethrough",
    "RichTextSpoiler",
    "RichTextDateTime",
    "RichTextTextMention",
    "RichTextSubscript",
    "RichTextSuperscript",
    "RichTextMarked",
    "RichTextCode",
    "RichTextCustomEmoji",
    "RichTextMathematicalExpression",
    "RichTextUrl",
    "RichTextEmailAddress",
    "RichTextPhoneNumber",
    "RichTextBankCardNumber",
    "RichTextMention",
    "RichTextHashtag",
    "RichTextCashtag",
    "RichTextBotCommand",
    "RichTextButton",
    "RichTextAnchor",
    "RichTextAnchorLink",
    "RichTextReference",
    "RichTextReferenceLink",
    "RichTextTonAddress",
]

StoryAreaType = _Union[
    "StoryAreaTypeLink",
    "StoryAreaTypeLocation",
    "StoryAreaTypeSuggestedReaction",
    "StoryAreaTypeUniqueGift",
    "StoryAreaTypeWeather",
]

__all__ = [
    "AcceptedGiftTypes",
    "AffiliateInfo",
    "Animation",
    "AreaPosition",
    "Audio",
    "BackgroundFill",
    "BackgroundFillFreeformGradient",
    "BackgroundFillGradient",
    "BackgroundFillSolid",
    "BackgroundType",
    "BackgroundTypeChatTheme",
    "BackgroundTypeFill",
    "BackgroundTypePattern",
    "BackgroundTypeWallpaper",
    "Birthdate",
    "BotAccessSettings",
    "BotCommand",
    "BotCommandScope",
    "BotCommandScopeAllChatAdministrators",
    "BotCommandScopeAllGroupChats",
    "BotCommandScopeAllPrivateChats",
    "BotCommandScopeChat",
    "BotCommandScopeChatAdministrators",
    "BotCommandScopeChatMember",
    "BotCommandScopeDefault",
    "BotDescription",
    "BotFullInfo",
    "BotName",
    "BotShortDescription",
    "BotSubscriptionUpdated",
    "BusinessConnection",
    "BusinessIntro",
    "BusinessLocation",
    "BusinessMessagesDeleted",
    "BusinessOpeningHours",
    "BusinessOpeningHoursInterval",
    "CallbackGame",
    "CallbackQuery",
    "CallbackQueryMode",
    "Chat",
    "ChatAdministratorRights",
    "ChatBackground",
    "ChatBoost",
    "ChatBoostAdded",
    "ChatBoostRemoved",
    "ChatBoostSource",
    "ChatBoostSourceGiftCode",
    "ChatBoostSourceGiveaway",
    "ChatBoostSourcePremium",
    "ChatBoostUpdated",
    "ChatFullInfo",
    "ChatInviteLink",
    "ChatJoinRequest",
    "ChatLocation",
    "ChatMember",
    "ChatMemberAdministrator",
    "ChatMemberBanned",
    "ChatMemberLeft",
    "ChatMemberMember",
    "ChatMemberOwner",
    "ChatMemberRestricted",
    "ChatMemberUpdated",
    "ChatOwnerChanged",
    "ChatOwnerLeft",
    "ChatPermissions",
    "ChatPhoto",
    "ChatShareTheme",
    "ChatShareThemeBackdrop",
    "ChatShareThemeBackdrops",
    "ChatShareThemeEmoji",
    "ChatShareThemeUniqueGift",
    "ChatShared",
    "ChatType",
    "Checklist",
    "ChecklistTask",
    "ChecklistTasksAdded",
    "ChecklistTasksDone",
    "ChosenInlineResult",
    "Community",
    "CommunityChatAdded",
    "CommunityChatJoined",
    "CommunityChatRemoved",
    "Contact",
    "CopyTextButton",
    "Dice",
    "DirectMessagePriceChanged",
    "DirectMessagesTopic",
    "DisabledButton",
    "Document",
    "EmojiType",
    "EmojiTypeCustomEmoji",
    "EmojiTypeEmoji",
    "EncryptedCredentials",
    "EncryptedPassportElement",
    "EphemeralMessageParameters",
    "ExternalReplyInfo",
    "File",
    "ForceReply",
    "ForumTopic",
    "ForumTopicClosed",
    "ForumTopicCreated",
    "ForumTopicEdited",
    "ForumTopicReopened",
    "Game",
    "GameHighScore",
    "GeneralForumTopicHidden",
    "GeneralForumTopicUnhidden",
    "Gift",
    "GiftBackground",
    "GiftInfo",
    "Gifts",
    "Giveaway",
    "GiveawayCompleted",
    "GiveawayCreated",
    "GiveawayWinners",
    "InaccessibleMessage",
    "InlineKeyboardButton",
    "InlineKeyboardMarkup",
    "InlineQuery",
    "InlineQueryResult",
    "InlineQueryResultArticle",
    "InlineQueryResultAudio",
    "InlineQueryResultCachedAudio",
    "InlineQueryResultCachedDocument",
    "InlineQueryResultCachedGif",
    "InlineQueryResultCachedMpeg4Gif",
    "InlineQueryResultCachedPhoto",
    "InlineQueryResultCachedSticker",
    "InlineQueryResultCachedVideo",
    "InlineQueryResultCachedVoice",
    "InlineQueryResultContact",
    "InlineQueryResultDocument",
    "InlineQueryResultGame",
    "InlineQueryResultGif",
    "InlineQueryResultLocation",
    "InlineQueryResultMpeg4Gif",
    "InlineQueryResultPhoto",
    "InlineQueryResultVenue",
    "InlineQueryResultVideo",
    "InlineQueryResultVoice",
    "InlineQueryResultsButton",
    "InputChecklist",
    "InputChecklistTask",
    "InputContactMessageContent",
    "InputFile",
    "InputInvoiceMessageContent",
    "InputLocationMessageContent",
    "InputMedia",
    "InputMediaAnimation",
    "InputMediaAudio",
    "InputMediaDocument",
    "InputMediaLink",
    "InputMediaLivePhoto",
    "InputMediaLocation",
    "InputMediaPhoto",
    "InputMediaSticker",
    "InputMediaVenue",
    "InputMediaVideo",
    "InputMediaVoiceNote",
    "InputMessageContent",
    "InputPaidMedia",
    "InputPaidMediaLivePhoto",
    "InputPaidMediaPhoto",
    "InputPaidMediaVideo",
    "InputPollMedia",
    "InputPollOption",
    "InputPollOptionMedia",
    "InputProfilePhotoAnimated",
    "InputProfilePhotoStatic",
    "InputRichBlock",
    "InputRichBlockAnchor",
    "InputRichBlockAnimation",
    "InputRichBlockAudio",
    "InputRichBlockBlockQuotation",
    "InputRichBlockButtons",
    "InputRichBlockCollage",
    "InputRichBlockDetails",
    "InputRichBlockDivider",
    "InputRichBlockDocument",
    "InputRichBlockExpandableBlockQuotation",
    "InputRichBlockFooter",
    "InputRichBlockList",
    "InputRichBlockListItem",
    "InputRichBlockMap",
    "InputRichBlockMathematicalExpression",
    "InputRichBlockParagraph",
    "InputRichBlockPhoto",
    "InputRichBlockPreformatted",
    "InputRichBlockPullQuotation",
    "InputRichBlockSectionHeading",
    "InputRichBlockSlideshow",
    "InputRichBlockTable",
    "InputRichBlockTableCell",
    "InputRichBlockThinking",
    "InputRichBlockVideo",
    "InputRichBlockVoiceNote",
    "InputRichMessage",
    "InputRichMessageContent",
    "InputRichMessageMedia",
    "InputSharedWidgetMessageContent",
    "InputSticker",
    "InputStoryContent",
    "InputStoryContentPhoto",
    "InputStoryContentVideo",
    "InputTextMessageContent",
    "InputVenueMessageContent",
    "InputWidgetMessageContent",
    "Invoice",
    "KeyboardButton",
    "KeyboardButtonPollType",
    "KeyboardButtonRequestChat",
    "KeyboardButtonRequestManagedBot",
    "KeyboardButtonRequestUsers",
    "LabeledPrice",
    "Link",
    "LinkPreviewOptions",
    "Listener",
    "LivePhoto",
    "Location",
    "LocationAddress",
    "LoginUrl",
    "ManagedBotCreated",
    "ManagedBotUpdated",
    "MaskPosition",
    "MaybeInaccessibleMessage",
    "MenuButton",
    "MenuButtonCommands",
    "MenuButtonDefault",
    "MenuButtonWebApp",
    "Message",
    "MessageAutoDeleteTimerChanged",
    "MessageEntity",
    "MessageEntityType",
    "MessageGenerationStopped",
    "MessageId",
    "MessageOrigin",
    "MessageOriginChannel",
    "MessageOriginChat",
    "MessageOriginHiddenUser",
    "MessageOriginUser",
    "MessageReactionCountUpdated",
    "MessageReactionUpdated",
    "OrderInfo",
    "OwnedGiftRegular",
    "OwnedGiftUnique",
    "OwnedGifts",
    "PaidMedia",
    "PaidMediaInfo",
    "PaidMediaLivePhoto",
    "PaidMediaPhoto",
    "PaidMediaPreview",
    "PaidMediaPurchased",
    "PaidMediaVideo",
    "PaidMessagePriceChanged",
    "PaidMessagesWaived",
    "ParseMode",
    "PassportData",
    "PassportElementError",
    "PassportElementErrorDataField",
    "PassportElementErrorFile",
    "PassportElementErrorFiles",
    "PassportElementErrorFrontSide",
    "PassportElementErrorReverseSide",
    "PassportElementErrorSelfie",
    "PassportElementErrorTranslationFile",
    "PassportElementErrorTranslationFiles",
    "PassportElementErrorUnspecified",
    "PassportFile",
    "PhotoSize",
    "Poll",
    "PollAnswer",
    "PollMedia",
    "PollOption",
    "PollOptionAdded",
    "PollOptionDeleted",
    "PreCheckoutQuery",
    "PreparedInlineMessage",
    "PreparedKeyboardButton",
    "ProximityAlertTriggered",
    "ReactionCount",
    "ReactionType",
    "ReactionTypeCustomEmoji",
    "ReactionTypeEmoji",
    "RefundedPayment",
    "ReplyKeyboardMarkup",
    "ReplyKeyboardRemove",
    "ReplyParameters",
    "ResponseParameters",
    "RevenueWithdrawalState",
    "RevenueWithdrawalStateFailed",
    "RevenueWithdrawalStatePending",
    "RevenueWithdrawalStateSucceeded",
    "RichBlock",
    "RichBlockAnchor",
    "RichBlockAnimation",
    "RichBlockAudio",
    "RichBlockBlockQuotation",
    "RichBlockButtons",
    "RichBlockCaption",
    "RichBlockCollage",
    "RichBlockDetails",
    "RichBlockDivider",
    "RichBlockDocument",
    "RichBlockExpandableBlockQuotation",
    "RichBlockFooter",
    "RichBlockList",
    "RichBlockListItem",
    "RichBlockMap",
    "RichBlockMathematicalExpression",
    "RichBlockParagraph",
    "RichBlockPhoto",
    "RichBlockPreformatted",
    "RichBlockPullQuotation",
    "RichBlockSectionHeading",
    "RichBlockSlideshow",
    "RichBlockTable",
    "RichBlockTableCell",
    "RichBlockThinking",
    "RichBlockVideo",
    "RichBlockVoiceNote",
    "RichMessage",
    "RichMessageButton",
    "RichText",
    "RichTextAnchor",
    "RichTextAnchorLink",
    "RichTextBankCardNumber",
    "RichTextBold",
    "RichTextBotCommand",
    "RichTextButton",
    "RichTextCashtag",
    "RichTextCode",
    "RichTextCustomEmoji",
    "RichTextDateTime",
    "RichTextEmailAddress",
    "RichTextHashtag",
    "RichTextItalic",
    "RichTextMarked",
    "RichTextMathematicalExpression",
    "RichTextMention",
    "RichTextPhoneNumber",
    "RichTextReference",
    "RichTextReferenceLink",
    "RichTextSpoiler",
    "RichTextStrikethrough",
    "RichTextSubscript",
    "RichTextSuperscript",
    "RichTextTextMention",
    "RichTextTonAddress",
    "RichTextUnderline",
    "RichTextUrl",
    "SentGuestMessage",
    "SentWebAppMessage",
    "SharedUser",
    "SharedWidgetQuery",
    "ShippingAddress",
    "ShippingOption",
    "ShippingQuery",
    "StarAmount",
    "StarTransaction",
    "StarTransactions",
    "Sticker",
    "StickerSet",
    "Story",
    "StoryArea",
    "StoryAreaPosition",
    "StoryAreaType",
    "StoryAreaTypeLink",
    "StoryAreaTypeLocation",
    "StoryAreaTypeSuggestedReaction",
    "StoryAreaTypeUniqueGift",
    "StoryAreaTypeWeather",
    "SuccessfulPayment",
    "SuggestedPostApprovalFailed",
    "SuggestedPostApproved",
    "SuggestedPostDeclined",
    "SuggestedPostInfo",
    "SuggestedPostPaid",
    "SuggestedPostParameters",
    "SuggestedPostPrice",
    "SuggestedPostRefunded",
    "SwitchInlineQueryChosenChat",
    "TextQuote",
    "TonNft",
    "TonNftAttribute",
    "TonWalletCard",
    "TonWalletCardSticker",
    "TonWalletTransfer",
    "TransactionPartnerAffiliateProgram",
    "TransactionPartnerChat",
    "TransactionPartnerFragment",
    "TransactionPartnerOther",
    "TransactionPartnerTelegramAds",
    "TransactionPartnerTelegramApi",
    "TransactionPartnerUser",
    "UniqueGift",
    "UniqueGiftBackdrop",
    "UniqueGiftBackdropColors",
    "UniqueGiftColors",
    "UniqueGiftInfo",
    "UniqueGiftModel",
    "UniqueGiftSymbol",
    "Update",
    "User",
    "UserChatBoosts",
    "UserProfileAudios",
    "UserProfilePhotos",
    "UserRating",
    "UsersShared",
    "Venue",
    "Video",
    "VideoChatEnded",
    "VideoChatParticipantsInvited",
    "VideoChatScheduled",
    "VideoChatStarted",
    "VideoNote",
    "VideoQuality",
    "Voice",
    "WebAppData",
    "WebAppInfo",
    "WebhookInfo",
    "Widget",
    "WidgetQuery",
    "WidgetQueryType",
    "WidgetQueryTypeData",
    "WidgetQueryTypeSentTransaction",
    "WidgetQueryTypeSignData",
    "WidgetQueryWallet",
    "WriteAccessAllowed",
]
