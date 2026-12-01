from enum import IntEnum


class EntryPointCommandHandlerType(IntEnum):
    APP_HANDLER = 1
    """The app handles the interaction using an interaction token."""

    DISCORD_LAUNCH_ACTIVITY = 2
    """Discord handles the interaction by launching an Activity \
    and sending a follow-up message without coordinating with the app."""


class ApplicationCommandType(IntEnum):
    CHAT_INPUT = 1
    """Slash commands; \
    a text-based command that shows up when a user types `/`."""

    USER = 2
    """A UI-based command that shows up when you right click \
    or tap on a user."""

    MESSAGE = 3
    """A UI-based command that shows up when you right click \
    or tap on a message."""

    PRIMARY_ENTRY_POINT = 4
    """A UI-based command that represents the primary way \
    to invoke an app's Activity"""


class ApplicationCommandOptionType(IntEnum):
    SUB_COMMAND = 1

    SUB_COMMAND_GROUP = 2

    STRING = 3

    INTEGER = 4
    """Any integer between -2^53+1 and 2^53-1."""

    BOOLEAN = 5

    USER = 6

    CHANNEL = 7
    """Includes all channel types + categories."""

    ROLE = 8

    MENTIONABLE = 9
    """Includes users and roles."""

    NUMBER = 10
    """Any double between -2^53 and 2^53."""

    ATTACHMENT = 11
    """Attachment object."""
