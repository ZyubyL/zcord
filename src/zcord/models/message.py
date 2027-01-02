"""https://docs.discord.com/developers/resources/message"""

import dataclasses
from dataclasses import dataclass
from datetime import datetime
from typing import Any, ClassVar, override

from zcord import bitfields, enums
from zcord._color import Color
from zcord.missing import MISSING
from zcord.models.application import Application
from zcord.models.base import Model, Payload
from zcord.models.channel import Channel
from zcord.models.emoji import Emoji
from zcord.models.poll import Poll
from zcord.models.sticker import Sticker, StickerItem
from zcord.models.user import User
from zcord.snowflake import Snowflake


@dataclass(kw_only=True)
class SearchHas:
    """`has` type for [search guild messages endpoint](https://docs.discord.com/developers/resources/message#search-guild-messages)"""

    # TODO: Add examples

    image: bool | MISSING = MISSING
    """Whether to return messages that have an image."""

    sound: bool | MISSING = MISSING
    """Whether to return messages that have a sound attachment."""

    video: bool | MISSING = MISSING
    """Whether to return messages that have a video."""

    file: bool | MISSING = MISSING
    """Whether to return messages that have an attachment."""

    sticker: bool | MISSING = MISSING
    """Whether to return messages that have a sent sticker."""

    embed: bool | MISSING = MISSING
    """Whether to return messages that have an embed."""

    link: bool | MISSING = MISSING
    """Whether to return messages that have a link."""

    poll: bool | MISSING = MISSING
    """Whether to return messages that have a poll."""

    snapshot: bool | MISSING = MISSING
    """Whether to return messages that have a forwarded message."""

    def to_params(self) -> list[str]:
        return [
            ("-" if not value else "") + field.name
            for field in dataclasses.fields(self)
            if (value := getattr(self, field.name)) is not MISSING
        ]


@dataclass(kw_only=True)
class SearchAuthor:
    """`author_type` for [search guild messages endpoint](https://docs.discord.com/developers/resources/message#search-guild-messages)"""

    # TODO: Add examples

    user: bool | MISSING = MISSING
    """Whether to return messages sent by user accounts."""

    bot: bool | MISSING = MISSING
    """Whether to return messages sent by bot accounts."""

    webhook: bool | MISSING = MISSING
    """Whether to return messages sent by webhooks."""

    def to_params(self) -> list[str]:
        return [
            ("-" if not value else "") + field.name
            for field in dataclasses.fields(self)
            if (value := getattr(self, field.name)) is not MISSING
        ]


@dataclass(frozen=True, slots=True, kw_only=True)
class SharedClientTheme(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#shared-client-theme-object-shared-client-theme-object-structure)
    """

    colors: tuple[Color, ...]
    """The hexadecimal-encoded colors of the theme."""

    gradient_angle: int
    """The direction of the theme's colors."""

    base_mix: int
    """The intensity of the theme's colors."""

    base_theme: enums.BaseThemeType
    """The mode of the theme."""

    _transforms: ClassVar = {
        "base_theme": enums.BaseThemeType,
        "colors": Color.from_hex,
    }

    @override
    def _check_after(self, payload: Payload) -> Payload:
        payload["colors"] = [
            color.as_hex.removeprefix("#") for color in self.colors
        ]
        return payload


@dataclass(frozen=True, slots=True, kw_only=True)
class RoleSubscriptionData(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#role-subscription-data-object-role-subscription-data-object-structure)
    """

    role_subscription_listing_id: Snowflake
    """The ID of the sku and listing that the user is subscribed to."""

    tier_name: str
    """the name of the tier that the user is subscribed to."""

    total_months_subscribed: int
    """The cumulative number of months that the user has been subscribed for."""

    is_renewal: bool
    """Whether this notification is for a renewal rather than a new purchase."""

    _transforms: ClassVar = {
        "role_subscription_listing_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ChannelMention(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#channel-mention-object-channel-mention-structure)
    """

    id: Snowflake
    """ID of the channel."""

    guild_id: Snowflake
    """ID of the guild containing the channel."""

    type: enums.ChannelType
    """The type of channel."""

    name: str
    """The name of the channel."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "guild_id": Snowflake,
        "type": enums.ChannelType,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Attachment(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#attachment-object-attachment-structure)
    """

    id: Snowflake
    """Attachment ID."""

    filename: str
    """Name of file attached."""

    title: str | MISSING = MISSING
    """The title of the file."""

    description: str | MISSING = MISSING
    """Description (alt text) for the file."""

    content_type: str | MISSING = MISSING
    """The attachment's media type."""

    size: int
    """Size of file in bytes."""

    url: str
    """Source URL of file."""

    proxy_url: str
    """A proxied URL of file."""

    height: int | None | MISSING = MISSING
    """Height of file (if image or video)."""

    width: int | None | MISSING = MISSING
    """Width of file (if image or video)."""

    placeholder: str | MISSING = MISSING
    """Thumbhash placeholder (if image or video)."""

    placeholder_version: int | MISSING = MISSING
    """Version of the placeholder (if image or video)."""

    ephemeral: bool | MISSING = MISSING
    """Whether this attachment is ephemeral."""

    duration_secs: float | MISSING = MISSING
    """The duration of the audio or video file."""

    waveform: str | MISSING = MISSING
    """base64 encoded bytearray representing a sampled waveform \
    (currently for voice messages)."""

    flags: bitfields.AttachmentFlag | MISSING = MISSING
    """Attachment flags combined as a bitfield."""

    clip_participants: tuple[User, ...] | MISSING = MISSING
    """For Clips, array of users who were in the stream."""

    clip_created_at: datetime | MISSING = MISSING
    """For Clips, when the clip was created."""

    application: Application | None | MISSING = MISSING
    """For Clips, the application in the stream, if recognized."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "flags": bitfields.AttachmentFlag,
        "clip_participants": User,
        "clip_created_at": datetime.fromisoformat,
        "application": Application,
    }


def _load_attachment_id(value: Any) -> Snowflake | int:
    if isinstance(value, int):
        return value
    return Snowflake(value)


@dataclass(frozen=True, slots=True, kw_only=True)
class AttachmentRequest(Model):
    """Metadata for an attachment in a create/edit request.

    [Official docs](https://docs.discord.com/developers/resources/message#attachment-object-attachment-request-structure)
    """

    id: Snowflake | int
    """Attachment id, or `files[n]` index for a new upload."""

    filename: str | MISSING = MISSING
    """Name of file attached."""

    title: str | MISSING = MISSING
    """The title of the file."""

    description: str | MISSING = MISSING
    """Description (alt text) for the file (max 1024 characters)."""

    duration_secs: float | MISSING = MISSING
    """Duration of the audio or video file."""

    waveform: str | MISSING = MISSING
    """Base64 encoded bytearray representing a sampled waveform."""

    is_spoiler: bool | MISSING = MISSING
    """Whether this attachment is a spoiler."""

    _transforms: ClassVar = {
        "id": _load_attachment_id,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class EmbedField(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-field-structure)
    """

    name: str
    """Name of the field."""

    value: str
    """Value of the field."""

    inline: bool | MISSING = MISSING
    """Whether or not this field should display inline."""


@dataclass(frozen=True, slots=True, kw_only=True)
class EmbedFooter(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-footer-structure)
    """

    text: str
    """Footer text."""

    icon_url: str | MISSING = MISSING
    """URL of footer icon."""

    proxy_icon_url: str | MISSING = MISSING
    """A proxied URL of footer icon."""


@dataclass(frozen=True, slots=True, kw_only=True)
class EmbedAuthor(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-author-structure)
    """

    name: str
    """Name of author."""

    url: str | MISSING = MISSING
    """URL of author."""

    icon_url: str | MISSING = MISSING
    """URL of author icon."""

    proxy_icon_url: str | MISSING = MISSING
    """A proxied URL of author icon."""


@dataclass(frozen=True, slots=True, kw_only=True)
class EmbedProvider(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-provider-structure)
    """

    name: str | MISSING = MISSING
    """Name of provider."""

    url: str | MISSING = MISSING
    """URL of provider."""


@dataclass(frozen=True, slots=True, kw_only=True)
class EmbedImage(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-image-structure)
    """

    url: str
    """source URL of image."""

    proxy_url: str | MISSING = MISSING
    """A proxied URL of the image."""

    height: int | MISSING = MISSING
    """Height of image."""

    width: int | MISSING = MISSING
    """Width of image."""

    content_type: str | MISSING = MISSING
    """the image's media type."""

    placeholder: str | MISSING = MISSING
    """Thumbhash placeholder of the image."""

    placeholder_version: int | MISSING = MISSING
    """Version of the placeholder."""

    description: str | MISSING = MISSING
    """Description (alt text) for the image."""

    flags: bitfields.EmbedMediaFlag | MISSING = MISSING
    """Embed media flags combined as a bitfield."""

    _transforms: ClassVar = {
        "flags": bitfields.EmbedMediaFlag,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class EmbedAudio(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-audio-structure)
    """

    url: str | MISSING = MISSING
    """Source URL of audio."""

    proxy_url: str | MISSING = MISSING
    """A proxied URL of the audio."""

    content_type: str | MISSING = MISSING
    """The audio's media type."""

    description: str | MISSING = MISSING
    """Description of the audio."""


@dataclass(frozen=True, slots=True, kw_only=True)
class EmbedVideo(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-video-structure)
    """

    url: str | MISSING = MISSING
    """Source URL of video."""

    proxy_url: str | MISSING = MISSING
    """A proxied URL of the video."""

    height: int | MISSING = MISSING
    """Height of video."""

    width: int | MISSING = MISSING
    """Width of video."""

    content_type: str | MISSING = MISSING
    """the video's media type."""

    placeholder: str | MISSING = MISSING
    """Thumbhash placeholder of the video."""

    placeholder_version: int | MISSING = MISSING
    """Version of the placeholder."""

    description: str | MISSING = MISSING
    """Description (alt text) for the video."""

    flags: bitfields.EmbedMediaFlag | MISSING = MISSING
    """Embed media flags combined as a bitfield."""

    _transforms: ClassVar = {
        "flags": bitfields.EmbedMediaFlag,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Embed(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#embed-object-embed-structure)
    """

    title: str | MISSING = MISSING
    """Title of embed."""

    type: enums.EmbedType | MISSING = MISSING
    """Type of embed (always "rich" for webhook embeds)."""

    description: str | MISSING = MISSING
    """Description of embed."""

    url: str | MISSING = MISSING
    """URL of embed."""

    timestamp: datetime | MISSING = MISSING
    """Timestamp of embed content."""

    color: Color | MISSING = MISSING
    """Color code of the embed."""

    footer: EmbedFooter | MISSING = MISSING
    """Footer information."""

    image: EmbedImage | MISSING = MISSING
    """Image information."""

    thumbnail: EmbedImage | MISSING = MISSING
    """Thumbnail information."""

    video: EmbedVideo | MISSING = MISSING
    """Video information."""

    audio: EmbedAudio | MISSING = MISSING
    """Audio information."""

    provider: EmbedProvider | MISSING = MISSING
    """Provider information."""

    author: EmbedAuthor | MISSING = MISSING
    """Author information."""

    # TODO: PollResultEmbedField
    # https://docs.discord.com/developers/resources/message#embed-fields-by-embed-type-poll-result-embed-fields
    fields: tuple[EmbedField, ...] | MISSING = MISSING
    """Fields information."""

    # components: tuple[Component, ...] | MISSING = MISSING
    components: Any = MISSING
    """Components that make up the embed, \
    only present on components type embeds."""

    flags: bitfields.EmbedFlag | MISSING = MISSING
    """Embed flags combined as a bitfield."""

    _transforms: ClassVar = {
        "type": enums.EmbedType,
        "timestamp": datetime,
        "footer": EmbedFooter,
        "image": EmbedImage,
        "thumbnail": EmbedImage,
        "video": EmbedVideo,
        "audio": EmbedAudio,
        "provider": EmbedProvider,
        "author": EmbedAuthor,
        "fields": EmbedField,
        # "components": Component,
        "flags": bitfields.EmbedFlag,
        "color": Color,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class ReactionCountDetails(Model):
    """The reaction count details object contains a breakdown of normal \
    and super reaction counts for the associated emoji.

    [Official docs](https://docs.discord.com/developers/resources/message#reaction-count-details-object-reaction-count-details-structure)
    """

    burst: int
    """Count of super reactions."""

    normal: int
    """Count of normal reactions."""


@dataclass(frozen=True, slots=True, kw_only=True)
class Reaction(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#reaction-object-reaction-structure)
    """

    count: int
    """Total number of times this emoji has been used to react \
    (including super reacts)."""

    count_details: ReactionCountDetails
    """Reaction count details object."""

    me: bool
    """Whether the current user reacted using this emoji."""

    me_burst: bool
    """Whether the current user super-reacted using this emoji."""

    emoji: Emoji
    """Emoji information."""

    burst_colors: tuple[Color, ...]
    """Colors used for super reaction."""

    _transforms: ClassVar = {
        "count_details": ReactionCountDetails,
        "emoji": Emoji,
        "burst_colors": Color,
    }

    @override
    def _check_after(self, payload: Payload) -> Payload:
        payload["burst_colors"] = [c.as_hex.lower() for c in self.burst_colors]
        return payload


@dataclass(frozen=True, slots=True, kw_only=True)
class AllowedMentions(Model):
    """Controls mentions in a message.

    [Official docs](https://docs.discord.com/developers/resources/message#allowed-mentions-object)
    """

    parse: tuple[enums.AllowedMentionType, ...] | MISSING = MISSING
    """Allowed mention types to parse from content."""

    roles: tuple[Snowflake, ...] | MISSING = MISSING
    """Role IDs to mention (max 100)."""

    users: tuple[Snowflake, ...] | MISSING = MISSING
    """User IDs to mention (max 100)."""

    replied_user: bool | MISSING = MISSING
    """For replies, whether to mention the author of the replied message."""

    _transforms: ClassVar = {
        "parse": enums.AllowedMentionType,
        "roles": Snowflake,
        "users": Snowflake,
    }

    @override
    def _check_after(self, payload: Payload) -> Payload:
        if "parse" in payload and ("roles" in payload or "users" in payload):
            raise ValueError(
                "'parse' is mutually exclusive with 'roles' and 'users'"
            )
        for key in ("roles", "users"):
            if key in payload and len(payload[key]) > 100:
                raise ValueError(f"'{key}' can contain at most 100 IDs")
        return payload


@dataclass(frozen=True, slots=True, kw_only=True)
class MessageReference(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#message-reference-structure)
    """

    type: enums.MessageReferenceType | MISSING = MISSING
    """Type of reference."""

    message_id: Snowflake | MISSING = MISSING
    """ID of the originating message."""

    channel_id: Snowflake | MISSING = MISSING
    """ID of the originating message's channel."""

    guild_id: Snowflake | MISSING = MISSING
    """ID of the originating message's guild."""

    fail_if_not_exists: bool | MISSING = MISSING
    """When sending, whether to error if the referenced message doesn't exist \
    instead of sending as a normal (non-reply) message."""

    _transforms: ClassVar = {
        "type": enums.MessageReferenceType,
        "message_id": Snowflake,
        "channel_id": Snowflake,
        "guild_id": Snowflake,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class MessageCall(Model):
    """Information about the call in a private channel.

    [Official docs](https://docs.discord.com/developers/resources/message#message-call-object-message-call-object-structure)
    """

    participants: tuple[Snowflake, ...]
    """Tuple of user object ids that participated in the call."""

    ended_timestamp: datetime | None | MISSING = MISSING
    """Time when call ended."""

    _transforms: ClassVar = {
        "participants": Snowflake,
        "ended_timestamp": datetime.fromisoformat,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class InteractionMetadata(Model):
    """Metadata about the interaction, including the source of the interaction \
    and relevant server and user IDs.

    [Official docs](https://docs.discord.com/developers/resources/message#message-interaction-metadata-object)
    """

    id: Snowflake
    """ID of the interaction."""

    type: enums.InteractionType
    """Type of interaction."""

    user: User
    """User who triggered the interaction."""

    authorizing_integration_owners: dict[enums.ApplicationIntegrationType, Any]
    """IDs for installation context(s) related to an interaction."""

    original_response_message_id: Snowflake | MISSING = MISSING
    """ID of the original response message, \
    present only on follow-up messages."""

    target_user: User | MISSING = MISSING
    """The user the command was run on, \
    present only on user command interactions."""

    target_message_id: Snowflake | MISSING = MISSING
    """The ID of the message the command was run on, \
    present only on message command interactions.
    The original response message will also have `message_reference` and \
    `referenced_message` pointing to this message."""

    interacted_message_id: Snowflake | MISSING = MISSING
    """ID of the message that contained the interactive component."""

    triggering_interaction_metadata: InteractionMetadata | MISSING = MISSING
    """Metadata for the interaction that was used to open the modal."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "type": enums.InteractionType,
        "user": User,
        "original_response_message_id": Snowflake,
        "target_user": User,
        "target_message_id": Snowflake,
        "interacted_message_id": Snowflake,
    }


InteractionMetadata._transforms["triggering_interaction_metadata"] = (
    InteractionMetadata
)


@dataclass(frozen=True, slots=True, kw_only=True)
class MessageActivity(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#message-object-message-activity-structure)
    """

    type: enums.MessageActivityType
    """Type of message activity."""

    party_id: str | MISSING = MISSING
    """party_id from a Rich Presence event."""

    _transforms: ClassVar = {
        "type": enums.MessageActivityType,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Message(Model):
    """Represents a message sent in a channel within Discord.

    [Official docs](https://docs.discord.com/developers/resources/message#message-object-message-structure)
    """

    id: Snowflake
    """ID of the message."""

    channel_id: Snowflake
    """ID of the channel the message was sent in."""

    author: User
    """The author of this message."""

    content: str
    """Contents of the message."""

    timestamp: datetime
    """When this message was sent."""

    edited_timestamp: datetime | None = None
    """When this message was edited."""

    tts: bool
    """Whether this was a TTS message."""

    mention_everyone: bool
    """Whether this message mentions everyone."""

    mentions: tuple[User, ...]
    """Users specifically mentioned in the message."""

    mention_roles: tuple[Snowflake, ...]
    """Roles specifically mentioned in this message."""

    mention_channels: tuple[ChannelMention, ...] | MISSING = MISSING
    """Channels specifically mentioned in this message."""

    attachments: tuple[Attachment, ...]
    """Any attached files that are not referenced in embeds or components."""

    embeds: tuple[Embed, ...]
    """Any embedded content."""

    reactions: tuple[Reaction, ...] | MISSING = MISSING
    """Reactions to the message."""

    nonce: int | str | MISSING = MISSING
    """Used for validating a message was sent."""

    pinned: bool
    """Whether this message is pinned."""

    webhook_id: Snowflake | MISSING = MISSING
    """If the message is generated by a webhook, this is the webhook's ID."""

    type: enums.MessageType
    """Type of message."""

    activity: MessageActivity | MISSING = MISSING
    """Sent with Rich Presence-related chat embeds."""

    application: Application | MISSING = MISSING
    """Sent with Rich Presence-related chat embeds."""

    application_id: Snowflake | MISSING = MISSING
    """If the message is an [`Interaction`][] or application-owned webhook, \
    this is the ID of the application."""

    flags: bitfields.MessageFlag | MISSING = MISSING
    """Message flags combined as a bitfield."""

    message_reference: MessageReference | MISSING = MISSING
    """Data showing the source of a crosspost, channel follow add, \
    pin, or reply message."""

    message_snapshots: tuple[MessageSnapshot, ...] | MISSING = MISSING
    """The message associated with the `message_reference`."""

    referenced_message: Message | None | MISSING = MISSING
    """The message associated with the `message_reference`."""

    interaction_metadata: InteractionMetadata | MISSING = MISSING
    """Sent if the message is sent as a result of an interaction."""

    # WARN: deprecated in favor of interaction_metadata
    # interaction: MessageInteraction | MISSING = MISSING
    interaction: Any = MISSING
    """Sent if the message is a response to an interaction."""

    thread: Channel | MISSING = MISSING
    """The thread that was started from this message, \
    includes thread member object."""

    # components: tuple[MessageComponent, ...] | MISSING = MISSING
    components: Any = MISSING
    """Sent if the message contains components like buttons, \
    action rows, or other interactive components."""

    sticker_items: tuple[StickerItem, ...] | MISSING = MISSING
    """Sent if the message contains stickers."""

    # WARN: deprecated in favor of sticker_items
    stickers: tuple[Sticker, ...] | MISSING = MISSING
    """The stickers sent with the message."""

    position: int | MISSING = MISSING
    """A generally increasing integer that represents the approximate position \
    of the message in a thread, it can be used to estimate \
    the relative position of the message in a thread in company with \
    `total_message_sent` on parent thread."""

    role_subscription_data: RoleSubscriptionData | MISSING = MISSING
    """Data of the role subscription purchase or renewal that prompted \
    this `ROLE_SUBSCRIPTION_PURCHASE` message."""

    # resolved: ResolvedData | MISSING = MISSING
    resolved: Any = MISSING
    """Data for users, members, channels, and roles referenced in this message.
    """

    poll: Poll | MISSING = MISSING
    """A poll."""

    call: MessageCall | MISSING = MISSING
    """The call associated with the message."""

    shared_client_theme: SharedClientTheme | MISSING = MISSING
    """The custom client-side theme shared via the message."""

    actor: User | MISSING = MISSING
    """The user who triggered this message if not the author, \
    e.g. the user who added the bot for a bot join message."""

    _transforms: ClassVar = {
        "id": Snowflake,
        "channel_id": Snowflake,
        "author": User,
        "timestamp": datetime.fromisoformat,
        "edited_timestamp": datetime.fromisoformat,
        "mentions": User,
        "mention_roles": Snowflake,
        "mention_channels": ChannelMention,
        "attachments": Attachment,
        "embeds": Embed,
        "reactions": Reaction,
        "webhook_id": Snowflake,
        "type": enums.MessageType,
        "activity": MessageActivity,
        "application": Application,
        "application_id": Snowflake,
        "flags": bitfields.MessageFlag,
        "message_reference": MessageReference,
        "interaction_metadata": InteractionMetadata,
        # WARN: deprecated in favor of interaction_metadata
        # "interaction": MessageInteraction,
        "thread": Channel,
        # "components": MessageComponent,
        "sticker_items": StickerItem,
        # WARN: deprecated in favor of sticker_items
        "stickers": Sticker,
        "role_subscription_data": RoleSubscriptionData,
        # "resolved": ResolvedData,
        "poll": Poll,
        "call": MessageCall,
        "shared_client_theme": SharedClientTheme,
        "actor": User,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class MessagePin(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#message-pin-object-message-pin-object-structure)
    """

    pinned_at: datetime
    """The time the message was pinned."""

    message: Message
    """The pinned message."""

    _transforms: ClassVar = {
        "pinned_at": datetime.fromisoformat,
        "message": Message,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class MessageSnapshot(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/message#message-snapshot-structure)
    """

    message: Message
    """Minimal subset of fields in the forwarded message."""

    _transforms: ClassVar = {
        "message": Message,
    }


Message._transforms["referenced_message"] = Message
Message._transforms["message_snapshots"] = MessageSnapshot
