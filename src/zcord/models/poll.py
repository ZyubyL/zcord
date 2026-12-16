"""https://docs.discord.com/developers/resources/poll"""

from dataclasses import dataclass
from datetime import datetime
from typing import ClassVar

from zcord import enums
from zcord.missing import MISSING
from zcord.models.base import Model
from zcord.models.emoji import Emoji


@dataclass(frozen=True, slots=True, kw_only=True)
class PollAnswerCount(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/poll#poll-results-object-poll-answer-count-object-structure)
    """

    id: int
    """The `answer_id` from [`PollResults`][]."""

    count: int
    """The number of votes for this answer."""

    me_voted: bool
    """Whether the current user voted for this answer."""


@dataclass(frozen=True, slots=True, kw_only=True)
class PollResults(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/poll#poll-results-object-poll-results-object-structure)
    """

    is_finalized: bool
    """Whether the votes have been precisely counted."""

    answer_counts: tuple[PollAnswerCount, ...]
    """The counts for each answer."""

    _transforms: ClassVar = {
        "answer_counts": PollAnswerCount,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class PollMedia(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/poll#poll-media-object-poll-media-object-structure)
    """

    text: str | MISSING = MISSING
    """The text of the field."""

    emoji: Emoji | MISSING = MISSING
    """The emoji of the field."""

    _transforms: ClassVar = {
        "emoji": Emoji,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class PollAnswer(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/poll#poll-answer-object-poll-answer-object-structure)
    """

    answer_id: int
    """The ID of the answer."""

    poll_media: PollMedia
    """The data of the answer."""

    _transforms: ClassVar = {
        "poll_media": PollMedia,
    }


@dataclass(frozen=True, slots=True, kw_only=True)
class Poll(Model):
    """
    [Official docs](https://docs.discord.com/developers/resources/poll#poll-object-poll-object-structure)
    """

    question: PollMedia
    """The question of the poll. Only `text` is supported."""

    answers: tuple[PollAnswer, ...]
    """Each of the answers available in the poll."""

    expiry: datetime | None = None
    """The time when the poll ends."""

    allow_multiselect: bool
    """Whether a user can select multiple answers."""

    layout_type: enums.LayoutType
    """The layout type of the poll."""

    results: PollResults | MISSING = MISSING
    """The results of the poll."""

    _transforms: ClassVar = {
        "question": PollMedia,
        "answers": PollAnswer,
        "expiry": datetime.fromisoformat,
        "layout_type": enums.LayoutType,
        "results": PollResults,
    }
