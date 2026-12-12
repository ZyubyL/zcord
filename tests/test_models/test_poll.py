from zcord.models import Poll, PollAnswer, PollMedia, PollResults

POLL = {
    "question": {"text": "Aliens?"},
    "answers": [
        {"answer_id": 1, "poll_media": {"text": "Alien"}},
        {
            "answer_id": 2,
            "poll_media": {
                "text": "Alien 2",
                "emoji": {"id": None, "name": "👽"},
            },
        },
        {
            "answer_id": 3,
            "poll_media": {
                "text": "Alien 3",
                "emoji": {"id": "1120790948302033046", "name": "meowlien"},
            },
        },
    ],
    "expiry": "2024-05-02T10:00:02.039342+00:00",
    "allow_multiselect": True,
    "layout_type": 1,
    "results": {
        "answer_counts": [{"id": 1, "count": 1, "me_voted": False}],
        "is_finalized": False,
    },
}


def test_poll_serialization():
    serialized = Poll._from_payload(POLL)
    assert isinstance(serialized.question, PollMedia)
    assert isinstance(serialized.answers, tuple)
    for answer in serialized.answers:
        assert isinstance(answer, PollAnswer)
        assert isinstance(answer.poll_media, PollMedia)
    assert isinstance(serialized.results, PollResults)

    deserialized = serialized._to_payload()
    assert deserialized == POLL
