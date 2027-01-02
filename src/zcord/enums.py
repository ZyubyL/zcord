"""Collection of Discord enum types."""

from enum import IntEnum, StrEnum, auto


class Locale(StrEnum):
    """Discord available locales.

    [Official docs](https://docs.discord.com/developers/reference#locales)
    """

    INDONESIAN = "id"
    """Bahasa Indonesia"""

    DANISH = "da"
    """Dansk"""

    GERMAN = "de"
    """Deutsch"""

    ENGLISH_UK = "en-GB"
    """English (UK)"""

    ENGLISH_US = "en-US"
    """English (US)"""

    SPANISH = "es-ES"
    """Español (Spanish)"""

    SPANISH_LATAM = "es-419"
    """Español, LATAM (Spanish in Latin America)"""

    FRENCH = "fr"
    """Français"""

    CROATIAN = "hr"
    """Hrvatski"""

    ITALIAN = "it"
    """Italiano"""

    LITHUANIAN = "lt"
    """Lietuviškai"""

    HUNGARIAN = "hu"
    """Magyar"""

    DUTCH = "nl"
    """Nederlands"""

    NORWEGIAN = "no"
    """Norsk"""

    POLISH = "pl"
    """Polski"""

    PORTUGESE_BRAZILIAN = "pt-BR"
    """Português do Brasil"""

    ROMANIAN = "ro"
    """Română"""

    FINNISH = "fi"
    """Suomi"""

    SWEDISH = "sv-SE"
    """Svenska"""

    VIETNAMESE = "vi"
    """Tiếng Việt"""

    TURKISH = "tr"
    """Türkçe"""

    CZECH = "cs"
    """Čeština"""

    GREEK = "el"
    """Ελληνικά"""

    BULGARIAN = "bg"
    """български"""

    RUSSIAN = "ru"
    """Pусский"""  # noqa: RUF001

    Ukrainian = "uk"
    """Українська"""

    HINDI = "hi"
    """हिन्दी"""

    THAI = "th"
    """ไทย"""

    SIMPLIFIED_CHINESE = "zh-CH"
    """中文"""

    JAPANESE = "ja"
    """日本語"""

    TRADITIONAL_CHINESE = "zh-TW"
    """繁體中文"""

    KOREAN = "ko"
    """한국어"""


class GatewayOpcode(IntEnum):
    """Gateway opcode sent/receive by Discord to denote the payload type.

    [Official docs](https://docs.discord.com/developers/topics/opcodes-and-status-codes#gateway-gateway-opcodes)
    """

    DISPATCH = 0
    """An event was dispatched."""

    HEARTBEAT = 1
    """Fired periodically by the client to keep the connection alive."""

    IDENTIFY = 2
    """Starts a new session during the initial handshake."""

    PRESENCE_UPDATE = 3
    """Update the client's presence."""

    VOICE_STATE_UPDATE = 4
    """Used to join/leave or move between voice channels."""

    RESUME = 6
    """Resume a previous session that was disconnected."""

    RECONNECT = 7
    """You should attempt to reconnect and resume immediately."""

    REQUEST_GUILD_MEMBERS = 8
    """Request information about offline guild members in a large guild."""

    INVALID_SESSION = 9
    """The session has been invalidated. \
    You should reconnect and `IDENTIFY`/`RESUME` accordingly."""

    HELLO = 10
    """Sent immediately after connecting, \
    contains the `heartbeat_interval` to use."""

    HEARTBEAT_ACK = 11
    """Sent in response to receiving a heartbeat to acknowledge \
    that it has been received."""

    REQUEST_SOUNDBOARD_SOUNDS = 31
    """Request information about soundboard sounds in a set of guilds."""

    REQUEST_CHANNEL_INFO = 43
    """Request ephemeral channel data for channels in a guild."""


class GatewayCloseEventCode(IntEnum):
    """Close code sent by the gateway on disconnecting.

    [Official docs](https://docs.discord.com/developers/topics/opcodes-and-status-codes#gateway-gateway-close-event-codes)
    """

    UNKNOWN_ERROR = 4000
    """Something went wrong.

    Can reconnect.
    """

    UNKNOWN_OPCODE = 4001
    """An invalid [`GatewayOpcode`][] or payload for an opcode is sent.

    Can reconnect.
    """

    DECODE_ERROR = 4002
    """An invalid payload was sent to Discord.

    Can reconnect.
    """

    NOT_AUTHENTICATED = 4003
    """A payload prior to `IDENTIFY`-ing was sent, \
    or this session has been invalidated.

    Can reconnect.
    """

    AUTHENTICATION_FAILED = 4004
    """The account token sent with your `IDENTIFY` payload is incorrect."""

    ALREADY_AUTHENTICATED = 4005
    """More than one `IDENTIFY` payload was sent.

    Can reconnect.
    """

    INVALID_SEQ = 4007
    """The `sequence` sent when `RESUME`-ing the session was invalid.

    Can reconnect.
    """

    RATE_LIMITED = 4008
    """The session has been invalidated due to rate limit.

    Can reconnect.
    """

    SESSION_TIMED_OUT = 4009
    """The session timed out.

    Can reconnect.
    """

    INVALID_SHARD = 4010
    """An invalid `shard` information was sent when `IDENTIFY`-ing."""

    SHARDING_REQUIRED = 4011
    """The session would have handled too many guilds.
    Sharding is now required in order to connect."""

    INVALID_API_VERISON = 4012
    """An invalid `version` for the gateway was sent."""

    INVALID_INTENTS = 4013
    """An invalid gateway [`Intent`][zcord.bitfields.Intent] was sent."""

    DISALLOWED_INTENTS = 4014
    """A disallowed gateway [`Intent`][zcord.bitfields.Intent] was sent.
    Check your developer portal."""


class VoiceOpcode(IntEnum):
    """Voice gateway has its own opcodes.

    [Official docs](https://docs.discord.com/developers/topics/opcodes-and-status-codes#voice-voice-opcodes)
    """

    IDENTIFY = 0
    """Begin a voice websocket connection."""

    SELECT_PROTOCOL = 1
    """Select the voice protocol."""

    READY = 2
    """[Sent by Server] Complete the websocket handshake."""

    HEARTBEAT = 3
    """Keep the websocket connection alive."""

    SESSION_DESCRIPTION = 4
    """[Sent by Server] Describe the session."""

    SPEAKING = 5
    """[Sent by both Client and Server] Indicate which users are speaking."""

    HEARTBEAT_ACK = 6
    """[Sent by Server] Sent to acknowledge a received client heartbeat."""

    RESUME = 7
    """Resume a connection."""

    HELLO = 8
    """[Sent by Server] Time to wait between sending heartbeats in milliseconds.
    """

    RESUMED = 9
    """[Sent by Server] Acknowledge a successful session resume."""

    CLIENTS_CONNECT = 11
    """[Sent by Server] One or more clients have connected to the voice channel.
    """

    CLIENT_DISCONNECT = 13
    """[Sent by Server] A client has disconnected from the voice channel."""

    MEDIA_SINK_WANTS = 15
    """[Sent by both Client and Server] Indicate which voice data the client \
    wants to receive."""

    DAVE_PREPARE_TRANSITION = 21
    """[Sent by Server] A downgrade from the DAVE protocol is upcoming."""

    DAVE_EXECUTE_TRANSITION = 22
    """[Sent by Server] Execute a previously announced protocol transition."""

    DAVE_TRANSITION_READY = 23
    """Acknowledge readiness previously announced transition."""

    DAVE_PREPARE_EPOCH = 24
    """[Sent by Server] A DAVE protocol version or group change is upcoming."""

    DAVE_MLS_EXTERNAL_SENDER = 25
    """[Sent by Server] Credential and public key for MLS external sender."""

    DAVE_MLS_KEY_PACKAGE = 26
    """MLS Key Package for pending group member."""

    DAVE_MLS_PROPOSALS = 27
    """[Sent by Server] MLS Proposals to be appended or revoked."""

    DAVE_MLS_COMMIT_WELCOME = 28
    """MLS Commit with optional MLS Welcome messages."""

    DAVE_MLS_ANNOUCE_COMMIT_TRANSITION = 29
    """[Sent by Server] MLS Commit to be processed for upcoming transition."""

    DAVE_MLS_WELCOME = 30
    """[Sent by Server] MLS Welcome to group for upcoming transition."""

    DAVE_MLS_INVALID_COMMIT_WELCOME = 31
    """Flag invalid commit or welcome, request re-add."""


class VoiceCloseEventCode(IntEnum):
    """Close code sent by the voice gateway on disconnecting.

    [Official docs](https://docs.discord.com/developers/topics/opcodes-and-status-codes#voice-voice-close-event-codes)
    """

    UNKNOWN_OPCODE = 4001
    """An invalid opcode was sent."""

    FAILED_TO_DECODE_PAYLOAD = 4002
    """An invalid payload when `IDENTIFY`-ing was sent."""

    NOT_AUTHENTICATED = 4003
    """A payload before `IDENTIFY`ing with the Gateway."""

    AUTHENTICATION_FAILED = 4004
    """The token sent in `IDENTIFY` payload is incorrect."""

    ALREADY_AUTHENTICATED = 4005
    """More than one `IDENTIFY` payload was sent."""

    SESSION_NO_LONGER_VALID = 4006
    """The session is no longer valid.
    This can occur if another [`SELECT_PROTOCOL`][] opcode was sent again \
    after selecting a protocol for this session.
    Start a new session using the Connecting to Voice flow."""

    SESSION_TIMEOUT = 4009
    """The session has timed out."""

    SERVER_NOT_FOUND = 4011
    """Can't find the server you're trying to connect to."""

    UNKNOWN_PROTOCOL = 4012
    """Discord didn't recognize the protocol sent."""

    DISCONNECTED = 4014
    """Disconnect individual client (kicked, \
    the main gateway session was dropped, etc.)."""

    VOICE_SERVER_CRASHED = 4015
    """The server crashed."""

    UNKNOWN_ENCRYPTION_MODE = 4016
    """Discord didn't recognize your encryption."""

    E2EE_DAVE_PROTOCOL_REQUIRED = 4017
    """This channel requires a client supporting E2EE via the DAVE Protocol."""

    BAD_REQUEST = 4020
    """A malformed request was sent."""

    RATE_LIMITED = 4021
    """Disconnect due to rate limit exceeded."""

    CALL_TERMINATED = 4022
    """Disconnect all clients due to call terminated \
    (channel deleted, voice server changed, etc.)."""


class RPCErrorCode(IntEnum):
    """
    [Official docs](https://docs.discord.com/developers/topics/opcodes-and-status-codes#rpc-rpc-error-codes)
    """

    UNKNOWN_ERROR = 1000
    """An unknown error occurred."""

    INVALID_PAYLOAD = 4000
    """An invalid payload was sent."""

    INVALID_COMMAND = 4002
    """Invalid command name specified."""

    INVALID_GUILD = 4003
    """Invalid guild ID specified."""

    INVALID_EVENT = 4004
    """Invalid event name specified."""

    INVALID_CHANNEL = 4005
    """Invalid channel ID specified."""

    INVALID_PERMISSIONS = 4006
    """Lack of permissions to access the given resource."""

    INVALID_CLIENT_ID = 4007
    """An invalid OAuth2 application ID was used \
    to authorize or authenticate with."""

    INVALID_ORIGIN = 4008
    """An invalid OAuth2 application origin was used \
    to authorize or authenticate with."""

    INVALID_TOKEN = 4009
    """An invalid OAuth2 token was used to authorize or authenticate with."""

    INVALID_USER = 4010
    """The specified user ID was invalid."""

    OAUTH2_ERROR = 5000
    """A standard OAuth2 error occurred; \
    check the data object for the OAuth2 error details."""

    SELECT_CHANNEL_TIMED_OUT = 5001
    """An asynchronous `SELECT_TEXT_CHANNEL`/`SELECT_VOICE_CHANNEL` command \
    timed out."""

    GET_GUILD_TIMED_OUT = 5002
    """An asynchronous `GET_GUILD` command timed out."""

    SELECT_VOICE_FORCE_REQUIRED = 5003
    """Tried to join a user to a voice channel \
    but the user was already in one."""

    CAPTURE_SHORTCUT_ALREADY_LISTENING = 5004
    """Tried to capture more than one shortcut key at once."""


class RPCCloseEventCode(IntEnum):
    """
    [Official docs](https://docs.discord.com/developers/topics/opcodes-and-status-codes#rpc-rpc-close-event-codes)
    """

    INVALID_CLIENT_ID = 4000
    """Connected to the RPC server with an invalid client ID."""

    INVALID_ORIGIN = 4001
    """Connected to the RPC server with an invalid origin."""

    RATE_LIMITED = 4002
    """Rate limited."""

    TOKEN_REVOKED = 4003
    """The OAuth2 token associated with a connection was revoked."""

    INVALID_VERSION = 4004
    """The RPC Server version specified in the connection string \
    was not valid."""

    INVALID_ENCODING = 4005
    """The encoding specified in the connection string was not valid."""


class DynamicFieldType(IntEnum):
    """[`DynamicField`][zcord.models.DynamicField] types.
    its value format.

    [Official docs](https://docs.discord.com/developers/resources/application-identity-profile#dynamic-field-object-dynamic-field-types)
    """

    STRING = 1
    """A text value."""

    NUMBER = 2
    """A numeric value."""

    MEDIA = 3
    """A media object (image URL)."""


class ApplicationRoleConnectionMetadataType(IntEnum):
    """[ApplicationRoleConnectionMetadata][zcord.models.ApplicationRoleConnectionMetadata] \
    metadata types.

    [Official docs](https://docs.discord.com/developers/resources/application-role-connection-metadata#application-role-connection-metadata-object-application-role-connection-metadata-type)
    """  # noqa: E501

    INTEGER_LESS_THAN_OR_EQUAL = 1
    """The metadata value (`int`) is less than or equal \
    to the guild's configured value (`int`)."""

    INTEGER_GREATER_THAN_OR_EQUAL = 2
    """The metadata value (`int`) is greater than or equal \
    to the guild's configured value (`int`)."""

    INTEGER_EQUAL = 3
    """The metadata value (`int`) is equal to \
    the guild's configured value (`int`)."""

    INTEGER_NOT_EQUAL = 4
    """The metadata value (`int`) is not equal to \
    the guild's configured value (`int`)."""

    DATETIME_LESS_THAN_OR_EQUAL = 5
    """The metadata value (`ISO8601 string`) is less than or equal \
    to the guild's configured value (`integer`; `days before current date`)."""

    DATETIME_GREATER_THAN_OR_EQUAL = 6
    """The metadata value (`ISO8601 string`) is greater than or equal \
    to the guild's configured value (`integer`; `days before current date`)."""

    BOOLEAN_EQUAL = 7
    """The metadata value (`int`) is equal to \
    the guild's configured value (`int`; `1`)."""

    BOOLEAN_NOT_EQUAL = 8
    """The metadata value (`int`) is not equal to \
    the guild's configured value (`int`; `1`)."""


class ApplicationIntegrationType(IntEnum):
    """
    [Official docs](https://docs.discord.com/developers/resources/application#application-object-application-integration-types)
    """

    GUILD_INSTALL = 0
    """App is installable to servers."""

    USER_INSTALL = 1
    """App is installable to users."""


class ApplicationEventWebhookStatus(IntEnum):
    """
    [Official docs](https://docs.discord.com/developers/resources/application#application-object-application-event-webhook-status)
    """

    DISABLED = 1
    """Webhook events are disabled by developer."""

    ENABLED = 2
    """Webhook events are enabled by developer."""

    DISABLED_BY_DISCORD = 3
    """Webhook events are disabled by Discord, usually due to inactivity."""


class ActivityLocationKind(StrEnum):
    """
    [Official docs](https://docs.discord.com/developers/resources/application#get-application-activity-instance-activity-location-kind-enum)
    """

    GUILD_CHANNEL = "gc"
    """Location is a Guild Channel."""

    PRIVATE_CHANNEL = "pc"
    """Location is a Private Channel, such as a DM or GDM."""


class AuditLogEvent(IntEnum):
    """[`AuditLogEntry`][zcord.models.AuditLogEntry] action types.

    [Official docs](https://docs.discord.com/developers/resources/audit-log#audit-log-entry-object-audit-log-events)
    """

    GUILD_UPDATE = 1
    """Server settings were updated."""

    CHANNEL_CREATE = 10
    """Channel was created."""

    CHANNEL_UPDATE = 11
    """Channel settings were updated."""

    CHANNEL_DELETE = 12
    """Channel was deleted."""

    CHANNEL_OVERWRITE_CREATE = 13
    """Permission overwrite was added to a channel."""

    CHANNEL_OVERWRITE_UPDATE = 14
    """Permission overwrite was updated for a channel."""

    CHANNEL_OVERWRITE_DELETE = 15
    """Permission overwrite was deleted from a channel."""

    CHANNEL_POSITION_UPDATE = 16
    """Channels were reordered."""

    MEMBER_KICK = 20
    """Member was removed from server."""

    MEMBER_PRUNE = 21
    """Members were pruned from server."""

    MEMBER_BAN_ADD = 22
    """Member was banned from server."""

    MEMBER_BAN_REMOVE = 23
    """Server ban was lifted for a member."""

    MEMBER_UPDATE = 24
    """Member was updated in server."""

    MEMBER_ROLE_UPDATE = 25
    """Member was added or removed from a role."""

    MEMBER_MOVE = 26
    """Member was moved to a different voice channel."""

    MEMBER_DISCONNECT = 27
    """Member was disconnected from a voice channel."""

    BOT_ADD = 28
    """Bot user was added to server."""

    ROLE_CREATE = 30
    """Role was created."""

    ROLE_UPDATE = 31
    """Role was edited."""

    ROLE_DELETE = 32
    """Role was deleted."""

    ROLE_POSITION_UPDATE = 33
    """Roles were reordered."""

    INVITE_CREATE = 40
    """Server invite was created."""

    INVITE_UPDATE = 41
    """Server invite was updated."""

    INVITE_DELETE = 42
    """Server invite was deleted."""

    WEBHOOK_CREATE = 50
    """Webhook was created."""

    WEBHOOK_UPDATE = 51
    """Webhook properties or channel were updated."""

    WEBHOOK_DELETE = 52
    """Webhook was deleted."""

    EMOJI_CREATE = 60
    """Emoji was created."""

    EMOJI_UPDATE = 61
    """Emoji name was updated."""

    EMOJI_DELETE = 62
    """Emoji was deleted."""

    MESSAGE_DELETE = 72
    """Single message was deleted."""

    MESSAGE_BULK_DELETE = 73
    """Multiple messages were deleted."""

    MESSAGE_PIN = 74
    """Message was pinned to a channel."""

    MESSAGE_UNPIN = 75
    """Message was unpinned from a channel."""

    INTEGRATION_CREATE = 80
    """App was added to server."""

    INTEGRATION_UPDATE = 81
    """App was updated (as an example, its scopes were updated)."""

    INTEGRATION_DELETE = 82
    """App was removed from server."""

    STAGE_INSTANCE_CREATE = 83
    """Stage instance was created (stage channel becomes live)."""

    STAGE_INSTANCE_UPDATE = 84
    """Stage instance details were updated."""

    STAGE_INSTANCE_DELETE = 85
    """Stage instance was deleted (stage channel no longer live)."""

    STICKER_CREATE = 90
    """Sticker was created."""

    STICKER_UPDATE = 91
    """Sticker details were updated."""

    STICKER_DELETE = 92
    """Sticker was deleted."""

    GUILD_SCHEDULED_EVENT_CREATE = 100
    """Event was created."""

    GUILD_SCHEDULED_EVENT_UPDATE = 101
    """Event was updated."""

    GUILD_SCHEDULED_EVENT_DELETE = 102
    """Event was cancelled."""

    THREAD_CREATE = 110
    """Thread was created in a channel."""

    THREAD_UPDATE = 111
    """Thread was updated."""

    THREAD_DELETE = 112
    """Thread was deleted."""

    APPLICATION_COMMAND_PERMISSION_UPDATE = 121
    """Permissions were updated for a command."""

    SOUNDBOARD_SOUND_CREATE = 130
    """Soundboard sound was created."""

    SOUNDBOARD_SOUND_UPDATE = 131
    """Soundboard sound was updated."""

    SOUNDBOARD_SOUND_DELETE = 132
    """Soundboard sound was deleted."""

    AUTO_MODERATION_RULE_CREATE = 140
    """Auto Moderation rule was created."""

    AUTO_MODERATION_RULE_UPDATE = 141
    """Auto Moderation rule was updated."""

    AUTO_MODERATION_RULE_DELETE = 142
    """Auto Moderation rule was deleted."""

    AUTO_MODERATION_BLOCK_MESSAGE = 143
    """Message was blocked by Auto Moderation."""

    AUTO_MODERATION_FLAG_TO_CHANNEL = 144
    """Message was flagged by Auto Moderation."""

    AUTO_MODERATION_USER_COMMUNICATION_DISABLED = 145
    """Member was timed out by Auto Moderation."""

    AUTO_MODERATION_QUARANTINE_USER = 146
    """Member was quarantined by Auto Moderation."""

    CREATOR_MONETIZATION_REQUEST_CREATED = 150
    """Creator monetization request was created."""

    CREATOR_MONETIZATION_TERMS_ACCEPTED = 151
    """Creator monetization terms were accepted."""

    ONBOARDING_PROMPT_CREATE = 163
    """Guild Onboarding Question was created."""

    ONBOARDING_PROMPT_UPDATE = 164
    """Guild Onboarding Question was updated."""

    ONBOARDING_PROMPT_DELETE = 165
    """Guild Onboarding Question was deleted."""

    ONBOARDING_CREATE = 166
    """Guild Onboarding was created."""

    ONBOARDING_UPDATE = 167
    """Guild Onboarding was updated."""

    HOME_SETTINGS_CREATE = 190
    """Guild Server Guide was created."""

    HOME_SETTINGS_UPDATE = 191
    """Guild Server Guide was updated."""

    VOICE_CHANNEL_STATUS_CREATE = 192
    """A voice channel status was set by a user."""

    VOICE_CHANNEL_STATUS_DELETE = 193
    """A voice channel status was deleted by a user."""


class TriggerType(IntEnum):
    """[`AutoModerationRule`][zcord.models.AutoModerationRule] trigger types.

    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-rule-object-trigger-types)
    """

    KEYWORD = 1
    """Check if content contains words from a user defined list of keywords."""

    SPAM = 3
    """Check if content represents generic spam."""

    KEYWORD_PRESET = 4
    """Check if content contains words from internal pre-defined wordsets."""

    MENTION_SPAM = 5
    """Check if content contains more unique mentions than allowed."""

    MEMBER_PROFILE = 6
    """Check if member profile contains words from a user defined \
    list of keywords."""


class KeywordPresetType(IntEnum):
    """Auto moderation [`TriggerMetadata`][zcord.models.TriggerMetadata] \
    keyword preset types.

    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-rule-object-keyword-preset-types)
    """

    PROFANITY = 1
    """Words that may be considered forms of swearing or cursing."""

    SEXUAL_CONTENT = 2
    """Words that refer to sexually explicit behavior or activity."""

    SLURS = 3
    """Personal insults or words that may be considered hate speech."""


class EventType(IntEnum):
    """[`AutoModerationRule`][zcord.models.AutoModerationRule] event types.

    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-rule-object-event-types)
    """

    MESSAGE_SEND = 1
    """When a member sends or edits a message in the guild."""

    MEMBER_UPDATE = 2
    """When a member edits their profile."""


class ActionType(IntEnum):
    """[`AutoModerationAction`][zcord.models.AutoModerationAction] action types.

    [Official docs](https://docs.discord.com/developers/resources/auto-moderation#auto-moderation-action-object-action-types)
    """

    BLOCK_MESSAGE = 1
    """Blocks a member's message and prevents it from being posted.
    A custom explanation can be specified and shown to members whenever \
    their message is blocked."""

    SEND_ALERT_MESSAGE = 2
    """Logs user content to a specified channel."""

    TIMEOUT = 3
    """Timeout user for a specified duration."""

    BLOCK_MEMBER_INTERACTION = 4
    """Prevents a member from using text, voice, or other interactions."""


class ChannelType(IntEnum):
    """[`Channel`][zcord.models.Channel] types.

    [Official docs](https://docs.discord.com/developers/resources/channel#channel-object-channel-types)
    """

    GUILD_TEXT = 0
    """A text channel within a server."""

    DM = 1
    """A direct message between users."""

    GUILD_VOICE = 2
    """A voice channel within a server."""

    GROUP_DM = 3
    """A direct message between multiple users."""

    GUILD_CATEGORY = 4
    """An organizational category that contains up to 50 channels."""

    GUILD_ANNOUNCEMENT = 5
    """A channel that users can follow and crosspost into their own server \
    (formerly news channels)."""

    ANNOUNCEMENT_THREAD = 10
    """A temporary sub-channel within a `GUILD_ANNOUNCEMENT` channel."""

    PUBLIC_THREAD = 11
    """A temporary sub-channel within a `GUILD_TEXT` or `GUILD_FORUM` \
    channel."""

    PRIVATE_THREAD = 12
    """A temporary sub-channel within a `GUILD_TEXT` channel \
    that is only viewable by those invited and those with the \
    [`MANAGE_THREADS`][zcord.bitfields.Permission] permission."""

    GUILD_STAGE_VOICE = 13
    """A voice channel for hosting events with an audience."""

    GUILD_DIRECTORY = 14
    """The channel in a hub containing the listed servers."""

    GUILD_FORUM = 15
    """Channel that can only contain threads."""

    GUILD_MEDIA = 16
    """Channel that can only contain threads, similar to `GUILD_FORUM` \
    channels."""


class OverwriteType(IntEnum):
    """[`Overwrite`][zcord.models.Overwrite] types."""

    ROLE = 0
    """Permissions based on a role."""

    MEMBER = 1
    """Permissions for a specific member."""


class VideoQualityMode(IntEnum):
    """The camera video quality modes of the voice channel

    [Official docs](https://docs.discord.com/developers/resources/channel#channel-object-video-quality-modes)
    """

    AUTO = 1
    """Discord chooses the quality for optimal performance."""

    FULL = 2
    """720p."""


class SortOrderType(IntEnum):
    """Forum [`Channel`][zcord.models.Channel] sort order types.

    [Official docs](https://docs.discord.com/developers/resources/channel#channel-object-sort-order-types)
    """

    LATEST_ACTIVITY = 0
    """Sort forum posts by activity."""

    CREATION_DATE = 1
    """Sort forum posts by creation time (newest first)."""


class ForumLayoutType(IntEnum):
    """Forum [`Channel`][zcord.models.Channel] layout types.

    [Official docs](https://docs.discord.com/developers/resources/channel#channel-object-forum-layout-types)
    """

    NOT_SET = 0
    """No default has been set for forum channel."""

    LIST_VIEW = 1
    """Display posts as a list."""

    GALLERY_VIEW = 2
    """Display posts as a collection of tiles."""


class EntitlementType(IntEnum):
    """[`Entitlement`][zcord.models.Entitlement] types.

    [Official docs](https://docs.discord.com/developers/resources/entitlement#entitlement-object-entitlement-types)
    """

    PURCHASE = 1
    """Entitlement was purchased by user."""

    PREMIUM_SUBSCRIPTION = 2
    """Entitlement for Discord Nitro subscription."""

    DEVELOPER_GIFT = 3
    """Entitlement was gifted by developer."""

    TEST_MODE_PURCHASE = 4
    """Entitlement was purchased by a dev in application test mode."""

    FREE_PURCHASE = 5
    """Entitlement was granted when the SKU was free."""

    USER_GIFT = 6
    """Entitlement was gifted by another user."""

    PREMIUM_PURCHASE = 7
    """Entitlement was claimed by user for free as a Nitro Subscriber."""

    APPLICATION_SUBSCRIPTION = 8
    """Entitlement was purchased as an app subscription."""


class EntitlementOwnerType(IntEnum):
    """Type of entitlement subscription.

    | Name | Value |
    |------|-------|
    | `GUILD` | `1` |
    | `USER` | `2` |
    """

    GUILD = 1
    USER = 2


class DefaultMessageNotificationLevel(IntEnum):
    """[`Guild`][zcord.models.Guild] default message notification levels.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-default-message-notification-level)
    """

    ALL_MESSAGES = 0
    """Members will receive notifications for all messages by default."""

    ONLY_MENTIONS = 1
    """Members will receive notifications only for messages \
    that `@mention` them by default."""


class ExplicitContentFilterLevel(IntEnum):
    """[`Guild`][zcord.models.Guild] explicit content filter levels.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-explicit-content-filter-level)
    """

    DISABLED = 0
    """Media content will not be scanned."""

    MEMBERS_WITHOUT_ROLES = 1
    """Media content sent by members without roles will be scanned."""

    ALL_MEMBERS = 2
    """Media content sent by all members will be scanned."""


class MFALevel(IntEnum):
    """[`Guild`][zcord.models.Guild] multi factor authentication levels.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-mfa-level)
    """

    NONE = 0
    """Guild has no MFA/2FA requirement for moderation actions."""

    ELEVATED = 1
    """Guild has a 2FA requirement for moderation actions."""


class VerificationLevel(IntEnum):
    """[`Guild`][zcord.models.Guild] verification levels.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-verification-level)
    """

    NONE = 0
    """Unrestricted."""

    LOW = 1
    """Must have verified email on account."""

    MEDIUM = 2
    """Must be registered on Discord for longer than 5 minutes."""

    HIGH = 3
    """Must be a member of the server for longer than 10 minutes."""

    VERY_HIGH = 4
    """Must have a verified phone number."""


class GuildAgeRestrictionLevel(IntEnum):
    """[`Guild`][zcord.models.Guild] age-restriction levels.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-guild-nsfw-level)
    """

    DEFAULT = 0
    """Guild is not yet rated by Discord."""

    EXPLICIT = 1
    """Guild has mature content only suitable for users over 18."""

    SAFE = 2
    """Guild is safe for work."""

    AGE_RESTRICTED = 3
    """Guild has mildly mature content that may not be suitable \
    for users under 18."""


class PremiumTier(IntEnum):
    """[`Guild`][zcord.models.Guild] server boost levels.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-premium-tier)
    """

    NONE = 0
    """Guild has not unlocked any Server Boost perks."""

    TIER_1 = 1
    """Guild has unlocked Server Boost level 1 perks."""

    TIER_2 = 2
    """Guild has unlocked Server Boost level 2 perks."""

    TIER_3 = 3
    """Guild has unlocked Server Boost level 3 perks."""


class IntegrationExpireBehavior(IntEnum):
    """[`Integration`][zcord.models.Integration] \
    expiring subscribers behaviors.

    [Official docs](https://docs.discord.com/developers/resources/guild#integration-object-integration-expire-behaviors)
    """

    REMOVE_ROLE = 0
    """Remove the subscriber role from the user on expiration."""

    KICK = 1
    """Remove the user from the guild on expiration."""


class OnboardingMode(IntEnum):
    """[`GuildOnboarding`][zcord.models.GuildOnboarding] onboarding modes.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-onboarding-object-onboarding-mode)
    """

    ONBOARDING_DEFAULT = 0
    """Counts only Default Channels towards constraints."""

    ONBOARDING_ADVANCED = 1
    """Counts Default Channels and Questions towards constraints."""


class PromptType(IntEnum):
    """[`GuildOnboarding`][zcord.models.GuildOnboarding] prompt types.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-onboarding-object-prompt-types)
    """

    MULTIPLE_CHOICE = 0
    """Prompt offers multiple options to select from."""

    DROPDOWN = 1
    """Prompt offers a dropdown menu to select from."""


class GuildScheduledEventPrivacyLevel(IntEnum):
    """[`GuildScheduledEvent`][zcord.models.GuildScheduledEvent] privacy levels.

    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-object-guild-scheduled-event-privacy-level)
    """

    GUILD_ONLY = 2
    """The scheduled event is only accessible to guild members."""


class GuildScheduledEventEntityType(IntEnum):
    """[`GuildScheduledEvent`][zcord.models.GuildScheduledEvent] entity types.

    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-object-guild-scheduled-event-entity-types)
    """

    STAGE_INSTANCE = 1
    """The scheduled event is in a stage channel."""

    VOICE = 2
    """The scheduled event is in a voice channel."""

    EXTERNAL = 3
    """The scheduled event is somewhere else not associated with Discord."""


class GuildScheduledEventStatus(IntEnum):
    """[`GuildScheduledEvent`][zcord.models.GuildScheduledEvent] statuses.

    Once this is set to `COMPLETED` or `CANCELED`.
    It can no longer be updated.

    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-object-guild-scheduled-event-status)
    """

    SCHEDULED = 1
    """The scheduled event has not started yet."""

    ACTIVE = 2
    """The scheduled event is currently active."""

    COMPLETED = 3
    """The scheduled event has ended."""

    CANCELED = 4
    """The scheduled event was canceled."""


class GuildScheduledEventRecurrenceRuleFrequency(IntEnum):
    """[`GuildScheduledEventRecurrenceRule`][zcord.models.GuildScheduledEventRecurrennceRule] frequency.

    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-recurrence-rule-object-guild-scheduled-event-recurrence-rule-frequency)
    """  # noqa: E501

    YEARLY = 0
    MONTHLY = 1
    WEEKLY = 2
    DAILY = 3


class GuildScheduledEventRecurrenceRuleWeekday(IntEnum):
    """[`GuildScheduledEventRecurrenceRule`][zcord.models.GuildScheduledEventRecurrenceRule] weekdays.

    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-recurrence-rule-object-guild-scheduled-event-recurrence-rule-frequency)
    """  # noqa: E501

    MONDAY = 0
    TUESDAY = auto()
    WEDNESDAY = auto()
    THURSDAY = auto()
    FRIDAY = auto()
    SATURDAY = auto()
    SUNDAY = auto()


class GuildScheduledEventRecurrenceRuleMonth(IntEnum):
    """[`GuildScheduledEventRecurrenceRule`][zcord.models.GuildScheduledEventRecurrenceRule] months.

    [Official docs](https://docs.discord.com/developers/resources/guild-scheduled-event#guild-scheduled-event-recurrence-rule-object-guild-scheduled-event-recurrence-rule-month)
    """  # noqa: E501

    JANUARY = 1
    FEBRUARY = auto()
    MARCH = auto()
    APRIL = auto()
    MAY = auto()
    JUNE = auto()
    JULY = auto()
    AUGUST = auto()
    SEPTEMBER = auto()
    OCTOBER = auto()
    NOVEMBER = auto()
    DECEMBER = auto()


class InviteType(IntEnum):
    """[`Invite`][zcord.models.Invite] types.

    [Official docs](https://docs.discord.com/developers/resources/invite#invite-object-invite-types)
    """

    GUILD = 0
    """Joins the user to a guild."""

    GROUP_DM = 1
    """Joins the user to a GDM."""

    FRIEND = 2
    """Adds the user as a friend."""


class InviteTargetType(IntEnum):
    """[`Invite`][zcord.models.Invite] target types.

    [Official docs](https://docs.discord.com/developers/resources/invite#invite-object-invite-target-types)
    """

    STREAM = 1
    """The invite is for a stream in a voice channel."""

    EMBEDDED_APPLICATION = 2
    """The invite is for an Activity in a voice channel."""


class MessageType(IntEnum):
    """[`Message`][zcord.models.Message] types.

    [Official docs](https://docs.discord.com/developers/resources/message#message-object-message-types)
    """

    DEFAULT = 0
    """A default message.

    Deletable: True
    """

    RECIPIENT_ADD = 1
    """A message sent when a user is added to a group DM or thread.

    Deletable: False
    """

    RECIPIENT_REMOVE = 2
    """A message sent when a user is removed from a group DM or thread.

    Deletable: False
    """

    CALL = 3
    """A message sent when a user creates a call in a private channel.

    Deletable: False
    """

    CHANNEL_NAME_CHANGE = 4
    """A message sent when a group DM or thread's name is changed.

    Deletable: False
    """

    CHANNEL_ICON_CHANGE = 5
    """A message sent when a group DM's icon is changed.

    Deletable: False
    """

    CHANNEL_PINNED_MESSAGE = 6
    """A message sent when a message is pinned in a channel.

    Deletable: True
    """

    USER_JOIN = 7
    """A message sent when a user joins a guild.

    Deletable: True
    """

    GUILD_BOOST = 8
    """A message sent when a user subscribes to (boosts) a guild.

    Deletable: true
    """

    GUILD_BOOST_TIER_1 = 9
    """A message sent when a user subscribes to (boosts) a guild to tier 1.

    Deletable: True
    """

    GUILD_BOOST_TIER_2 = 10
    """A message sent when a user subscribes to (boosts) a guild to tier 2.

    Deletable: True
    """

    GUILD_BOOST_TIER_3 = 11
    """A message sent when a user subscribes to (boosts) a guild to tier 3.

    Deletable: True
    """

    CHANNEL_FOLLOW_ADD = 12
    """A message sent when a news channel is followed.

    Deletable: True
    """

    GUILD_DISCOVERY_DISQUALIFIED = 14
    """A message sent when a guild is disqualified from discovery."""

    GUILD_DISCOVERY_REQUALIFIED = 15
    """A message sent when a guild requalifies for discovery."""

    GUILD_DISCOVERY_GRACE_PERIOD_INITIAL_WARNING = 16
    """A message sent when a guild has failed discovery requirements for a week.
    """

    GUILD_DISCOVERY_GRACE_PERIOD_FINAL_WARNING = 17
    """A message sent when a guild has failed discovery requirements \
    for 3 weeks."""

    THREAD_CREATED = 18
    """A message sent when a thread is created."""

    REPLY = 19
    """A message sent when a user replies to a message."""

    CHAT_INPUT_COMMAND = 20
    """A message sent when a user uses a slash command."""

    THREAD_STARTER_MESSAGE = 21
    """A message sent when a thread starter message is added to a thread."""

    GUILD_INVITE_REMINDER = 22
    """A message sent to remind users to invite friends to a guild."""

    CONTEXT_MENU_COMMAND = 23
    """A message sent when a user uses a context menu command."""

    AUTO_MODERATION_ACTION = 24
    """A message sent when auto moderation takes an action."""

    ROLE_SUBSCRIPTION_PURCHASE = 25
    """A message sent when a user purchases or renews a role subscription."""

    INTERACTION_PREMIUM_UPSELL = 26
    """A message sent when a user is upsold to a premium interaction."""

    STAGE_START = 27
    """A message sent when a stage channel starts."""

    STAGE_END = 28
    """A message sent when a stage channel ends."""

    STAGE_SPEAKER = 29
    """A message sent when a user starts speaking in a stage channel."""

    STAGE_TOPIC = 31
    """A message sent when a stage channel's topic is changed."""

    GUILD_APPLICATION_PREMIUM_SUBSCRIPTION = 32
    """A message sent when a user purchases an application premium subscription.
    """

    GUILD_INCIDENT_ALERT_MODE_ENABLED = 36
    """A message sent when a user enabled lockdown for the guild."""

    GUILD_INCIDENT_ALERT_MODE_DISABLED = 37
    """A message sent when a user disables lockdown for the guild."""

    GUILD_INCIDENT_REPORT_RAID = 38
    """A message sent when a user reports a raid for the guild."""

    GUILD_INCIDENT_REPORT_FALSE_ALARM = 39
    """A message sent when a user reports a false alarm for the guild."""

    PURCHASE_NOTIFICATION = 44
    """A message sent when a user purchases a guild product."""

    POLL_RESULT = 46
    """A message sent when a poll is finalized."""


class MessageActivityType(IntEnum):
    """[`MessageActivity`][zcord.models.MessageActivity] types.

    [Official docs](https://docs.discord.com/developers/resources/message#message-object-message-activity-types)
    """

    JOIN = 1
    """Allows others to join a game with the user."""

    SPECTATE = 2
    """Allows others to spectate a game the user is playing."""

    LISTEN = 3
    """Allows others to listen to a song with the user."""

    JOIN_REQUEST = 5
    """Asks others to invite the user to a game."""

    STREAM_REQUEST = 6
    """Asks others to stream the game."""


class MessageReferenceType(IntEnum):
    """[`MessageReference`][zcord.models.MessageReference] types.

    [Official docs](https://docs.discord.com/developers/resources/message#message-reference-types)
    """

    DEFAULT = 0
    """A standard reference used by replies."""

    FORWARD = 1
    """Reference used to point to a message at a point in time."""


class EmbedType(StrEnum):
    """[`Embed`][zcord.models.Embed] types.

    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-types)
    """

    RICH = "rich"
    """Generic embed rendered from embed attributes."""

    IMAGE = "image"
    """Image embed."""

    VIDEO = "video"
    """Video embed."""

    AUDIO = "audio"
    """Audio embed rendered with an inline audio player."""

    GIFV = "gifv"
    """Animated gif image embed rendered as a video embed."""

    ARTICLE = "article"
    """Article embed."""

    LINK = "link"
    """Link embed."""

    POLL_RESULT = "poll_result"
    """[`Poll`][zcord.models.Poll] result embed."""

    COMPONENTS = "components"
    """Link preview built from Discord components."""


class AllowedMentionType(StrEnum):
    """[`AllowedMention`][] types.

    [Official docs](https://docs.discord.com/developers/resources/message#allowed-mentions-object-allowed-mention-types)
    """

    ROLE_MENTIONS = "roles"
    """Controls role mentions."""

    USER_MENTIONS = "users"
    """Controls user mentions."""

    EVERYONE_MENTIONS = "everyone"
    """Controls `@everyone` and `@here` mentions."""


class BaseThemeType(IntEnum):
    """[`SharedClientTheme`][zcord.models.SharedClientTheme] base theme types.

    [Official docs](https://docs.discord.com/developers/resources/message#base-theme-types)
    """

    UNSET = 0
    """Custom theme base them is not set.

    Notes:
        This is equivalent to `DARK`.
    """

    DARK = 1
    """Default Discord dark theme."""

    LIGHT = 2
    """Discord light theme."""

    DARKER = 3
    """Discord darker theme."""

    MIDNIGHT = 4
    """Discord midnight (AMOLED) theme."""


class LayoutType(IntEnum):
    """[`Poll`][zcord.models.Poll] layout types.

    [Official docs](https://docs.discord.com/developers/resources/poll#layout-type)
    """

    DEFAULT = 1
    """The default layout type."""


class SkuType(IntEnum):
    """[`Sku`][zcord.models.Sku] types.

    [Official docs](https://docs.discord.com/developers/resources/sku#sku-object-sku-types)
    """

    DURABLE = 2
    """Durable one-time purchase."""

    CONSUMABLE = 3
    """Consumable one-time purchase."""

    SUBSCRIPTION = 5
    """Represents a recurring subscription."""

    SUBSCRIPTION_GROUP = 6
    """System-generated group for each SUBSCRIPTION SKU created."""


class PrivacyLevel(IntEnum):
    """[`StageInstance`][zcord.models.StageInstance] privacy levels.

    [Official docs](https://docs.discord.com/developers/resources/stage-instance#stage-instance-object-privacy-level)
    """

    PUBLIC = 1
    """The Stage instance is visible publicly. (deprecated)"""

    GUILD_ONLY = 2
    """The Stage instance is visible to only guild members."""


class StickerType(IntEnum):
    """[`Sticker`][zcord.models.Sticker] types.

    [Official docs](https://docs.discord.com/developers/resources/sticker#sticker-object-sticker-types)
    """

    STANDARD = 1
    """An official sticker in a pack."""

    GUILD = 2
    """A sticker uploaded to a guild for the guild's members."""


class StickerFormatType(IntEnum):
    """[`Sticker`][zcord.models.Sticker] format types.

    [Official docs](https://docs.discord.com/developers/resources/sticker#sticker-object-sticker-format-types)
    """

    PNG = 1
    """PNG."""

    APNG = 2
    """Animated PNG."""

    LOTTIE = 3
    """JSON type."""

    GIF = 4
    """GIF."""


class SubscriptionStatus(IntEnum):
    """[`Subscription`][zcord.models.Subscription] statuses.

    [Official docs](https://docs.discord.com/developers/resources/subscription#subscription-statuses)
    """

    ACTIVE = 0
    """Subscription is active and scheduled to renew."""

    INACTIVE = 1
    """Subscription is inactive and not being charged."""

    ENDING = 2
    """Subscription is active but will not renew."""


class PremiumType(IntEnum):
    """[`User`][zcord.models.User]'s nitro subscription levels.

    [Official docs](https://docs.discord.com/developers/resources/user#user-object-premium-types)
    """

    NONE = 0
    """No Nitro."""

    NITRO_CLASSIC = 1
    """Nitro Classic."""

    NITRO = 2
    """Nitro."""

    NITRO_BASIC = 3
    """Nitro Basic."""


class NameplatePalette(StrEnum):
    """[`Nameplate`][zcord.models.Nameplate] `palette`s.

    [Official docs](https://docs.discord.com/developers/resources/user#nameplate-nameplate-structure)
    """

    CRIMSON = "crimson"
    BERRY = "berry"
    SKY = "sky"
    TEAL = "teal"
    FOREST = "forest"
    BUBBLE_GUM = "bubble_gum"
    VIOLET = "violet"
    COBALT = "cobalt"
    CLOVER = "clover"
    LEMON = "lemon"
    WHITE = "white"


class Service(StrEnum):
    """[`Connection`][zcord.models.Connection] services.

    [Official docs](https://docs.discord.com/developers/resources/user#connection-object-services)
    """

    AMAZON_MUSIC = "amazon-music"
    BUNGIE = "bungie"
    BLUESKY = "bluesky"
    CRUNCHYROLL = "crunchyroll"
    DOMAIN = "domain"
    EBAY = "ebay"
    EPIC_GAMES = "epicgames"
    FACEBOOK = "facebook"
    GITHUB = "github"
    INSTAGRAM = "instagram"
    MASTODON = "mastodon"
    PAYPAL = "paypal"
    PLAYSTATION = "playstation"
    REDDIT = "reddit"
    ROBLOX = "roblox"
    SPOTIFY = "spotify"
    SKYPE = "skype"
    STEAM = "steam"
    TIKTOK = "tiktok"
    TWITCH = "twitch"
    TWITTER = "twitter"
    X = TWITTER
    XBOX = "xbox"
    YOUTUBE = "youtube"


class VisibilityType(IntEnum):
    """[`Connection`][zcord.models.Connection] visibility types.

    [Official docs](https://docs.discord.com/developers/resources/user#connection-object-visibility-types)
    """

    NONE = 0
    """Invisible to everyone except the user themselves."""

    EVERYONE = 1
    """Visible to everyone."""


class WebhookType(IntEnum):
    """[`Webhook`][zcord.models.Webhook] types.

    [Official docs](https://docs.discord.com/developers/resources/webhook#webhook-object-webhook-types)
    """

    INCOMING = 1
    """Incoming Webhooks can post messages to channels \
    with a generated token."""

    CHANNEL_FOLLOWER = 2
    """Channel Follower Webhooks are internal webhooks \
    used with Channel Following to post new messages into channels."""

    APPLICATION = 3
    """Application webhooks are webhooks used with Interactions."""


class GatewayEvent(StrEnum):
    """Gateway send/receive events.

    [Official docs](https://docs.discord.com/developers/events/gateway-events#send-events)
    [Official docs](https://docs.discord.com/developers/events/gateway-events#receive-events)
    """

    IDENTIFY = "IDENTIFY"
    """Triggers the initial handshake with the gateway."""

    RESUME = "RESUME"
    """Resumes a dropped gateway connection."""

    HEARTBEAT = "HEARTBEAT"
    """Maintains an active gateway connection."""

    REQUEST_GUILD_MEMBERS = "REQUEST_GUILD_MEMBERS"
    """Requests members for a guild."""

    REQUEST_SOUNDBOARD_SOUNDS = "REQUEST_SOUNDBOARD_SOUNDS"
    """Requests soundboard sounds in a set of guilds."""

    REQUEST_CHANNEL_INFO = "REQUEST_CHANNEL_INFO"
    """Requests ephemeral channel data for channels in a guild."""

    UPDATE_VOICE_STATE = "UPDATE_VOICE_STATE"
    """Joins, moves, or disconnects the app from a voice channel."""

    UPDATE_PRESENCE = "UPDATE_PRESENCE"
    """Updates an app's presence."""

    HELLO = "HELLO"
    """Defines the heartbeat interval."""

    READY = "READY"
    """Contains the initial state information."""

    RESUMED = "RESUMED"
    """Response to Resume."""

    RECONNECT = "RECONNECT"
    """Server is going away, client should reconnect to gateway and resume."""

    RATE_LIMITED = "RATE_LIMITED"
    """Application was rate limited for a gateway opcode."""

    INVALID_SESSION = "INVALID_SESSION"
    """Failure response to Identify or Resume or invalid active session."""

    APPLICATION_COMMAND_PERMISSIONS_UPDATE = (
        "APPLICATION_COMMAND_PERMISSIONS_UPDATE"
    )
    """Application command permission was updated."""

    AUTO_MODERATION_RULE_CREATE = "AUTO_MODERATION_RULE_CREATE"
    """Auto Moderation rule was created."""

    AUTO_MODERATION_RULE_UPDATE = "AUTO_MODERATION_RULE_UPDATE"
    """Auto Moderation rule was updated."""

    AUTO_MODERATION_RULE_DELETE = "AUTO_MODERATION_RULE_DELETE"
    """Auto Moderation rule was deleted."""

    AUTO_MODERATION_ACTION_EXECUTION = "AUTO_MODERATION_ACTION_EXECUTION"
    """Auto Moderation rule was triggered and an action was executed \
    (e.g. a message was blocked)."""

    CHANNEL_CREATE = "CHANNEL_CREATE"
    """New guild channel created."""

    CHANNEL_UPDATE = "CHANNEL_UPDATE"
    """Channel was updated."""

    CHANNEL_DELETE = "CHANNEL_DELETE"
    """Channel was deleted."""

    CHANNEL_INFO = "CHANNEL_INFO"
    """Response to Request Channel Info."""

    CHANNEL_PINS_UPDATE = "CHANNEL_PINS_UPDATE"
    """Message was pinned or unpinned."""

    THREAD_CREATE = "THREAD_CREATE"
    """Thread created, also sent when being added to a private thread."""

    THREAD_UPDATE = "THREAD_UPDATE"
    """Thread was updated."""

    THREAD_DELETE = "THREAD_DELETE"
    """Thread was deleted."""

    THREAD_LIST_SYNC = "THREAD_LIST_SYNC"
    """Sent when gaining access to a channel, \
    contains all active threads in that channel."""

    THREAD_MEMBER_UPDATE = "THREAD_MEMBER_UPDATE"
    """Thread member for the current user was updated."""

    THREAD_MEMBERS_UPDATE = "THREAD_MEMBERS_UPDATE"
    """Some user(s) were added to or removed from a thread."""

    ENTITLEMENT_CREATE = "ENTITLEMENT_CREATE"
    """Entitlement was created."""

    ENTITLEMENT_UPDATE = "ENTITLEMENT_UPDATE"
    """Entitlement was updated or renewed."""

    ENTITLEMENT_DELETE = "ENTITLEMENT_DELETE"
    """Entitlement was deleted."""

    GUILD_CREATE = "GUILD_CREATE"
    """Lazy-load for unavailable guild, guild became available, \
    or user joined a new guild."""

    GUILD_UPDATE = "GUILD_UPDATE"
    """Guild was updated."""

    GUILD_DELETE = "GUILD_DELETE"
    """Guild became unavailable, or user left/was removed from a guild."""

    GUILD_AUDIT_LOG_ENTRY_CREATE = "GUILD_AUDIT_LOG_ENTRY_CREATE"
    """A guild audit log entry was created."""

    GUILD_BAN_ADD = "GUILD_BAN_ADD"
    """User was banned from a guild."""

    GUILD_BAN_REMOVE = "GUILD_BAN_REMOVE"
    """User was unbanned from a guild."""

    GUILD_EMOJIS_UPDATE = "GUILD_EMOJIS_UPDATE"
    """Guild emojis were updated."""

    GUILD_STICKERS_UPDATE = "GUILD_STICKERS_UPDATE"
    """Guild stickers were updated."""

    GUILD_INTEGRATIONS_UPDATE = "GUILD_INTEGRATIONS_UPDATE"
    """Guild integration was updated."""

    GUILD_MEMBER_ADD = "GUILD_MEMBER_ADD"
    """New user joined a guild."""

    GUILD_MEMBER_REMOVE = "GUILD_MEMBER_REMOVE"
    """User was removed from a guild."""

    GUILD_MEMBER_UPDATE = "GUILD_MEMBER_UPDATE"
    """Guild member was updated."""

    GUILD_MEMBERS_CHUNK = "GUILD_MEMBERS_CHUNK"
    """Response to Request Guild Members."""

    GUILD_ROLE_CREATE = "GUILD_ROLE_CREATE"
    """Guild role was created."""

    GUILD_ROLE_UPDATE = "GUILD_ROLE_UPDATE"
    """Guild role was updated."""

    GUILD_ROLE_DELETE = "GUILD_ROLE_DELETE"
    """Guild role was deleted."""

    GUILD_SCHEDULED_EVENT_CREATE = "GUILD_SCHEDULED_EVENT_CREATE"
    """Guild scheduled event was created."""

    GUILD_SCHEDULED_EVENT_UPDATE = "GUILD_SCHEDULED_EVENT_UPDATE"
    """Guild scheduled event was updated."""

    GUILD_SCHEDULED_EVENT_DELETE = "GUILD_SCHEDULED_EVENT_DELETE"
    """Guild scheduled event was deleted."""

    GUILD_SCHEDULED_EVENT_USER_ADD = "GUILD_SCHEDULED_EVENT_USER_ADD"
    """User subscribed to a guild scheduled event."""

    GUILD_SCHEDULED_EVENT_USER_REMOVE = "GUILD_SCHEDULED_EVENT_USER_REMOVE"
    """User unsubscribed from a guild scheduled event."""

    GUILD_SOUNDBOARD_SOUND_CREATE = "GUILD_SOUNDBOARD_SOUND_CREATE"
    """Guild soundboard sound was created."""

    GUILD_SOUNDBOARD_SOUND_UPDATE = "GUILD_SOUNDBOARD_SOUND_UPDATE"
    """Guild soundboard sound was updated."""

    GUILD_SOUNDBOARD_SOUND_DELETE = "GUILD_SOUNDBOARD_SOUND_DELETE"
    """Guild soundboard sound was deleted."""

    GUILD_SOUNDBOARD_SOUNDS_UPDATE = "GUILD_SOUNDBOARD_SOUNDS_UPDATE"
    """Guild soundboard sounds were updated."""

    SOUNDBOARD_SOUNDS = "SOUNDBOARD_SOUNDS"
    """Response to Request Soundboard Sounds."""

    INTEGRATION_CREATE = "INTEGRATION_CREATE"
    """Guild integration was created."""

    INTEGRATION_UPDATE = "INTEGRATION_UPDATE"
    """Guild integration was updated."""

    INTEGRATION_DELETE = "INTEGRATION_DELETE"
    """Guild integration was deleted."""

    INTERACTION_CREATE = "INTERACTION_CREATE"
    """User used an interaction, such as an Application Command."""

    INVITE_CREATE = "INVITE_CREATE"
    """Invite to a channel was created."""

    INVITE_DELETE = "INVITE_DELETE"
    """Invite to a channel was deleted."""

    MESSAGE_CREATE = "MESSAGE_CREATE"
    """Message was created."""

    MESSAGE_UPDATE = "MESSAGE_UPDATE"
    """Message was edited."""

    MESSAGE_DELETE = "MESSAGE_DELETE"
    """Message was deleted."""

    MESSAGE_DELETE_BULK = "MESSAGE_DELETE_BULK"
    """Multiple messages were deleted at once."""

    MESSAGE_REACTION_ADD = "MESSAGE_REACTION_ADD"
    """User reacted to a message."""

    MESSAGE_REACTION_REMOVE = "MESSAGE_REACTION_REMOVE"
    """User removed a reaction from a message."""

    MESSAGE_REACTION_REMOVE_ALL = "MESSAGE_REACTION_REMOVE_ALL"
    """All reactions were explicitly removed from a message."""

    MESSAGE_REACTION_REMOVE_EMOJI = "MESSAGE_REACTION_REMOVE_EMOJI"
    """All reactions for a given emoji \
    were explicitly removed from a message."""

    PRESENCE_UPDATE = "PRESENCE_UPDATE"
    """User was updated."""

    STAGE_INSTANCE_CREATE = "STAGE_INSTANCE_CREATE"
    """Stage instance was created."""

    STAGE_INSTANCE_UPDATE = "STAGE_INSTANCE_UPDATE"
    """Stage instance was updated."""

    STAGE_INSTANCE_DELETE = "STAGE_INSTANCE_DELETE"
    """Stage instance was deleted or closed."""

    SUBSCRIPTION_CREATE = "SUBSCRIPTION_CREATE"
    """Premium App Subscription was created."""

    SUBSCRIPTION_UPDATE = "SUBSCRIPTION_UPDATE"
    """Premium App Subscription was updated."""

    SUBSCRIPTION_DELETE = "SUBSCRIPTION_DELETE"
    """Premium App Subscription was deleted."""

    TYPING_START = "TYPING_START"
    """User started typing in a channel."""

    USER_UPDATE = "USER_UPDATE"
    """Properties about the user changed."""

    VOICE_CHANNEL_EFFECT_SEND = "VOICE_CHANNEL_EFFECT_SEND"
    """Someone sent an effect in a voice channel \
    the current user is connected to."""

    VOICE_CHANNEL_START_TIME_UPDATE = "VOICE_CHANNEL_START_TIME_UPDATE"
    """Voice channel start time was updated."""

    VOICE_CHANNEL_STATUS_UPDATE = "VOICE_CHANNEL_STATUS_UPDATE"
    """Voice channel status was updated."""

    VOICE_STATE_UPDATE = "VOICE_STATE_UPDATE"
    """Someone joined, left, or moved a voice channel."""

    VOICE_SERVER_UPDATE = "VOICE_SERVER_UPDATE"
    """Guild's voice server was updated."""

    WEBHOOKS_UPDATE = "WEBHOOKS_UPDATE"
    """Guild channel webhook was created, update, or deleted."""

    MESSAGE_POLL_VOTE_ADD = "MESSAGE_POLL_VOTE_ADD"
    """User voted on a poll."""

    MESSAGE_POLL_VOTE_REMOVE = "MESSAGE_POLL_VOTE_REMOVE"
    """User removed a vote on a poll."""


class WebhookEventType(IntEnum):
    """[`WebhookEventPayload`][] types.

    [Official docs](https://docs.discord.com/developers/events/webhook-events#webhook-types)
    """

    PING = 0
    """PING event sent to verify your Webhook Event URL is active."""

    EVENT = 1
    """Webhook event (details for event in event body object)"""


class WebhookEventBodyType(StrEnum):
    """[`WebhookEventBody`][] types.

    [Official docs](https://docs.discord.com/developers/events/webhook-events#event-types)
    """

    APPLICATION_AUTHORIZED = "APPLICATION_AUTHORIZED"
    """Sent when an app was authorized by a user \
    to a server or their account."""

    APPLICATION_DEAUTHORIZED = "APPLICATION_DEAUTHORIZED"
    """Sent when an app was deauthorized by a user."""

    ENTITLEMENT_CREATE = "ENTITLEMENT_CREATE"
    """Entitlement was created."""

    ENTITLEMENT_UPDATE = "ENTITLEMENT_UPDATE"
    """Entitlement was updated."""

    ENTITLEMENT_DELETE = "ENTITLEMENT_DELETE"
    """Entitlement was deleted."""

    QUEST_USER_ENROLLMENT = "QUEST_USER_ENROLLMENT"
    """User was added to a Quest (currently unavailable)."""

    LOBBY_MESSAGE_CREATE = "LOBBY_MESSAGE_CREATE"
    """Sent when a message is created in a lobby."""

    LOBBY_MESSAGE_UPDATE = "LOBBY_MESSAGE_UPDATE"
    """Sent when a message is updated in a lobby."""

    LOBBY_MESSAGE_DELETE = "LOBBY_MESSAGE_DELETE"
    """Sent when a message is deleted from a lobby."""

    GAME_DIRECT_MESSAGE_CREATE = "GAME_DIRECT_MESSAGE_CREATE"
    """Sent when a direct message is created \
    during an active Social SDK session."""

    GAME_DIRECT_MESSAGE_UPDATE = "GAME_DIRECT_MESSAGE_UPDATE"
    """Sent when a direct message is updated \
    during an active Social SDK session."""

    GAME_DIRECT_MESSAGE_DELETE = "GAME_DIRECT_MESSAGE_DELETE"
    """Sent when a direct message is deleted \
    during an active Social SDK session."""


class OptionalAuditEntryInfoType(StrEnum):
    ROLE = "0"
    MEMBER = "1"


class InteractionType(IntEnum):
    """[`Interaction`][] types.

    [Official docs](https://docs.discord.com/developers/interactions/receiving-and-responding#interaction-object-interaction-type)
    """

    PING = 1
    """Discord is pinging the application """

    APPLICATION_COMMAND = 2
    """User uses an application command"""

    MESSAGE_COMPONENT = 3
    """User triggers a message component"""

    APPLICATION_COMMAND_AUTOCOMPLETE = 4
    """User is requesting an application command option to be auto-completed"""

    MODAL_SUBMIT = 5
    """User submits a modal"""


class MembershipState(IntEnum):
    """[`TeamMember`][zcord.models.TeamMember] membership states.

    [Official docs](https://docs.discord.com/developers/topics/teams#data-models-membership-state-enum)
    """

    INVITED = 1
    ACCEPTED = 2


class WidgetStyle(StrEnum):
    """[GuildWidget][zcord.models.GuildWidget] image styles."""

    SHIELD = "shield"
    """shield style widget with Discord icon and guild members online count."""

    BANNER_1 = "banner1"
    """Large image with guild icon, name and online count. \
    "POWERED BY DISCORD" as the footer of the widget."""

    BANNER_2 = "banner2"
    """Smaller widget style with guild icon, name and online count. \
    Split on the right with Discord logo."""

    BANNER_3 = "banner3"
    """Large image with guild icon, name and online count. \
    In the footer, Discord logo on the left and "Chat Now" on the right."""

    BANNER_4 = "banner4"
    """Large Discord logo at the top of the widget. \
    Guild icon, name and online count in the middle portion of the widget and \
    a "JOIN MY SERVER" button at the bottom."""


class GetTargetUsersJobStatusCode(IntEnum):
    """
    Status codes for [Get target users job status endpoint](https://docs.discord.com/developers/resources/invite#get-target-users-job-status)
    """

    UNSPECIFIED = 0
    """The default value."""

    PROCESSING = 1
    """The job is still being processed."""

    COMPLETED = 2
    """The job has been completed successfully."""

    FAILED = 3
    """The job has failed, see `error_message` field for more details."""
