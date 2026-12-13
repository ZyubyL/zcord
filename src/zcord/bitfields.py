"""Collection of Discord bitflags."""

from enum import IntFlag


class Permission(IntFlag):
    """Discord Permission Flags

    [Official docs](https://docs.discord.com/developers/topics/permissions#permissions-bitwise-permission-flags)
    """

    CREATE_INSTANT_INVITE = 1 << 0
    """Allows creation of instant invites."""

    KICK_MEMBERS = 1 << 1
    """Allows kicking members."""

    BAN_MEMBERS = 1 << 2
    """Allows banning members."""

    ADMINISTRATOR = 1 << 3
    """Allows all permissions and bypasses channel permission overwrites."""

    MANAGE_CHANNELS = 1 << 4
    """Allows management and editing of channels."""

    MANAGE_GUILD = 1 << 5
    """Allows management and editing of the guild."""

    ADD_REACTIONS = 1 << 6
    """Allows for adding new reactions to messages.
    This permission does not apply to reacting with an existing reaction \
    on a message."""

    VIEW_AUDIT_LOG = 1 << 7
    """Allows for viewing of audit logs."""

    PRIORITY_SPEAKER = 1 << 8
    """Allows for using priority speaker in a voice channel."""

    STREAM = 1 << 9
    """Allows the user to go live."""

    VIEW_CHANNEL = 1 << 10
    """Allows guild members to view a channel, which includes reading messages \
    in text channels and joining voice channels."""

    SEND_MESSAGES = 1 << 11
    """Allows for sending messages in a channel and creating threads \
    in a forum (does not allow sending messages in threads)."""

    SEND_TTS_MESSAGES = 1 << 12
    """Allows for sending of `/tts` messages."""

    MANAGE_MESSAGES = 1 << 13
    """Allows for deletion of other users messages."""

    EMBED_LINKS = 1 << 14
    """Links sent by users with this permission will be auto-embedded."""

    ATTACH_FILES = 1 << 15
    """Allows for uploading images and files."""

    READ_MESSAGE_HISTORY = 1 << 16
    """Allows for reading of message history."""

    MENTION_EVERYONE = 1 << 17
    """Allows for using the `@everyone` tag to notify all users in a channel, \
    and the `@here` tag to notify all online users in a channel."""

    USE_EXTERNAL_EMOJIS = 1 << 18
    """Allows the usage of custom emojis from other servers."""

    VIEW_GUILD_INSIGHTS = 1 << 19
    """Allows for viewing guild insights."""

    CONNECT = 1 << 20
    """Allows for joining of a voice channel."""

    SPEAK = 1 << 21
    """Allows for speaking in a voice channel."""

    MUTE_MEMBERS = 1 << 22
    """Allows for muting members in a voice channel."""

    DEAFEN_MEMBERS = 1 << 23
    """Allows for deafening of members in a voice channel."""

    MOVE_MEMBERS = 1 << 24
    """Allows for moving of members between voice channels."""

    USE_VAD = 1 << 25
    """Allows for using voice-activity-detection in a voice channel."""

    CHANGE_NICKNAME = 1 << 26
    """Allows for modification of own nickname."""

    MANAGE_NICKNAMES = 1 << 27
    """Allows for modification of other users nicknames."""

    MANAGE_ROLES = 1 << 28
    """Allows management and editing of roles."""

    MANAGE_WEBHOOKS = 1 << 29
    """Allows management and editing of webhooks."""

    MANAGE_GUILD_EXPRESSIONS = 1 << 30
    """Allows for editing and deleting emojis, stickers, \
    and soundboard sounds created by all users."""

    USE_APPLICATION_COMMANDS = 1 << 31
    """Allows members to use application commands, including slash commands \
    and context menu commands."""

    REQUEST_TO_SPEAK = 1 << 32
    """Allows for requesting to speak in stage channels."""

    MANAGE_EVENTS = 1 << 33
    """Allows for editing and deleting scheduled events created by all users."""

    MANAGE_THREADS = 1 << 34
    """Allows for deleting and archiving threads, \
    and viewing all private threads."""

    CREATE_PUBLIC_THREADS = 1 << 35
    """Allows for creating public and announcement threads."""

    CREATE_PRIVATE_THREADS = 1 << 36
    """Allows for creating private threads."""

    USE_EXTERNAL_STICKERS = 1 << 37
    """Allows the usage of custom stickers from other servers."""

    SEND_MESSAGES_IN_THREADS = 1 << 38
    """Allows for sending messages in threads."""

    USE_EMBEDDED_ACTIVITIES = 1 << 39
    """Allows for using Activities (applications with the EMBEDDED flag)."""

    MODERATE_MEMBERS = 1 << 40
    """Allows for timing out users to prevent them from sending or reacting \
    to messages in chat and threads, and from speaking \
    in voice and stage channels."""

    VIEW_CREATOR_MONETIZATION_ANALYTICS = 1 << 41
    """Allows for viewing role subscription insights."""

    USE_SOUNDBOARD = 1 << 42
    """Allows for using soundboard in a voice channel."""

    CREATE_GUILD_EXPRESSIONS = 1 << 43
    """Allows for creating emojis, stickers, and soundboard sounds, \
    and editing and deleting those created by the current user."""

    CREATE_EVENTS = 1 << 44
    """Allows for creating scheduled events, and editing and deleting \
    those created by the current user."""

    USE_EXTERNAL_SOUNDS = 1 << 45
    """Allows the usage of custom soundboard sounds from other servers."""

    SEND_VOICE_MESSAGES = 1 << 46
    """Allows sending voice messages."""

    SET_VOICE_CHANNEL_STATUS = 1 << 48
    """Allows setting voice channel status."""

    SEND_POLLS = 1 << 49
    """Allows sending polls."""

    USE_EXTERNAL_APPS = 1 << 50
    """Allows user-installed apps to send public responses. \
    When disabled, users will still be allowed to use their apps \
    but the responses will be ephemeral. \
    This only applies to apps not also installed to the server."""

    PIN_MESSAGES = 1 << 51
    """Allows pinning and unpinning messages."""

    BYPASS_SLOWMODE = 1 << 52
    """Allows bypassing slowmode restrictions."""


class RoleFlag(IntFlag):
    """[`Role`][zcord.models.Role] bitflags.

    [Official docs](https://docs.discord.com/developers/topics/permissions#role-object-role-flags)
    """

    NONE = 0

    IN_PROMPT = 1 << 0
    """Role can be selected by members in an onboarding prompt."""


class ApplicationFlag(IntFlag):
    """[`Application`][zcord.models.Applicationn] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/application#application-object-application-flags)
    """

    APPLICATION_AUTO_MODERATION_RULE_CREATE_BADGE = 1 << 6
    """Indicates if an app uses the Auto Moderation API."""

    GATEWAY_PRESENCE = 1 << 12
    """Intent required for bots in 100 or more servers \
    to receive [`PRESENCE_UPDATE`] events."""

    GATEWAY_PRESENCE_LIMITED = 1 << 13
    """Intent required for bots in under 100 servers \
    to receive [`PRESENCE_UPDATE`][] events, \
    found on the Bot page in your app's settings."""

    GATEWAY_GUILD_MEMBERS = 1 << 14
    """Intent required for bots in 100 or more servers \
    to receive member-related events like [`GUILD_MEMBER_ADD`][]."""

    GATEWAY_GUILD_MEMBERS_LIMITED = 1 << 15
    """Intent required for bots in under 100 servers \
    to receive member-related events like [`GUILD_MEMBER_ADD`][], \
    found on the Bot page in your app's settings."""

    VERIFICATION_PENDING_GUILD_LIMIT = 1 << 16
    """Indicates unusual growth of an app that prevents verification."""

    EMBEDDED = 1 << 17
    """Indicates if an app is embedded within the Discord client \
    (currently unavailable publicly)."""

    GATEWAY_MESSAGE_CONTENT = 1 << 18
    """Intent required for bots in 100 or more servers \
    to receive message content."""

    GATEWAY_MESSAGE_CONTENT_LIMITED = 1 << 19
    """Intent required for bots in under 100 servers \
    to receive message content, found on the Bot page in your app's settings."""

    APPLICATION_COMMAND_BADGE = 1 << 23
    """Indicates if an app has registered global application commands."""


class ChannelFlag(IntFlag):
    """[`Channel`][zcord.models.Channel] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/channel#channel-object-channel-flags)
    """

    PINNED = 1 << 1
    """This thread is pinned to the top of its parent `GUILD_FORUM` or \
    `GUILD_MEDIA` channel."""

    REQUIRE_TAG = 1 << 4
    """Whether a tag is required to be specified when creating a thread \
    in a `GUILD_FORUM` or a `GUILD_MEDIA` channel.
    Tags are specified in the `applied_tags` field."""

    HIDE_MEDIA_DOWNLOAD_OPTIONS = 1 << 15
    """When set hides the embedded media download options.
    Available only for media channels."""

    CHANNEL_OBFUSCATED = 1 << 17
    """This channel's metadata has been obfuscated because the current user \
    cannot view it.
    Only ever set on channels received over the Gateway
    The HTTP API never sets this flag."""

    IS_SPOILER_CHANNEL = 1 << 21
    """This channel is a Spoiler Channel i.e. users must opt in \
    to view its contents.
    Can be set on all textual guild channels and voice channels \
    (not `GUILD_STAGE`).
    Can only be set if channel's `nsfw` is [`False`][]."""


class SystemChannelFlag(IntFlag):
    """[`Guild`][zcord.models.Guild]'s system channel flags.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-object-system-channel-flags)
    """

    SUPPRESS_JOIN_NOTIFICATIONS = 1 << 0
    """Suppress member join notifications."""

    SUPPRESS_PREMIUM_SUBSCRIPTIONS = 1 << 1
    """Suppress server boost notifications."""

    SUPPRESS_GUILD_REMINDER_NOTIFICATIONS = 1 << 2
    """Suppress server setup tips."""

    SUPPRESS_JOIN_NOTIFICATION_REPLIES = 1 << 3
    """Hide member join sticker reply buttons."""

    SUPPRESS_ROLE_SUBSCRIPTION_PURCHASE_NOTIFICATIONS = 1 << 4
    """Suppress role subscription purchase and renewal notifications."""

    SUPPRESS_ROLE_SUBSCRIPTION_PURCHASE_NOTIFICATION_REPLIES = 1 << 5
    """Hide role subscription sticker reply buttons."""


class GuildMemberFlag(IntFlag):
    """[`GuildMember`][zcord.models.GuildMember] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/guild#guild-member-object-guild-member-flags)
    """

    DEFAULT = 0

    DID_REJOIN = 1 << 0
    """Member has left and rejoined the guild."""

    COMPLETED_ONBOARDING = 1 << 1
    """Member has completed onboarding."""

    BYPASSES_VERIFICATION = 1 << 2
    """Member is exempt from guild verification requirements."""

    STARTED_ONBOARDING = 1 << 3
    """Member has started onboarding."""

    IS_GUEST = 1 << 4
    """Member is a guest and can only access the voice channel \
    they were invited to."""

    STARTED_HOME_ACTIONS = 1 << 5
    """Member has started Server Guide new member actions."""

    COMPLETED_HOME_ACTIONS = 1 << 6
    """Member has completed Server Guide new member actions."""

    AUTOMOD_QUARANTINED_USERNAME = 1 << 7
    """Member's username, display name, or nickname is blocked by AutoMod."""

    DM_SETTINGS_UPSELL_ACKNOWLEDGED = 1 << 9
    """Member has dismissed the DM settings upsell."""

    AUTOMOD_QUARANTINED_GUILD_TAG = 1 << 10
    """Member's guild tag is blocked by AutoMod."""


class GuildInviteFlag(IntFlag):
    """[`Guild`][zcord.models.Guild] [`Invite`][] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/invite#invite-object-guild-invite-flags)
    """

    IS_GUEST_INVITE = 1 << 0
    """This invite is a guest invite for a voice channel."""


class LobbyMemberFlag(IntFlag):
    """[`LobbyMember`][zcord.models.LobbyMessage] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/lobby#lobby-member-object-lobby-member-flags)
    """

    CAN_LINK_LOBBY = 1 << 0
    """User can link a text channel to a lobby."""


class MessageFlag(IntFlag):
    """[`Message`][zcord.models.Message] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/message#message-object-message-flags)
    """

    CROSSPOSTED = 1 << 0
    """this message has been published to subscribed channels \
    (via Channel Following)."""

    IS_CROSSPOST = 1 << 1
    """This message originated from a message in another channel \
    (via Channel Following)."""

    SUPPRESS_EMBEDS = 1 << 2
    """Do not include any embeds when serializing this message."""

    SOURCE_MESSAGE_DELETED = 1 << 3
    """The source message for this crosspost has been deleted \
    (via Channel Following)."""

    URGENT = 1 << 4
    """This message came from the urgent message system."""

    HAS_THREAD = 1 << 5
    """This message has an associated thread, \
    with the same id as the message."""

    EPHEMERAL = 1 << 6
    """This message is only visible to the user \
    who invoked the [`Interaction`][]."""

    LOADING = 1 << 7
    """This message is an [`InteractionResponse`][] \
    and the bot is "thinking"."""

    FAILED_TO_MENTION_SOME_ROLES_IN_THREAD = 1 << 8
    """This message failed to mention some roles and \
    add their members to the thread."""

    SUPPRESS_NOTIFICATIONS = 1 << 12
    """This message will not trigger push and desktop notifications."""

    IS_VOICE_MESSAGE = 1 << 13
    """This message is a voice message."""

    HAS_SNAPSHOT = 1 << 14
    """This message has a snapshot (via Message Forwarding)."""

    IS_COMPONENTS_V2 = 1 << 15
    """Allows you to create fully component-driven messages."""


class EmbedFlag(IntFlag):
    """[`Embed`][zcord.models.Embed] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-flags)
    """

    CONTAINS_EXPLICIT_CONTENT = 1 << 4
    """This embed's media was flagged as explicit \
    by Discord's content scanning."""

    IS_CONTENT_INVENTORY_ENTRY = 1 << 5
    """This embed is a fallback for a reply to an activity card."""

    CONTAINS_GORE_CONTENT = 1 << 6
    """This embed's media was flagged as gore by Discord's content scanning."""

    CONTAINS_SELF_HARM_CONTENT = 1 << 7
    """This embed's media was flagged as self-harm \
    by Discord's content scanning."""


class EmbedMediaFlag(IntFlag):
    """[`Embed`][zcord.models.Embed] media bitflags.

    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-media-flags)
    """

    IS_ANIMATED = 1 << 5
    """This image is animated."""


class AttachmentFlag(IntFlag):
    """[`Attachment`][] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/message#attachment-object-attachment-flags)
    """

    IS_CLIP = 1 << 0
    """This attachment is a Clip from a stream."""

    IS_THUMBNAIL = 1 << 1
    """This attachment is the thumbnail of a thread in a media channel, \
    displayed in the grid but not on the message."""

    IS_SPOILER = 1 << 3
    """This attachment was marked as a spoiler and is blurred until clicked."""

    CONTAINS_EXPLICIT_CONTENT = 1 << 4
    """This attachment was flagged as explicit by Discord's content scanning."""

    IS_ANIMATED = 1 << 5
    """This attachment is an animated image."""

    CONTAINS_GORE_CONTENT = 1 << 6
    """This attachment was flagged as gore by Discord's content scanning."""

    CONTAINS_SELF_HARM_CONTENT = 1 << 7
    """This attachment was flagged as self-harm \
    by Discord's content scanning."""


class SkuFlag(IntFlag):
    """[`Sku`][zcord.models.Sku] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/sku#sku-object-sku-flags)
    """

    AVAILABLE = 1 << 2
    """SKU is available for purchase."""

    GUILD_SUBSCRIPTION = 1 << 7
    """Recurring SKU that can be purchased by a user \
    and applied to a single server.
    Grants access to every user in that server."""

    USER_SUBSCRIPTION = 1 << 8
    """Recurring SKU purchased by a user for themselves.
    Grants access to the purchasing user in every server."""


class UserFlag(IntFlag):
    """[`User`][] bitflags.

    [Official docs](https://docs.discord.com/developers/resources/user#user-object-user-flags)
    """

    STAFF = 1 << 0
    """Discord Employee."""

    PARTNER = 1 << 1
    """Partnered Server Owner."""

    HYPESQUAD = 1 << 2
    """HypeSquad Events Member."""

    BUG_HUNTER_LEVEL_1 = 1 << 3
    """Bug Hunter Level 1."""

    HYPESQUAD_ONLINE_HOUSE_1 = 1 << 6
    """House Bravery Member."""

    HYPESQUAD_ONLINE_HOUSE_2 = 1 << 7
    """House Brilliance Member."""

    HYPESQUAD_ONLINE_HOUSE_3 = 1 << 8
    """House Balance Member."""

    PREMIUM_EARLY_SUPPORTER = 1 << 9
    """Early Nitro Supporter."""

    TEAM_PSEUDO_USER = 1 << 10
    """User is a team."""

    BUG_HUNTER_LEVEL_2 = 1 << 14
    """Bug Hunter Level 2."""

    VERIFIED_BOT = 1 << 16
    """Verified Bot."""

    VERIFIED_DEVELOPER = 1 << 17
    """Early Verified Bot Developer."""

    CERTIFIED_MODERATOR = 1 << 18
    """Moderator Programs Alumni."""

    BOT_HTTP_INTERACTIONS = 1 << 19
    """Bot uses only HTTP interactions \
    and is shown in the online member list."""


class Intent(IntFlag):
    """Gateway intent bitflags.

    [Official docs](https://docs.discord.com/developers/events/gateway#list-of-intents)
    """

    GUILDS = 1 << 0
    """Associated Gateway events:
    - GUILD_CREATE
    - GUILD_UPDATE
    - GUILD_DELETE
    - GUILD_ROLE_CREATE
    - GUILD_ROLE_UPDATE
    - GUILD_ROLE_DELETE
    - CHANNEL_CREATE
    - CHANNEL_UPDATE
    - CHANNEL_DELETE
    - CHANNEL_PINS_UPDATE
    - THREAD_CREATE
    - THREAD_UPDATE
    - THREAD_DELETE
    - THREAD_LIST_SYNC
    - THREAD_MEMBER_UPDATE
    - THREAD_MEMBERS_UPDATE
    - STAGE_INSTANCE_CREATE
    - STAGE_INSTANCE_UPDATE
    - STAGE_INSTANCE_DELETE
    - VOICE_CHANNEL_STATUS_UPDATE
    - VOICE_CHANNEL_START_TIME_UPDATE
    """

    GUILD_MEMBERS = 1 << 1
    """Associated Gateway events:
    - GUILD_MEMBER_ADD
    - GUILD_MEMBER_UPDATE
    - GUILD_MEMBER_REMOVE
    - THREAD_MEMBERS_UPDATE
    """

    GUILD_MODERATION = 1 << 2
    """Associated Gateway events:
    - GUILD_AUDIT_LOG_ENTRY_CREATE
    - GUILD_BAN_ADD
    - GUILD_BAN_REMOVE
    """

    GUILD_EXPRESSIONS = 1 << 3
    """Associated Gateway events:
    - GUILD_EMOJIS_UPDATE
    - GUILD_STICKERS_UPDATE
    - GUILD_SOUNDBOARD_SOUND_CREATE
    - GUILD_SOUNDBOARD_SOUND_UPDATE
    - GUILD_SOUNDBOARD_SOUND_DELETE
    - GUILD_SOUNDBOARD_SOUNDS_UPDATE
    """

    GUILD_INTEGRATIONS = 1 << 4
    """Associated Gateway events:
    - GUILD_INTEGRATIONS_UPDATE
    - INTEGRATION_CREATE
    - INTEGRATION_UPDATE
    - INTEGRATION_DELETE
    """

    GUILD_WEBHOOKS = 1 << 5
    """Associated Gateway events:
    - WEBHOOKS_UPDATE
    """

    GUILD_INVITES = 1 << 6
    """Associated Gateway events:
    - INVITE_CREATE
    - INVITE_DELETE
    """

    GUILD_VOICE_STATES = 1 << 7
    """Associated Gateway events:
    - VOICE_CHANNEL_EFFECT_SEND
    - VOICE_STATE_UPDATE
    """

    GUILD_PRESENCES = 1 << 8
    """Associated Gateway events:
    - PRESENCE_UPDATE
    """

    GUILD_MESSAGES = 1 << 9
    """Associated Gateway events:
    - MESSAGE_CREATE
    - MESSAGE_UPDATE
    - MESSAGE_DELETE
    - MESSAGE_DELETE_BULK
    """

    GUILD_MESSAGE_REACTIONS = 1 << 10
    """Associated Gateway events:
    - MESSAGE_REACTION_ADD
    - MESSAGE_REACTION_REMOVE
    - MESSAGE_REACTION_REMOVE_ALL
    - MESSAGE_REACTION_REMOVE_EMOJI
    """

    GUILD_MESSAGE_TYPING = 1 << 11
    """Associated Gateway events:
    - TYPING_START
    """

    DIRECT_MESSAGES = 1 << 12
    """Associated Gateway events:
    - MESSAGE_CREATE
    - MESSAGE_UPDATE
    - MESSAGE_DELETE
    - CHANNEL_PINS_UPDATE
    """

    DIRECT_MESSAGE_REACTIONS = 1 << 13
    """Associated Gateway events:
    - MESSAGE_REACTION_ADD
    - MESSAGE_REACTION_REMOVE
    - MESSAGE_REACTION_REMOVE_ALL
    - MESSAGE_REACTION_REMOVE_EMOJI
    """

    DIRECT_MESSAGE_TYPING = 1 << 14
    """Associated Gateway events:
    - TYPING_START
    """

    MESSAGE_CONTENT = 1 << 15

    GUILD_SCHEDULED_EVENTS = 1 << 16
    """Associated Gateway events:
    - GUILD_SCHEDULED_EVENT_CREATE
    - GUILD_SCHEDULED_EVENT_UPDATE
    - GUILD_SCHEDULED_EVENT_DELETE
    - GUILD_SCHEDULED_EVENT_USER_ADD
    - GUILD_SCHEDULED_EVENT_USER_REMOVE
    """

    AUTO_MODERATION_CONFIGURATION = 1 << 20
    """Associated Gateway events:
    - AUTO_MODERATION_RULE_CREATE
    - AUTO_MODERATION_RULE_UPDATE
    - AUTO_MODERATION_RULE_DELETE
    """

    AUTO_MODERATION_EXECUTION = 1 << 21
    """Associated Gateway events:
    - AUTO_MODERATION_ACTION_EXECUTION
    """

    GUILD_MESSAGE_POLLS = 1 << 24
    """Associated Gateway events:
    - MESSAGE_POLL_VOTE_ADD
    - MESSAGE_POLL_VOTE_REMOVE
    """

    DIRECT_MESSAGE_POLLS = 1 << 25
    """Associated Gateway events:
    - MESSAGE_POLL_VOTE_ADD
    - MESSAGE_POLL_VOTE_REMOVE
    """
