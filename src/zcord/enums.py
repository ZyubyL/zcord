"""Collection of Discord enum types."""

from enum import IntEnum, StrEnum


class PremiumType(IntEnum):
    """Nitro subscription level of a user."""

    NONE = 0
    """No Nitro."""

    NITRO_CLASSIC = 1
    """Nitro Classic."""

    NITRO = 2
    """Nitro."""

    NITRO_BASIC = 3
    """Nitro Basic."""


class GatewayOpcode(IntEnum):
    """Gateway opcode sent/receive by Discord to denote the payload type.

    https://docs.discord.com/developers/topics/opcodes-and-status-codes#gateway-gateway-opcodes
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

    https://docs.discord.com/developers/topics/opcodes-and-status-codes#gateway-gateway-close-event-codes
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

    https://docs.discord.com/developers/topics/opcodes-and-status-codes#voice-voice-opcodes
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

    https://docs.discord.com/developers/topics/opcodes-and-status-codes#voice-voice-close-event-codes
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
    https://docs.discord.com/developers/topics/opcodes-and-status-codes#rpc-rpc-error-codes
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
    https://docs.discord.com/developers/topics/opcodes-and-status-codes#rpc-rpc-close-event-codes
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
    """[`DynamicField`][] type that determines its value format.

    https://docs.discord.com/developers/resources/application-identity-profile#dynamic-field-object-dynamic-field-types
    """

    STRING = 1
    """A text value."""

    NUMBER = 2
    """A numeric value."""

    MEDIA = 3
    """A media object (image URL)."""


class ApplicationRoleConnectionMetadataType(IntEnum):
    """
    https://docs.discord.com/developers/resources/application-role-connection-metadata#application-role-connection-metadata-object-application-role-connection-metadata-type
    """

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
    https://docs.discord.com/developers/resources/application#application-object-application-integration-types
    """

    GUILD_INSTALL = 0
    """App is installable to servers."""

    USER_INSTALL = 1
    """App is installable to users."""


class ApplicationEventWebhookStatus(IntEnum):
    """
    https://docs.discord.com/developers/resources/application#application-object-application-event-webhook-status
    """

    DISABLED = 1
    """Webhook events are disabled by developer."""

    ENABLED = 2
    """Webhook events are enabled by developer."""

    DISABLED_BY_DISCORD = 3
    """Webhook events are disabled by Discord, usually due to inactivity."""


class ActivityLocationKind(StrEnum):
    """
    https://docs.discord.com/developers/resources/application#get-application-activity-instance-activity-location-kind-enum
    """

    GUILD_CHANNEL = "gc"
    """Location is a Guild Channel."""

    PRIVATE_CHANNEL = "pc"
    """Location is a Private Channel, such as a DM or GDM."""
